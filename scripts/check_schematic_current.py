#!/usr/bin/env python3
"""Check freshly exported E73 schematic connectivity, saved contracts and native ERC."""
import argparse,json,subprocess,tempfile
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET
from yeti60_tools import find_kicad_cli

ROOT=Path(__file__).resolve().parents[1]
DEFAULT_BASE=ROOT/'hardware/e73-hhkb-corner'
CLI=find_kicad_cli()

def signature(path):
    doc=ET.parse(path).getroot()
    components={c.get('ref'):(c.findtext('value'),c.findtext('footprint')) for c in doc.findall('./components/comp')}
    nets={n.get('name'):sorted((v.get('ref'),v.get('pin')) for v in n.findall('node')) for n in doc.findall('./nets/net')}
    return components,nets

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base',type=Path,default=DEFAULT_BASE)
    args=parser.parse_args()
    base=args.base.resolve()
    sch=base/'EC60-nRF52840.kicad_sch'
    with tempfile.TemporaryDirectory(prefix='yeti60-schematic-') as folder:
        fresh=Path(folder)/'netlist.xml'
        erc_out=Path(folder)/'ERC.json'
        subprocess.run([CLI,'sch','export','netlist','--format','kicadxml','-o',str(fresh),str(sch)],check=True,capture_output=True)
        actual,nets=signature(fresh)
        assert (actual,nets)==signature(base/'netlist.xml'),'Saved netlist differs from current schematic; export it again and review contracts'
        subprocess.run([CLI,'sch','erc','--format','json','--severity-all','-o',str(erc_out),str(sch)],check=True,capture_output=True)
        erc=json.loads(erc_out.read_text())
    contract=json.loads((base/'components.json').read_text())
    expected={ref:(part['value'],part['footprint']) for ref,part in contract.items() if not ref.startswith('#')}
    assert all(actual.get(ref)==value for ref,value in expected.items()),'Schematic component values/footprints differ from component contract'
    frozen=json.loads((base/'frozen-footprints.json').read_text())
    assert all(frozen[ref]['id']==value[1] for ref,value in actual.items()),'Schematic footprint differs from frozen library contract'
    counts=Counter(v['severity'] for sheet in erc['sheets'] for v in sheet['violations'])
    assert not counts['error'],f'ERC errors remain: {dict(counts)}'
    print('Fresh schematic, saved netlist and component contracts agree;',dict(counts))
if __name__=='__main__':main()
