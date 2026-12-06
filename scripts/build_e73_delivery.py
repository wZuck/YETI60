#!/usr/bin/env python3
"""Assemble source-bound E73 delivery assets; incomplete gates stay explicit.

No order authorization is issued. Re-run after all current source checks and
firmware publication. The web index works offline, without a build server.
"""
import argparse,hashlib,json,os,shutil,subprocess,sys,zipfile,re,html,csv,tempfile
from pathlib import Path
from posixpath import relpath
from check_e73_delivery import (
    first_article_keys, LEGACY_RETAINER_FILES, RETAINER_ARCHIVE,
    RETAINER_DIR, RETAINER_SCREEN, ordinary_sla_trial, retainer_process_screen,
)
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'hardware/e73-hhkb-corner'


def _find_tool(env_name, binary, *fallbacks):
    value = os.environ.get(env_name)
    if value and Path(value).is_file():
        return value
    found = shutil.which(binary)
    if found:
        return found
    for candidate in fallbacks:
        if Path(candidate).is_file():
            return str(candidate)
    return str(fallbacks[-1]) if fallbacks else binary


UV=_find_tool('UV','uv',Path.home()/'.local/bin/uv')
CLI=_find_tool('KICAD_CLI','kicad-cli',Path.home()/'.cache/yeti60-tools/bin/kicad-cli','/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli')
KICAD_PYTHON=_find_tool('KICAD_PYTHON','kicad-python3',Path.home()/'.cache/yeti60-tools/bin/kicad-python3','/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3')
AUDIT_PYTHON=os.environ.get('AUDIT_PYTHON','3.12')

