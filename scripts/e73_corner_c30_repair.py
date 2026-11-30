#!/usr/bin/env python3
"""Apply the bounded, source-bound C30 decoupling relocation after the aperture repair.

The selected specification states the final C30 pose next to U1.19 and C31.
Its pre-repair pose exists only to replay the earlier source-bound route and
post-route patches before this local decoupling change.
"""
import hashlib
from kicad_sexpr import child, children, dumps, loads


def validate_patch(patch):
    assert patch['part'] == 'C30'
    assert patch['expected_pose'] == [343.0, 123.0, 180]
    assert patch['final_pose'] == [327.8, 187.8, 180]
    assert set(patch['allowed_nets']) == {'+3.3V'}
    identifiers = set()
    via_count = 0
    x, y, X, Y = patch['repair_bounds_PCB_mm']
    for text in patch['added']:
        q = loads(text)
        assert q[0] in ['segment', 'via']
        assert child(q, 'net')[1] in patch['allowed_nets']
        uid = str(child(q, 'uuid')[1])
        assert uid not in identifiers
        identifiers.add(uid)
        points = [child(q, k)[1:3] for k in (['at'] if q[0] == 'via' else ['start', 'end'])]
        assert all(x <= float(a) <= X and y <= float(b) <= Y for a, b in points), 'Repair escaped its reviewed region'
        if q[0] == 'via':
            via_count += 1
        else:
            assert child(q, 'layer')[1] == 'B.Cu'
            assert float(child(q, 'width')[1]) >= 0.3
    assert via_count == patch['maximum_new_vias'] == 0
    assert len(patch['retired']) == 5 and len({r['uuid'] for r in patch['retired']}) == 5
    assert not identifiers.intersection(r['uuid'] for r in patch['retired'])
    return patch


def apply(path, patch):
    import pcbnew as p

    validate_patch(patch)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == patch['source_PCB_sha256'], (
        'C30 decoupling repair targets a different baseline PCB'
    )
    tree = loads(path.read_text())
    nodes = {str(child(q, 'uuid')[1]): q for kind in ['segment', 'arc', 'via'] for q in children(tree, kind)}
    for record in patch['retired']:
        q = nodes[record['uuid']]
        assert child(q, 'net')[1] == record['net'] in patch['allowed_nets']
        assert hashlib.sha256(dumps(q).encode()).hexdigest() == record['sha256']
        tree.remove(q)
    for text in patch['added']:
        q = loads(text)
        assert str(child(q, 'uuid')[1]) not in nodes
        tree.append(q)
    path.write_text(dumps(tree) + '\n')
    b = p.LoadBoard(str(path))
    f = next(fp for fp in b.GetFootprints() if fp.GetReference() == patch['part'])
    assert list(p.ToMM(f.GetPosition())) == patch['expected_pose'][:2]
    assert abs((f.GetOrientationDegrees() - patch['expected_pose'][2] + 180) % 360 - 180) < 1e-6
    assert f.GetLayer() == p.B_Cu
    assert {q.GetNumber(): q.GetNetname() for q in f.Pads()} == {'1': '+3.3V', '2': 'GND'}
    f.SetPosition(p.VECTOR2I(*(p.FromMM(v) for v in patch['final_pose'][:2])))
    f.SetOrientationDegrees(patch['final_pose'][2])
    p.ZONE_FILLER(b).Fill(b.Zones())
    b.BuildConnectivity()
    p.SaveBoard(str(path), b)
    return patch['retired']
