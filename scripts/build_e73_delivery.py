#!/usr/bin/env python3
"""Assemble source-bound E73 delivery assets; incomplete gates stay explicit.

No order authorization is issued. Re-run after all current source checks and
firmware publication. The web index works offline, without a build server.
"""
import argparse,hashlib,json,os,shutil,subprocess,zipfile,re,html,csv,tempfile
from pathlib import Path
from posixpath import relpath
from check_e73_delivery import (
    first_article_keys, LEGACY_RETAINER_FILES, RETAINER_ARCHIVE,
    RETAINER_DIR, RETAINER_SCREEN, ordinary_sla_trial, retainer_process_screen,
)
ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'hardware/e73-hhkb-corner'
CLI=os.environ.get('KICAD_CLI','/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli')
KICAD_PYTHON=os.environ.get('KICAD_PYTHON','/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3')
AUDIT_PYTHON=os.environ.get('AUDIT_PYTHON','3.14.7')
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


def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path,default=ROOT/'delivery/YETI60-E73');args=parser.parse_args();out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
 native=json.loads((BASE/'audit/placement-check.json').read_text());assert native['electrical_routing_complete']
 (out/'06-validation/aperture-trial.json').unlink(missing_ok=True)
 for name in ['placement-check','USB-reference','corner-fit','harness-study','harness-drawing','retention-study','retention-prints','retention-drawing','power-process','usb-host-current','usb-signal','radio-path','bench-power-plan','service-motion','service-leads','service-reference','service-case-m05','service-case-m05-render','m05-harness','m05-wire-spec','m05-harness-plan','m05-lift','m05-tool','m05-tool-drawing','m05-parking-support','m05-parking-support-render']:
  report=json.loads((BASE/'audit'/f'{name}.json').read_text())
  for path,digest in report['source_sha256'].items():assert sha(ROOT/path)==digest,('Stale delivery input',path)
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
  for path,digest in render_report[section].items():assert sha(ROOT/path)==digest,('Stale assembly rendering',path)
 guide=json.loads((BASE/'audit/solder-guide.json').read_text());assert guide['placed_exactly_once']==75 and guide['calibration_positions']==60
 for section in ['source_sha256','outputs']:
  for path,digest in guide[section].items():assert sha(ROOT/path)==digest,('Stale soldering guide',path)
 subprocess.run(['python3',str(ROOT/'scripts/check_e73_corner_firmware.py')],check=True)
 revision_path=ROOT/'hardware/e73-corner-spec.json'
 revision=json.loads(revision_path.read_text())['revision']
 revision_label=revision.removeprefix('YETI60-E73-HHKB-')
 inputs={'scripts/build_e73_delivery.py':sha(Path(__file__)),
         str(revision_path.relative_to(ROOT)):sha(revision_path)};mapping={}
 def copy(rel,target):
  source=ROOT/rel;dest=out/target;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest);inputs[rel]=sha(source);mapping[rel]=target
 copy('scripts/check_e73_delivery.py','verify.py')
 for p in sorted(BASE.iterdir()):
  if p.suffix in ['.kicad_pcb','.kicad_pro','.kicad_sch','.kicad_sym']or p.name in ['fp-lib-table','sym-lib-table']:copy(str(p.relative_to(ROOT)),'01-pcb/source/'+p.name)
 for folder in ['YAECKB.pretty','models']:
  for p in sorted((BASE/folder).rglob('*')):
   if p.is_file()and p.name!='.DS_Store':copy(str(p.relative_to(ROOT)),'01-pcb/source/'+str(p.relative_to(BASE)))
 for name in ['mainboard-purchase.csv','mainboard-purchase.zh-CN.csv','components.json']:copy('hardware/e73-hhkb-corner/'+name,'03-bom/'+name)
 for rel,target in [('hardware/ec60-nrf52840/LICENSE.EC60','licenses/LICENSE.EC60'),('firmware/LICENSE.GPL-2.0','licenses/LICENSE.GPL-2.0'),('hardware/usb-daughterboard/LICENSE.upstream','licenses/LICENSE.UDB')]:copy(rel,target)
 for name in ['README.md','README.zh-CN.md']:copy(name,'03-bom/materials'+('.zh-CN'if 'zh-CN'in name else '')+'.md')
 for rel,target in [('mechanical/generated/yeti60-top.step','02-mechanical/top.step'),('mechanical/e73-fit/yeti60-e73-niz-m01.dxf','02-mechanical/steel-plate.dxf'),('mechanical/generated/yeti60-standoff-46.step','02-mechanical/standoff.step'),('mechanical/assembly-spec.json','02-mechanical/assembly-spec.json'),('mechanical/pcb-fabrication-spec.json','01-pcb/process-spec.json')]:copy(rel,target)
 for old in ('02-mechanical/bottom.step','02-mechanical/bottom.stl',
             '02-mechanical/reference/m04-bottom.step','02-mechanical/reference/m04-bottom.stl'):
  (out/old).unlink(missing_ok=True)
 for rel in access_models:copy(rel,'02-mechanical/service-case-m05/'+Path(rel).name)
 for rel in harness_models:copy(rel,'02-mechanical/service-case-m05/harness/'+Path(rel).name)
 for rel in tool_models:copy(rel,'02-mechanical/service-case-m05/tool/'+Path(rel).name)
 for rel in parking_models:copy(rel,'02-mechanical/service-case-m05/parking-support/'+Path(rel).name)
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/export_e73_delivery_top.py'),'--output',str(out/'02-mechanical/top.stl')],check=True)
 inputs['scripts/export_e73_delivery_top.py']=sha(ROOT/'scripts/export_e73_delivery_top.py')
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/check_e73_print_fit.py'),
                 '--bundle',str(out)],check=True)
 print_fit=json.loads((out/'06-validation/m05-print-fit.json').read_text())
 inputs.update(print_fit['source_sha256'])
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_plate_coupon.py'),
                 '--output',str(out)],check=True)
 coupon=json.loads((out/'06-validation/plate-fit-coupon.json').read_text())
 inputs.update(coupon['source_sha256'])
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_antenna_plate_trial.py'),
                 '--output',str(out)],check=True)
 antenna_trial=json.loads((out/'06-validation/antenna-window-trial.json').read_text())
 inputs.update(antenna_trial['source_sha256'])
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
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
 docs={'docs/build/e73-delivery-start':'START-HERE','docs/build/e73-ordering-printing':'01-pcb/ordering-and-printing','docs/build/e73-project-files':'01-pcb/project-files','docs/build/e73-assembly-views':'04-assembly/assembly-views','docs/engineering/e73-retention':'04-assembly/retainers','docs/engineering/e73-corner-power-process':'06-validation/power-process','docs/testing/e73-first-article':'06-validation/first-article','docs/engineering/e73-corner-harness':'04-assembly/harness-routing','docs/engineering/e73-hhkb-corner':'06-validation/corner-review','docs/testing/e73-corner-firmware':'05-firmware/installation','docs/build/key-mechanism':'04-assembly/key-mechanism','docs/engineering/battery-pack-specification':'03-bom/battery-requirements'}
 docs['docs/engineering/e73-corner-service']='06-validation/case-service'
 docs['docs/build/e73-m05-prototype']='02-mechanical/service-case-m05/print-guide'
 docs['docs/build/e73-m05-service-tool']='02-mechanical/service-case-m05/tool-guide'
 docs['docs/build/e73-m05-parking-support']='02-mechanical/service-case-m05/parking-guide'
 docs['docs/testing/e73-bench-power']='06-validation/bench-power'
 docs['docs/testing/e73-ble-first-article']='06-validation/ble-first-article'
 docs['docs/testing/e73-usb-signal']='06-validation/usb-signal'
 docs['docs/engineering/e73-aperture-review']='06-validation/aperture-review'
 for source,target in docs.items():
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
 m05_dir='02-mechanical/service-case-m05/'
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
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_retained_guide_blanks.py'),
                 '--output',str(out)],check=True)
 retained_blanks = '06-validation/m05-retained-guide-blanks.json'
 blank_report = json.loads((out/retained_blanks).read_text())
 inputs.update(blank_report['source_sha256'])
 for path in [*blank_report['files_sha256'],retained_blanks]:
  mapping['delivery/YETI60-E73/'+path] = path
 recess_report = '06-validation/m05-usb-retainer-recess.json'
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/check_e73_retainer_recess.py'),
                 '--output',str(out/recess_report)],check=True)
 inputs.update(json.loads((out/recess_report).read_text())['source_sha256'])
 mapping['delivery/YETI60-E73/'+recess_report] = recess_report
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
                 str(ROOT/'requirements-audit.txt'),'python',str(ROOT/'scripts/build_e73_retainer_coupon.py'),
                 '--output',str(out)],check=True)
 retainer_coupon = '06-validation/m05-usb-retainer-coupon.json'
 coupon_report = json.loads((out/retainer_coupon).read_text())
 inputs.update(coupon_report['source_sha256'])
 for path in [*coupon_report['files_sha256'],retainer_coupon]:
  mapping['delivery/YETI60-E73/'+path] = path
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with-requirements',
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
 # Resolve both Markdown and HTML assets into the offline bundle.
 for rel,target in list(mapping.items()):
  if not target.endswith(('.md','.html')):continue
  def resolve(url):
   if re.match(r'^[a-z]+:|^#',url):return url
   raw,sep,anchor=url.partition('#');source=(ROOT/rel).parent/raw
   try:key=str(source.resolve().relative_to(ROOT))
   except ValueError:return url
   if key in mapping:
    import os
    dest=Path(os.path.relpath(out/mapping[key],(out/target).parent)).as_posix()
   else:dest='https://github.com/wZuck/YETI60/blob/master/'+key
   return dest+('#'+anchor if sep else '')
  p=out/target;text=p.read_text()
  if target.endswith('.md'):text=re.sub(r'\[([^\]]*)\]\(([^)]+)\)',lambda m:'['+m[1]+']('+resolve(m[2])+')',text)
  else:text=re.sub(r'(href|src)="([^"]+)"',lambda m:m[1]+'="'+html.escape(resolve(html.unescape(m[2])),quote=True)+'"',text)
  p.write_text(text)
 for zh in [False,True]:
  suffix='.zh-CN'if zh else '';p=out/('03-bom/materials'+suffix+'.md');text=p.read_text();heading='## 一把键盘需要准备的完整材料'if zh else '## Complete materials for one keyboard';text=text[text.index(heading):];text=text.split('\nConsolidated delivery folder')[0].split('\n集中交付目录')[0];nav='[English](materials.md) | [中文](materials.zh-CN.md)'if zh else 'English | [Chinese](materials.zh-CN.md)';p.write_text(nav+'\n\n'+text)
 cam=out/'01-pcb/gerbers';cam.mkdir(parents=True,exist_ok=True);board=BASE/'EC60-nRF52840.kicad_pcb'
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
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with','gerbonara==1.6.3','--with','shapely==2.1.2',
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
 sources={'capabilities':'https://jlcpcb.com/capabilities/Capabilities','stackup':'https://jlcpcb.com/impedance'}
 for zh in [False,True]:
  suffix='.zh-CN'if zh else '';lang='zh-CN'if zh else 'en'
  title='YETI60 / E73 交付目录'if zh else 'YETI60 / E73 delivery'
  status='工程审查版 · 尚未放行下单'if zh else 'ENGINEERING REVIEW · ORDER RELEASE OPEN'
  sections=[('00','从这里开始'if zh else 'Start here','START-HERE'+suffix+'.md','制作顺序'if zh else 'Build sequence'),('01','PCB 下单文件'if zh else 'PCB fabrication','01-pcb/YETI60-E73-gerbers-REVIEW.zip','Gerber ZIP'),('02','M05 首件外壳及线束'if zh else 'M05 prototype case and harness',m05_dir+'print-guide'+suffix+'.md','Print and route'),('03','材料及库存'if zh else 'Materials and inventory','03-bom/materials'+suffix+'.md','Materials'),('04','焊接与台架装配'if zh else 'Soldering and bench assembly','04-assembly/soldering'+suffix+'.html','PCB / bench guide'),('05','整机装配图'if zh else 'Full keyboard assembly','04-assembly/assembly-views'+suffix+'.html','Assembly views'),('06','固件与安装'if zh else 'Firmware installation','05-firmware/installation'+suffix+'.md','SWD / calibration'),('07','验收与边界'if zh else 'Validation and limits','06-validation/corner-review'+suffix+'.md','Current review')]
  notes=('主板按普通四层 FR-4、标称 1.6 mm、JLC04161H-7628、ENIG、机械贯通孔、过孔两面盖油审查；不选择盲埋孔、激光孔、树脂塞孔或铜盖帽。板框 285.0 × 94.6 mm；装配 1 块主板，数量按工厂起订量。已有 C5 子板保持不变，无需重做。钢定位板不是 PCB，也不是树脂打印件，使用 304 不锈钢，成品厚度 1.55–1.60 mm。外壳按毫米、100% 比例，工程树脂完全后固化；按装配规格修孔、冷粘嵌件，不将热熔嵌件压入热固性树脂。'if zh else 'Review the mainboard as ordinary 4-layer FR-4, nominal 1.6 mm, JLC04161H-7628, ENIG, mechanical through holes and both-side tented vias. No blind/buried/laser vias, resin fill or copper capping. Board envelope: 285.0 × 94.6 mm; install one mainboard, order quantity subject to the factory minimum. Reuse the existing C5 daughterboard. The plate is machined 304 stainless steel, finished 1.55–1.60 mm; it is neither a PCB nor a resin print. Case files use millimetres at 100% scale; fully post-cure engineering resin, finish bores and cold-bond inserts per the assembly specification.')
  pending=('首件试装选用 M05 底壳、两块检修盖及配套九线线束。整机渲染、打印清单和线长表均对应 M05。工厂阻焊对位、电池包确认、实际装拆及 USB／蓝牙／静电容／温升仍待实测。' if zh else 'The first article uses the M05 bottom, two access covers and matched nine-wire harness. The assembly views, print checklist and wire lengths all use M05. Factory mask registration, pack verification, physical case service and USB, BLE, sensing and thermal tests remain open.')
  if zh:sections=[(a,b,c,d)for (a,b,c,_),d in zip(sections,['制作顺序','Gerber 压缩包','打印与布线','完整材料表','焊接／台架教程','整机及爆炸图','SWD／校准教程','当前审查'])]
  quick_links=[
   ('KiCad 工程' if zh else 'KiCad project','01-pcb/project-files'+suffix+'.md'),
   ('PCB 与钢网下单参数' if zh else 'PCB and stencil order settings','01-pcb/ordering-and-printing'+suffix+'.md'),
   ('双面钢网压缩包' if zh else 'Two-sided stencil ZIP','01-pcb/YETI60-E73-stencils-REVIEW.zip'),
   ('上壳 STL' if zh else 'Top STL','02-mechanical/top.stl'),
   ('上壳 STEP' if zh else 'Top STEP','02-mechanical/top.step'),
   ('M05 底壳 STEP' if zh else 'M05 bottom STEP',m05_dir+'bottom-m05-REVIEW.step'),
   ('定位板 DXF' if zh else 'Plate DXF','02-mechanical/steel-plate.dxf'),
   ('采购清单 CSV' if zh else 'Purchase BOM CSV','03-bom/mainboard-purchase'+suffix+'.csv'),
   ('首件验收与逐键记录' if zh else 'First-article acceptance and key record','06-validation/first-article'+suffix+'.md'),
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
 subprocess.run(['uv','run','--offline','--python',AUDIT_PYTHON,'--with','markdown-it-py==4.0.0','python',str(ROOT/'scripts/render_e73_delivery_docs.py'),'--base',str(out)],check=True)
 inputs['scripts/render_e73_delivery_docs.py']=sha(ROOT/'scripts/render_e73_delivery_docs.py')
 manifest=dict(revision=revision,status='draft-delivery-engineering-review-not-order-release',production_approved=False,physical_verification=False,source_PCB_sha256=sha(board),source_sha256=inputs,source_mapping=mapping,mechanical_first_article=prototype,ordinary_SLA_relieved_trial=ordinary_sla_trial(prototype),pending=['Retainer manufacturing process, physical routing and service','Closed-case insertion and withdrawal qualification','Charging and pack first-article acceptance and factory CAM review','Whole-device USB port current and hot-plug inrush','Physical acceptance'],files_sha256={str(p.relative_to(out)):sha(p)for p in sorted(out.rglob('*'))if p.is_file()and p!=out/'manifest.json'and p.name!='.DS_Store'})
 (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print('Delivery review assets assembled:',out)
if __name__=='__main__':main()