DOCS_MAP={
    'docs/development/delivery-guide':'START-HERE',
    # 1. Purchasing & Fabrication
    'docs/purchasing/pcb-and-mechanical-ordering':'01-pcb/ordering-and-printing',
    'docs/purchasing/bom-and-inventory':'03-bom/materials',
    'docs/purchasing/battery-pack-rfq':'03-bom/battery-requirements',
    # 2. Installation & Service
    'docs/installation/README':'04-assembly/assembly-views',
    'docs/installation/01-pcb-soldering':'04-assembly/pcb-bringup',
    'docs/installation/02-firmware-and-calibration':'05-firmware/installation',
    'docs/installation/03-case-and-harness':'02-mechanical/service-case-m05/print-guide',
    'docs/installation/04-switches-and-plate':'04-assembly/key-mechanism',
    'docs/installation/05-service-and-disassembly':'04-assembly/service-disassembly',
    'docs/installation/retainers':'04-assembly/retainers',
    'docs/installation/service-tool':'02-mechanical/service-case-m05/tool-guide',
    'docs/installation/parking-support':'02-mechanical/service-case-m05/parking-guide',
    # 3. Development, Architecture & Validation
    'docs/development/project-files':'01-pcb/project-files',
    'docs/development/harness-study':'04-assembly/harness-routing',
    'docs/development/corner-review':'06-validation/corner-review',
    'docs/development/power-and-process':'06-validation/power-process',
    'docs/development/aperture-review':'06-validation/aperture-review',
    'docs/development/case-service-study':'06-validation/case-service',
    'docs/development/first-article-checklist':'06-validation/first-article',
    'docs/development/bench-power-test':'06-validation/bench-power',
    'docs/development/ble-range-test':'06-validation/ble-first-article',
    'docs/development/usb-signal-test':'06-validation/usb-signal',
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def write_flat_zip(archive, paths):
    assert len({path.name for path in paths}) == len(paths)
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as output:
        for path in sorted(paths, key=lambda item: item.name):
            entry = zipfile.ZipInfo(path.name, (2000, 1, 1, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            output.writestr(entry, path.read_bytes())


def write_m05_parts_table(source, target, retainers):
    with source.open(newline='') as stream:
        header, *rows = list(csv.reader(stream))
    for row in rows:
        if row[0] in retainers:
            row[3] = relpath(retainers[row[0]], RETAINER_DIR)
    with target.open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerows([header, *rows])


def export_e73_ipc(board, output):
    """Align KiCad's auxiliary-origin IPC output to the absolute Gerber frame."""
    with tempfile.TemporaryDirectory(prefix='yeti60-ipc-export-') as folder:
        temporary_board = Path(folder) / board.name
        body, replacements = re.subn(r'\(aux_axis_origin [-.\d]+ [-.\d]+\)',
                                      '(aux_axis_origin 0 0)', board.read_text())
        assert replacements == 1, 'Missing or ambiguous IPC auxiliary origin'
        temporary_board.write_text(body)
        subprocess.run([CLI, 'pcb', 'export', 'ipcd356', '-o', str(output), str(temporary_board)],
                       check=True, capture_output=True)


def render_prose_and_index(out, revision_label, m05_dir, inputs, mapping, copied_prose):
 bundle_lookup=dict(mapping)
 for p in out.rglob('*'):
  if p.is_file() and p!=out/'manifest.json' and p.name!='.DS_Store':
   rel_out=p.relative_to(out).as_posix()
   bundle_lookup.setdefault('delivery/YETI60-E73/'+rel_out,rel_out)
 for rel,target in copied_prose:
  if not target.endswith(('.md','.html')):continue
  def resolve(url):
   if re.match(r'^[a-z]+:|^#',url):return url
   raw,sep,anchor=url.partition('#');source=(ROOT/rel).parent/raw
   try:key=str(source.resolve().relative_to(ROOT))
   except ValueError:return url
   if key in bundle_lookup:
    dest=Path(os.path.relpath(out/bundle_lookup[key],(out/target).parent)).as_posix()
   else:dest='https://github.com/wZuck/YETI60/blob/master/'+key
   return dest+('#'+anchor if sep else '')
  p=out/target;text=p.read_text()
  if target.endswith('.md'):text=re.sub(r'\[([^\]]*)\]\(([^)]+)\)',lambda m:'['+m[1]+']('+resolve(m[2])+')',text)
  else:text=re.sub(r'(href|src)="([^"]+)"',lambda m:m[1]+'="'+html.escape(resolve(html.unescape(m[2])),quote=True)+'"',text)
  p.write_text(text)
 sources={'capabilities':'https://jlcpcb.com/capabilities/Capabilities','stackup':'https://jlcpcb.com/impedance'}
 for zh in [False,True]:
  suffix='.zh-CN'if zh else '';lang='zh-CN'if zh else 'en'
  title='YETI60 / E73 交付目录'if zh else 'YETI60 / E73 delivery'
  status='工程审查版 · 尚未放行下单'if zh else 'ENGINEERING REVIEW · ORDER RELEASE OPEN'
  sections=[
   ('00','从这里开始'if zh else 'Start here','START-HERE'+suffix+'.md','制作顺序'if zh else 'Build sequence'),
   ('01','材料与库存清单'if zh else 'BOM and inventory','03-bom/materials'+suffix+'.md','完整材料表'if zh else '75-part BOM'),
   ('02','PCB、钢网与打印下单'if zh else 'PCB, stencil & SLA ordering','01-pcb/ordering-and-printing'+suffix+'.md','下单参数与上传清单'if zh else 'Order settings & STLs'),
   ('03','焊接与台架上电'if zh else 'PCB soldering & bring-up','04-assembly/soldering'+suffix+'.html','75 件焊接图解'if zh else '75-part solder guide'),
   ('04','固件刷写与 60 键校准'if zh else 'Firmware & calibration','05-firmware/installation'+suffix+'.md','SWD／校准流程'if zh else 'SWD & calibration'),
   ('05','M05 外壳、线束与拆修'if zh else 'M05 case, harness & service',m05_dir+'print-guide'+suffix+'.md','打印、布线与拆修'if zh else 'Case, harness & service'),
   ('06','整机视图与轴体定位板'if zh else 'Assembly views & switches','04-assembly/assembly-views'+suffix+'.html','整机及爆炸图'if zh else 'Views & NiZ plate'),
   ('07','工程审查与首件验收'if zh else 'Engineering & validation','06-validation/first-article'+suffix+'.md','首件逐键验收'if zh else 'First-article gates'),
   ('08','PCB 光绘压缩包'if zh else 'PCB Gerber archive','01-pcb/YETI60-E73-gerbers-REVIEW.zip','Gerber 压缩包'if zh else 'Gerber ZIP'),
  ]
  notes=('主板按普通四层 FR-4、标称 1.6 mm、JLC04161H-7628、ENIG、机械贯通孔、过孔两面盖油审查；不选择盲埋孔、激光孔、树脂塞孔或铜盖帽。板框 285.0 × 94.6 mm；装配 1 块主板，数量按工厂起订量。已有 C5 子板保持不变，无需重做。钢定位板不是 PCB，也不是树脂打印件，使用 304 不锈钢，成品厚度 1.55–1.60 mm。外壳按毫米、100% 比例，工程树脂完全后固化；按装配规格修孔、冷粘嵌件，不将热熔嵌件压入热固性树脂。'if zh else 'Review the mainboard as ordinary 4-layer FR-4, nominal 1.6 mm, JLC04161H-7628, ENIG, mechanical through holes and both-side tented vias. No blind/buried/laser vias, resin fill or copper capping. Board envelope: 285.0 × 94.6 mm; install one mainboard, order quantity subject to the factory minimum. Reuse the existing C5 daughterboard. The plate is machined 304 stainless steel, finished 1.55–1.60 mm; it is neither a PCB nor a resin print. Case files use millimetres at 100% scale; fully post-cure engineering resin, finish bores and cold-bond inserts per the assembly specification.')
  pending=('首件试装选用 M05 底壳、两块检修盖及配套九线线束。整机渲染、打印清单和线长表均对应 M05。工厂阻焊对位、电池包确认、实际装拆及 USB／蓝牙／静电容／温升仍待实测。' if zh else 'The first article uses the M05 bottom, two access covers and matched nine-wire harness. The assembly views, print checklist and wire lengths all use M05. Factory mask registration, pack verification, physical case service and USB, BLE, sensing and thermal tests remain open.')
  quick_links=[
   ('KiCad 工程' if zh else 'KiCad project','01-pcb/project-files'+suffix+'.md'),
   ('电池包询价规格' if zh else 'Battery pack RFQ','03-bom/battery-requirements'+suffix+'.md'),
   ('双面钢网压缩包' if zh else 'Two-sided stencil ZIP','01-pcb/YETI60-E73-stencils-REVIEW.zip'),
   ('焊接分步清单' if zh else 'Soldering checklist','04-assembly/pcb-bringup'+suffix+'.md'),
   ('NiZ 轴体与定位板' if zh else 'NiZ switches & plate','04-assembly/key-mechanism'+suffix+'.md'),
   ('维护拆装流程' if zh else 'Service & disassembly','04-assembly/service-disassembly'+suffix+'.md'),
   ('上壳 STL' if zh else 'Top STL','02-mechanical/top.stl'),
   ('M05 底壳 STEP' if zh else 'M05 bottom STEP',m05_dir+'bottom-m05-REVIEW.step'),
   ('定位板 DXF' if zh else 'Plate DXF','02-mechanical/steel-plate.dxf'),
   ('采购清单 CSV' if zh else 'Purchase BOM CSV','03-bom/mainboard-purchase'+suffix+'.csv'),
   ('CORNER-07 布局审查' if zh else 'CORNER-07 layout review','06-validation/corner-review'+suffix+'.md'),
   ('文件校验值' if zh else 'Checksums','manifest.json'),
  ]
  quick_markdown=' · '.join(f'[{label}]({url})' for label,url in quick_links)
  quick_html=' · '.join(f'<a href="{url}">{label}</a>' for label,url in quick_links)
  jlc_caps,jlc_stackup=('嘉立创制造能力','嘉立创叠层') if zh else ('JLC capabilities','JLC stack-ups')
  rows='\n'.join('| '+n+' | ['+label+']('+url+') |'for n,label,url,_ in sections)
  (out/('README'+suffix+'.md')).write_text(('[English](README.md) | [中文](README.zh-CN.md)\n\n'if zh else 'English | [Chinese](README.zh-CN.md)\n\n')+'# '+title+'\n\n'+('[离线网页入口](index.zh-CN.html)'if zh else '[Offline web entry](index.html)')+'\n\n**'+status+'**\n\n'+notes+'\n\n'+('| 序号 | 入口 |'if zh else '| Step | Entry |')+'\n|---|---|\n'+rows+'\n\n'+pending+'\n\n'+quick_markdown+'\n\n['+jlc_caps+']('+sources['capabilities']+') · ['+jlc_stackup+']('+sources['stackup']+')\n')
  cards=''.join('<section><span>'+n+'</span><h2>'+html.escape(label)+'</h2><a href="'+url+'">'+html.escape(link)+' ↗</a></section>'for n,label,url,link in sections)
  page=f'''<!doctype html><html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>:root{{--paper:#edece5;--ink:#1e2c26;--line:#bbc3b9;--accent:#b84a24}}*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 Georgia,"Noto Serif CJK SC",serif}}main{{max-width:1120px;margin:auto;padding:48px 28px}}header{{border-top:8px solid var(--ink);padding-top:16px;display:flex;justify-content:space-between}}h1{{font-size:clamp(42px,7vw,88px);line-height:1.05;letter-spacing:-.045em;margin:40px 0 25px}}.status{{font:12px/1.5 monospace;letter-spacing:.12em;color:var(--accent)}}.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:36px 0;border-top:1px solid var(--line)}}section{{padding:26px 20px;border-bottom:1px solid var(--line)}}section span{{font:13px monospace;color:var(--accent)}}h2{{font-size:23px;font-weight:400}}a{{color:inherit;text-underline-offset:5px}}a:hover{{color:var(--accent)}}.note{{border-left:4px solid var(--accent);padding:12px 22px;background:#e3e2d8}}img{{width:100%;display:block;margin:36px 0}}footer{{border-top:1px solid var(--ink);padding:20px 0;font:12px monospace}}@media(max-width:700px){{.grid{{grid-template-columns:1fr}}main{{padding:25px 18px}}}}@media print{{a{{color:black}}}}</style><main><header><strong>{'YETI60 / 制作手册'if zh else 'YETI60 / FIELD MANUAL'}</strong><a href="index{''if zh else '.zh-CN'}.html">{'English'if zh else '中文'}</a></header><h1>{title}</h1><p class="status">{status}</p><p>{notes}</p><div class="grid">{cards}</div><aside class="note">{pending}</aside><a href="04-assembly/assembly-views{suffix}.html"><img src="04-assembly/images/assembled.png" alt="{'装配后的 YETI60'if zh else 'Assembled YETI60'}"></a><p>{quick_html} · <a href="README{suffix}.md">Markdown</a></p><footer>YETI60 · E73-2G4M08S1C · {revision_label} · M05</footer></main></html>'''
  (out/('index'+suffix+'.html')).write_text(page)
 try:
  import markdown_it  # noqa: F401
  render_cmd=[sys.executable,str(ROOT/'scripts/render_e73_delivery_docs.py'),'--base',str(out)]
 except ImportError:
  render_cmd=[UV,'run','--offline','--python',AUDIT_PYTHON,'--with','markdown-it-py==4.0.0','python',str(ROOT/'scripts/render_e73_delivery_docs.py'),'--base',str(out)]
 subprocess.run(render_cmd,check=True)
 inputs['scripts/render_e73_delivery_docs.py']=sha(ROOT/'scripts/render_e73_delivery_docs.py')


def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=ROOT/'delivery/YETI60-E73');parser.add_argument('--docs-only',action='store_true',help='Refresh bundled docs, solder guide, firmware manifest and checksums without regenerating CAD/CAM');args=parser.parse_args();out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
 native=json.loads((BASE/'audit/placement-check.json').read_text());assert native['electrical_routing_complete']
 (out/'06-validation/aperture-trial.json').unlink(missing_ok=True)
 for name in ['placement-check','USB-reference','corner-fit','harness-study','harness-drawing','retention-study','retention-prints','retention-drawing','power-process','usb-host-current','usb-signal','radio-path','bench-power-plan','service-motion','service-leads','service-reference','service-case-m05','service-case-m05-render','m05-harness','m05-wire-spec','m05-harness-plan','m05-lift','m05-tool','m05-tool-drawing','m05-parking-support','m05-parking-support-render']:
  report=json.loads((BASE/'audit'/f'{name}.json').read_text())
  for path,digest in report['source_sha256'].items():
   if path.startswith('.assembly-work/') and not (ROOT/path).is_file():continue
   assert sha(ROOT/path)==digest,('Stale delivery input',path)
  if name=='power-process':assert report['status']=='repaired-power-routing-and-aperture-checks-passed'
  if name=='usb-host-current':assert report['status']=='source-bound-planning-budget-first-article-open'
  if name=='usb-signal':assert report['status']=='USB_pair_cross_section_and_link_sensitivity_checked'
  if name=='radio-path':assert report['status']=='M05_antenna_geometry_and_reference_link_budget_checked'
  if name=='m05-wire-spec':assert report['status']=='published_wire_dimensions_and_M05_headroom_checked'
  if name=='bench-power-plan':
   assert report['status']=='native-bench-pad-map-and-M05-headroom-checked'
   assert report['pcb_sha256']==sha(BASE/'EC60-nRF52840.kicad_pcb')
   assert not report['physical_verification'] and len(report['outputs'])==2
  if name=='USB-reference':assert report['checks_passed']
  if name=='harness-study':assert report['status']=='continuous-wire-study-passed-guides-open'and not report['failures']and len(report['variants'])==3
  if name=='retention-study':assert report['status']=='bounded-retainer-study-passed-service-and-process-open'and not report['failures']and len(report['variants'])==3 and report['guide_count']==16 and report['film_piece_count']==17
  if name=='retention-prints':
   assert report['status']=='local-mm-rigid-mesh-and-film-blank-exports-passed'
   assert len(report['rigid_parts'])==16 and len(report['film_blanks'])==17
   retention=report
  if name=='retention-drawing':assert report['status']=='source-bound-retainer-placement-plans-generated'
  if name=='service-motion':
   trial=report['alternate_crossing_trial']
   access=report['alternative_access_trial']
   assert report['status']=='service-obstructions-reproduced'and not report['complete_service_path_qualified']
   assert not trial['selected_for_assembly']and len(trial['variants'])==3
   assert not access['selected_for_assembly']
   assert len(access['rigid_only_deck_lift'])==3 and len(access['underside_jaw_checks'])==6
   for variant in trial['variants']:
    assert len(variant['wire_lift_pairs'])==14
    assert all(pair['certified_gap_mm']>=trial['minimum_gap_mm']for pair in variant['wire_lift_pairs'])
  if name=='service-leads':
   assert report['status']=='service-lead-candidate-poses-passed'and not report['selected_for_assembly']
   assert len(report['variants'])==3
   for variant in report['variants']:
    assert len(variant['states'])==7 and len(variant['parked_housings'])==2
    assert all(state['residual_gap_mm']>=.15-1e-6 for state in variant['states'])
  if name=='service-reference':
   assert report['status']=='service-reference-drawings-and-plate-clearance-checked'
   assert not report['selected_for_assembly']and len(report['outputs'])==2
   assert report['plate_clearance']['remaining_air_gap_mm']>=.15
   assert len(report['rigid_housing_travel'])==6
  if name=='service-case-m05':
   assert report['status']=='M05-prototype-case-and-covers-exported'
   assert not report['selected_for_assembly']and len(report['outputs'])==6
   assert len(report['meshes'])==3 and all(mesh['two_faces_per_welded_edge'] for mesh in report['meshes'])
   access_models=report['outputs']
  if name=='service-case-m05-render':assert report['status']=='checked-M05-meshes-rendered'
  if name=='m05-harness':
   assert report['status']=='M05-prototype-paired-harness-ready-for-dry-fit'
   assert not report['manufacturing_released']and len(report['outputs'])==8
   assert len(report['trial_variants'])==3 and len(report['shifted_battery_parts'])==4
   assert all(len(v['states'])==7 and max(s['USB_pair_skew_mm']for s in v['states'])<.005 for v in report['trial_variants'])
   harness_models=list(report['outputs'])
   m05_harness=report
  if name=='m05-harness-plan':
   assert report['status']=='checked-M05-seated-harness-plan'and len(report['winding_stations'])==3
   harness_models.extend(p for p in report['outputs'] if p.endswith('.step'))
  if name=='m05-lift':
   assert report['status']=='M05-parked-harness-vertical-clearance-checked'and len(report['variants'])==3
   for variant in report['variants']:
    assert variant['stationary_conductors_checked_against_moving_rigid_items']==7
    assert all(check['certified_gap_mm']>=.15 for check in variant['moving_power_wire_checks'])
  if name=='m05-tool':
   assert report['status']=='M05-service-tool-rigid-access-screened'and len(report['outputs'])==3
   assert len(report['tool_stroke_checks'])==48 and len(report['sampled_wire_pose_checks'])==24
   tool_models=report['outputs']
  if name=='m05-tool-drawing':
   assert report['status']=='M05-tool-fabrication-drawing-exported'and len(report['outputs'])==2
  if name=='m05-parking-support':
   assert report['status']=='M05-parking-support-design-screened'and len(report['outputs'])==8
   assert {p['ref'] for p in report['ports']}=={'J2','J4'}
   assert all(len(p['checks'])==3 and len(p['media'])==2 for p in report['ports'])
   parking_models=report['outputs']
  if name=='m05-parking-support-render':
   assert report['status']=='checked-M05-parking-parts-rendered'and len(report['outputs'])==1
  for path,digest in report.get('outputs',{}).items():assert sha(ROOT/path)==digest,('Stale engineering output',path)
 assembly_render=ROOT/'renders/e73-corner-assembly/manifest.json'
 render_report=json.loads(assembly_render.read_text())
 assert render_report['status']=='current-source-assembly-views-rendered'
 assert render_report['case_scale']==[1,1,1] and not render_report['physical_verification']
 assert render_report['case_revision']=='M05-relieved-trial'
 assert set(render_report['views'])=={'assembled','exploded','interior','pcb-underside','case-underside'}
 assert render_report['views']['exploded']['objects_by_group']['covers']==2
 assert len(render_report['native_component_models'])+len(render_report['component_envelope_proxies'])==75
 for section in ['source_sha256','outputs']:
  for path,digest in render_report[section].items():
   if path.startswith('.assembly-work/') and not (ROOT/path).is_file():continue
   assert sha(ROOT/path)==digest,('Stale assembly rendering',path)
 guide=json.loads((BASE/'audit/solder-guide.json').read_text());assert guide['placed_exactly_once']==75 and guide['calibration_positions']==60
 for section in ['source_sha256','outputs']:
  for path,digest in guide[section].items():
   if path.startswith('.assembly-work/') and not (ROOT/path).is_file():continue
   assert sha(ROOT/path)==digest,('Stale soldering guide',path)
 subprocess.run([sys.executable,str(ROOT/'scripts/check_e73_corner_firmware.py')],check=True)
 revision_path=ROOT/'hardware/e73-corner-spec.json'
 revision=json.loads(revision_path.read_text())['revision']
 revision_label=revision.removeprefix('YETI60-E73-HHKB-')
 board=BASE/'EC60-nRF52840.kicad_pcb'
 m05_dir='02-mechanical/service-case-m05/'
 copied_prose=[]
 if args.docs_only:
  prev=json.loads((out/'manifest.json').read_text())
  prototype=prev['mechanical_first_article']
  def is_refreshed(rel):
   if rel in {'scripts/build_e73_delivery.py','scripts/check_e73_delivery.py','scripts/render_e73_delivery_docs.py','README.md','README.zh-CN.md','docs/engineering/e73-pack-source-review.json'}:return True
   if rel.startswith(('docs/build/','docs/purchasing/','docs/installation/','docs/development/','docs/assembly/e73-corner/','hardware/e73-hhkb-corner/firmware/','hardware/e73-hhkb-corner/audit/')):return True
   if rel.startswith(('docs/engineering/','docs/testing/')) and rel.endswith('.md'):return True
   return False
  inputs={k:v for k,v in prev['source_sha256'].items() if not is_refreshed(k)}
  mapping={k:v for k,v in prev['source_mapping'].items() if not is_refreshed(k)}
  for path,digest in inputs.items():assert sha(ROOT/path)==digest,('Stale preserved delivery input',path)
  def copy(rel,target):
   source=ROOT/rel;dest=out/target;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest);inputs[rel]=sha(source);mapping[rel]=target
   if target.endswith(('.md','.html')):copied_prose.append((rel,target))
  copy('scripts/check_e73_delivery.py','verify.py')
  for p in sorted((BASE/'firmware').rglob('*')):
   if p.is_file():copy(str(p.relative_to(ROOT)),'05-firmware/'+str(p.relative_to(BASE/'firmware')))
  for source,target in DOCS_MAP.items():
   for suffix in ['.md','.zh-CN.md']:copy(source+suffix,target+suffix)
  copy('docs/engineering/e73-pack-source-review.json','06-validation/pack-source-review.json')
  for p in sorted((ROOT/'docs/assembly/e73-corner').rglob('*')):
   if p.is_file():copy(str(p.relative_to(ROOT)),'04-assembly/'+str(p.relative_to(ROOT/'docs/assembly/e73-corner')))
  key_record='06-validation/key-acceptance.csv'
  key_rows=first_article_keys(out)
  with (out/key_record).open('w',newline='') as stream:
   writer=csv.DictWriter(stream,fieldnames=list(key_rows[0]),lineterminator='\n')
   writer.writeheader()
   writer.writerows(key_rows)
  mapping['delivery/YETI60-E73/'+key_record]=key_record
  for p in sorted((BASE/'audit').glob('*')):
   if p.suffix in ['.json','.png','.svg']:copy(str(p.relative_to(ROOT)),'06-validation/'+p.name)
  inputs.update(json.loads((out/'06-validation/antenna-window-trial.json').read_text())['source_sha256'])
  render_prose_and_index(out,revision_label,m05_dir,inputs,mapping,copied_prose)
  inputs['scripts/build_e73_delivery.py']=sha(Path(__file__))
  manifest=dict(revision=revision,status='draft-delivery-engineering-review-not-order-release',production_approved=False,physical_verification=False,source_PCB_sha256=sha(board),source_sha256=inputs,source_mapping=mapping,mechanical_first_article=prototype,ordinary_SLA_relieved_trial=ordinary_sla_trial(prototype),pending=prev['pending'],files_sha256={str(p.relative_to(out)):sha(p)for p in sorted(out.rglob('*'))if p.is_file()and p!=out/'manifest.json'and p.name!='.DS_Store'})
  (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print('Delivery docs & manifests refreshed:',out);return
 inputs={'scripts/build_e73_delivery.py':sha(Path(__file__)),
         str(revision_path.relative_to(ROOT)):sha(revision_path)};mapping={}
 def copy(rel,target):
  source=ROOT/rel;dest=out/target;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest);inputs[rel]=sha(source);mapping[rel]=target
  if target.endswith(('.md','.html')):copied_prose.append((rel,target))
 copy('scripts/check_e73_delivery.py','verify.py')
 for p in sorted(BASE.iterdir()):
  if p.suffix in ['.kicad_pcb','.kicad_pro','.kicad_sch','.kicad_sym']or p.name in ['fp-lib-table','sym-lib-table']:copy(str(p.relative_to(ROOT)),'01-pcb/source/'+p.name)
 for folder in ['YAECKB.pretty','models']:
  for p in sorted((BASE/folder).rglob('*')):
   if p.is_file()and p.name!='.DS_Store':copy(str(p.relative_to(ROOT)),'01-pcb/source/'+str(p.relative_to(BASE)))
 for name in ['mainboard-purchase.csv','mainboard-purchase.zh-CN.csv','components.json']:copy('hardware/e73-hhkb-corner/'+name,'03-bom/'+name)
 for rel,target in [('hardware/ec60-nrf52840/LICENSE.EC60','licenses/LICENSE.EC60'),('firmware/LICENSE.GPL-2.0','licenses/LICENSE.GPL-2.0'),('hardware/usb-daughterboard/LICENSE.upstream','licenses/LICENSE.UDB')]:copy(rel,target)
 for rel,target in [('mechanical/generated/yeti60-top.step','02-mechanical/top.step'),('mechanical/e73-fit/yeti60-e73-niz-m01.dxf','02-mechanical/steel-plate.dxf'),('mechanical/generated/yeti60-standoff-46.step','02-mechanical/standoff.step'),('mechanical/assembly-spec.json','02-mechanical/assembly-spec.json'),('mechanical/pcb-fabrication-spec.json','01-pcb/process-spec.json')]:copy(rel,target)
 for old in ('02-mechanical/bottom.step','02-mechanical/bottom.stl',
             '02-mechanical/reference/m04-bottom.step','02-mechanical/reference/m04-bottom.stl'):
  (out/old).unlink(missing_ok=True)
 for rel in access_models:copy(rel,'02-mechanical/service-case-m05/'+Path(rel).name)
 for rel in harness_models:copy(rel,'02-mechanical/service-case-m05/harness/'+Path(rel).name)
 for rel in tool_models:copy(rel,'02-mechanical/service-case-m05/tool/'+Path(rel).name)
 for rel in parking_models:copy(rel,'02-mechanical/service-case-m05/parking-support/'+Path(rel).name)
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/export_e73_delivery_top.py'),'--output',str(out/'02-mechanical/top.stl')],check=True)
 inputs['scripts/export_e73_delivery_top.py']=sha(ROOT/'scripts/export_e73_delivery_top.py')
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/check_e73_print_fit.py'),
                 '--bundle',str(out)],check=True)
 print_fit=json.loads((out/'06-validation/m05-print-fit.json').read_text())
 inputs.update(print_fit['source_sha256'])
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_plate_coupon.py'),
                 '--output',str(out)],check=True)
 coupon=json.loads((out/'06-validation/plate-fit-coupon.json').read_text())
 inputs.update(coupon['source_sha256'])
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_antenna_plate_trial.py'),
                 '--output',str(out)],check=True)
 antenna_trial=json.loads((out/'06-validation/antenna-window-trial.json').read_text())
 inputs.update(antenna_trial['source_sha256'])
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_pack_gauge.py'),
                 '--output',str(out)],check=True)
 gauge=json.loads((out/'06-validation/m05-pack-gauge.json').read_text())
 inputs.update(gauge['source_sha256'])
 for path in [*gauge['files_sha256'],'06-validation/m05-pack-gauge.json']:
  mapping['delivery/YETI60-E73/'+path]=path
 for p in sorted((BASE/'firmware').rglob('*')):
  if p.is_file():copy(str(p.relative_to(ROOT)),'05-firmware/'+str(p.relative_to(BASE/'firmware')))
 copy('firmware/target/calibration-keys.csv','05-firmware/calibration-bindings.csv')
 copy('mechanical/yeti60-key-mechanism.e73.json','02-mechanical/key-mechanism.json')
 for source,target in DOCS_MAP.items():
  for suffix in ['.md','.zh-CN.md']:copy(source+suffix,target+suffix)
 copy('docs/engineering/e73-pack-source-review.json','06-validation/pack-source-review.json')
 copy('scripts/check_e73_usb_inrush.py','06-validation/check-usb-inrush.py')
 copy('scripts/prepare_e73_normal_update.py','05-firmware/prepare-normal-update.py')
 for lang in ['', '.zh-CN']:
  for ext in ['png','svg']:copy('docs/engineering/images/key-mechanism'+lang+'.'+ext,'04-assembly/images/key-mechanism'+lang+'.'+ext)
 for lang in ['', '.zh-CN']:
  (out/('03-bom/reference/m04-harness-conductors'+lang+'.csv')).unlink(missing_ok=True)
  (out/('03-bom/harness-conductors'+lang+'.csv')).unlink(missing_ok=True)
  for ext in ['png','svg']:copy('docs/engineering/images/e73-corner-harness'+lang+'.'+ext,'04-assembly/images/e73-corner-harness'+lang+'.'+ext)
 retention_source = BASE/'mechanical/retention'
 for name in LEGACY_RETAINER_FILES:
  (out/(RETAINER_DIR+name)).unlink(missing_ok=True)
 for p in sorted(retention_source.rglob('*')):
  name = p.relative_to(retention_source).as_posix()
  if p.is_file() and p.name not in {'.DS_Store','parts.csv','parts.zh-CN.csv'} and name not in LEGACY_RETAINER_FILES:
   copy(str(p.relative_to(ROOT)), RETAINER_DIR+name)
 shifted=m05_harness['shifted_battery_parts']
 prototype={
  'revision':'M05','use':'first-article-dry-fit','physical_verification':False,
  'shell_STL':['02-mechanical/top.stl',*[m05_dir+n for n in ('bottom-m05-REVIEW.stl','cover-J2-REVIEW.stl','cover-J4-REVIEW.stl')]],
  'retainer_STL':{part['name']:mapping[shifted[part['name']]['print_STL'] if part['name'] in shifted else part['local_STL']] for part in retention['rigid_parts']},
  'retainer_STL_archive':RETAINER_ARCHIVE,
  'harness_lengths':[m05_dir+'harness/wire-lengths-m05'+lang+'.csv' for lang in ('','.zh-CN')],
  'assembly_views':[f'04-assembly/assembly-views{lang}.html' for lang in ('','.zh-CN')],
 }
 retainers = prototype['retainer_STL']
 write_flat_zip(out/RETAINER_ARCHIVE, [out/name for name in retainers.values()])
 for lang in ('','.zh-CN'):
  table = 'parts'+lang+'.csv'
  source = retention_source/table
  destination = RETAINER_DIR+table
  write_m05_parts_table(source, out/destination, retainers)
  inputs[str(source.relative_to(ROOT))] = sha(source)
  mapping['delivery/YETI60-E73/'+destination] = destination
 for name in (RETAINER_ARCHIVE, RETAINER_SCREEN):
  mapping['delivery/YETI60-E73/'+name] = name
 for lang in ['', '.zh-CN']:
  for ext in ['png','svg']:copy('docs/engineering/images/e73-retention'+lang+'.'+ext,'04-assembly/images/e73-retention'+lang+'.'+ext)
 for path in render_report['outputs']:copy(path,'04-assembly/images/'+Path(path).name)
 copy(str(assembly_render.relative_to(ROOT)),'06-validation/assembly-render.json')
 copy('hardware/e73-corner-retention-spec.json','02-mechanical/retention-spec.json')
 process = retainer_process_screen(out, retainers)
 (out/RETAINER_SCREEN).write_text(json.dumps(process, indent=2)+'\n')
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_retained_guide_blanks.py'),
                 '--output',str(out)],check=True)
 retained_blanks = '06-validation/m05-retained-guide-blanks.json'
 blank_report = json.loads((out/retained_blanks).read_text())
 inputs.update(blank_report['source_sha256'])
 for path in [*blank_report['files_sha256'],retained_blanks]:
  mapping['delivery/YETI60-E73/'+path] = path
 recess_report = '06-validation/m05-usb-retainer-recess.json'
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/check_e73_retainer_recess.py'),
                 '--output',str(out/recess_report)],check=True)
 inputs.update(json.loads((out/recess_report).read_text())['source_sha256'])
 mapping['delivery/YETI60-E73/'+recess_report] = recess_report
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_retainer_coupon.py'),
                 '--output',str(out)],check=True)
 retainer_coupon = '06-validation/m05-usb-retainer-coupon.json'
 coupon_report = json.loads((out/retainer_coupon).read_text())
 inputs.update(coupon_report['source_sha256'])
 for path in [*coupon_report['files_sha256'],retainer_coupon]:
  mapping['delivery/YETI60-E73/'+path] = path
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_relieved_bottom.py'),
                 '--output',str(out)],check=True)
 relieved_bottom = '06-validation/m05-relieved-bottom.json'
 relieved_report = json.loads((out/relieved_bottom).read_text())
 thickness = json.loads((out/'02-mechanical/assembly-spec.json').read_text())['stack']['pcb_thickness']
 nominal = next(variant['seated_free_lengths_mm'] for variant in relieved_report['variants']
                if variant['PCB_thickness_mm'] == thickness)
 assert nominal.keys() == render_report['wire_free_lengths_mm'].keys()
 assert all(abs(nominal[key]-value)<.000001 for key,value in render_report['wire_free_lengths_mm'].items())
 inputs.update(relieved_report['source_sha256'])
 for path in [*relieved_report['files_sha256'],relieved_bottom]:
  mapping['delivery/YETI60-E73/'+path] = path
 copy('hardware/e73-corner-harness-spec.json','02-mechanical/interconnect-spec.json')
 copy('hardware/e73-corner-j5-repair.json','06-validation/j5-repair.json')
 for p in sorted((ROOT/'docs/assembly/e73-corner').rglob('*')):
  if p.is_file():copy(str(p.relative_to(ROOT)),'04-assembly/'+str(p.relative_to(ROOT/'docs/assembly/e73-corner')))
 key_record='06-validation/key-acceptance.csv'
 key_rows=first_article_keys(out)
 with (out/key_record).open('w',newline='') as stream:
  writer=csv.DictWriter(stream,fieldnames=list(key_rows[0]),lineterminator='\n')
  writer.writeheader()
  writer.writerows(key_rows)
 mapping['delivery/YETI60-E73/'+key_record]=key_record
 for p in sorted((BASE/'audit').glob('*')):
  if p.suffix in ['.json','.png','.svg']:copy(str(p.relative_to(ROOT)),'06-validation/'+p.name)
 inputs['scripts/check_e73_cam.py']=sha(ROOT/'scripts/check_e73_cam.py')
 inputs['scripts/check_e73_copper_lands.py']=sha(ROOT/'scripts/check_e73_copper_lands.py')
 inputs['scripts/check_e73_apertures.py']=sha(ROOT/'scripts/check_e73_apertures.py')
 for generated in ['01-pcb/YETI60-E73-gerbers-REVIEW.zip','01-pcb/YETI60-E73-stencils-REVIEW.zip',
                   '01-pcb/gerbers/EC60-nRF52840.d356',
                   *prototype['shell_STL'],'02-mechanical/steel-plate.dxf',
                   '02-mechanical/standoff.step','02-mechanical/assembly-spec.json',
                   '06-validation/cam-ordinary.json',
                   '06-validation/cam-apertures.json','01-pcb/gerbers/EC60-nRF52840-F_Paste.gtp',
                   '01-pcb/gerbers/EC60-nRF52840-B_Paste.gbp','02-mechanical/plate-fit-coupon.dxf',
                   '02-mechanical/plate-fit-coupon.svg','06-validation/plate-fit-coupon.json',
                   '06-validation/m05-print-fit.json','06-validation/antenna-window-trial.json',
                   '02-mechanical/antenna-trial/M01-antenna-window-TRIAL.dxf',
                   '02-mechanical/antenna-trial/M01-antenna-window-TRIAL.svg']:
  mapping['delivery/YETI60-E73/'+generated]=generated
 cam=out/'01-pcb/gerbers';cam.mkdir(parents=True,exist_ok=True)
 for kind,extra in [('gerbers',['--check-zones','--layers','F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts','--subtract-soldermask']),('drill',['--format','excellon','--excellon-units','mm','--excellon-separate-th','--generate-report','--report-path',str(cam/'drill-report.txt')])]:subprocess.run([CLI,'pcb','export',kind,*extra,'-o',str(cam),str(board)],check=True,capture_output=True)
 for p in cam.iterdir():
  if p.is_file()and p.name!='.DS_Store' and p.suffix!='.d356':p.write_text(re.sub(r'20\d\d-\d\d-\d\d[T ]\d\d:\d\d:\d\d(?:[.+Z0-9:-]*)','2000-01-01T00:00:00',p.read_text()))
 export_e73_ipc(board,cam/f'{board.stem}.d356')
 # Export only fitted procurement references, excluding electrodes, mounts and pogo pads.
 positions=out/'01-pcb/placements.csv'
 subprocess.run([CLI,'pcb','export','pos','--format','csv','--units','mm','--side','both','-o',str(positions),str(board)],check=True,capture_output=True)
 fitted={ref.strip()for row in csv.DictReader((BASE/'mainboard-purchase.csv').open())for ref in row['References'].split(',')}
 rows=list(csv.DictReader(positions.open()));columns=list(rows[0]);rows=[q for q in rows if q['Ref']in fitted];assert len(rows)==len(fitted)==75
 with positions.open('w',newline='')as f:
  writer=csv.DictWriter(f,fieldnames=columns,lineterminator='\n');writer.writeheader();writer.writerows(rows)
 assert {'.gtl','.gbl','.g1','.g2'}<={p.suffix for p in cam.iterdir()},'Missing copper layer'
 assert len(list(cam.glob('*.drl')))>=2
 assert not any(re.search(r'in[12]',p.name,re.I)for p in cam.glob('*.drl')),'Unexpected layer-pair drill'
 archive=out/'01-pcb/YETI60-E73-gerbers-REVIEW.zip'
 write_flat_zip(archive, [p for p in cam.iterdir() if p.name!='.DS_Store'])
 subprocess.run([KICAD_PYTHON,str(ROOT/'scripts/check_e73_cam.py'),'--archive',str(archive),
                 '--output',str(out/'06-validation/cam-ordinary.json')],check=True)
 subprocess.run([UV,'run','--offline','--python',AUDIT_PYTHON,'--with','gerbonara==1.6.3','--with','shapely==2.1.2',
                 'python',str(ROOT/'scripts/check_e73_apertures.py'),'--archive',str(archive),
                 '--stencil-archive',str(out/'01-pcb/YETI60-E73-stencils-REVIEW.zip'),
                 '--output',str(out/'06-validation/cam-apertures.json')],check=True)
 apertures=json.loads((out/'06-validation/cam-apertures.json').read_text())
 assert len(apertures['layers'])==4 and apertures['vias']==852
 for layer in apertures['layers'].values():
  assert not layer['holes_below_conservative_reserve'] and layer['min_nominal_gap_mm']>=.229, layer
 for pad in apertures['thermal_lands'].values():
  assert .50<=pad['paste_fraction']<=.70 and pad['paste_fraction']==pad['paste_on_open_mask_fraction'], pad
  assert pad['minimum_stencil_web_mm']>=.15 and pad['minimum_area_ratio_at_0p125mm']>.66, pad
 for layer,side,documented_cuts in [('F.Paste','top',43),('B.Paste','bottom',234)]:
  stencil=apertures['order_stencil']['sides'][layer]
  expected={row['Ref'] for row in rows if row['Side']==side}
  assert set(stencil['component_references'])==expected, (layer,stencil)
  assert stencil['cuts']==documented_cuts, (layer,stencil)
  assert not stencil['standard_thicknesses']['0.12']['cuts_below_screen'], (layer,stencil)
 render_prose_and_index(out,revision_label,m05_dir,inputs,mapping,copied_prose)
 inputs['scripts/build_e73_delivery.py']=sha(Path(__file__))
 manifest=dict(revision=revision,status='draft-delivery-engineering-review-not-order-release',production_approved=False,physical_verification=False,source_PCB_sha256=sha(board),source_sha256=inputs,source_mapping=mapping,mechanical_first_article=prototype,ordinary_SLA_relieved_trial=ordinary_sla_trial(prototype),pending=['Retainer manufacturing process, physical routing and service','Closed-case insertion and withdrawal qualification','Charging and pack first-article acceptance and factory CAM review','Whole-device USB port current and hot-plug inrush','Physical acceptance'],files_sha256={str(p.relative_to(out)):sha(p)for p in sorted(out.rglob('*'))if p.is_file()and p!=out/'manifest.json'and p.name!='.DS_Store'})
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print('Delivery review assets assembled:',out)
if __name__=='__main__':main()
