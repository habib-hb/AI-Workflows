#!/usr/bin/env python3
import pathlib, re, sys, hashlib, json
BASE=pathlib.Path.home()/'workspace/frame-house'
ORDER=['frame_house_router.md','frame_house_step1_story_bible_beatsheet.md','frame_house_step2_casting_world_variants.md','frame_house_step3_chosen_world_sheets.md','frame_house_step4_prompt_pack.md','frame_house_step5_video_prompt_forge.md','frame_house_reference_core_fix_codes.md']
def files(variant):
 d=BASE/variant
 return ORDER+[p.name for p in sorted(d.glob('style-*.md'))]
def combine(variant,out):
 parts=[f'# WORKFLOW COMBINED — {variant}\n<!-- Authoring/audit surface. Production uses split step files. Segment markers are load-bearing. -->\n']
 for name in files(variant):
  text=(BASE/variant/name).read_text().rstrip()
  parts.append(f'\n<!-- SEGMENT: {name} -->\n{text}\n<!-- /SEGMENT: {name} -->\n')
 pathlib.Path(out).write_text(''.join(parts))
 print(json.dumps({'ok':True,'segments':files(variant),'out':out}))
def split(variant,src):
 text=pathlib.Path(src).read_text()
 found=re.findall(r'<!-- SEGMENT: ([^ ]+) -->\n(.*?)\n<!-- /SEGMENT: \1 -->',text,re.S)
 names=[n for n,_ in found]; expected=files(variant)
 if names!=expected: print(json.dumps({'ok':False,'expected':expected,'found':names})); sys.exit(1)
 changed=[]
 for name,body in found:
  p=BASE/variant/name; new=body.rstrip()+'\n'
  if not p.exists() or p.read_text()!=new: p.write_text(new); changed.append(name)
 print(json.dumps({'ok':True,'changed':changed,'hashes':{n:hashlib.sha256((BASE/variant/n).read_bytes()).hexdigest() for n in names}}))
if __name__=='__main__':
 cmd,variant,path=sys.argv[1],sys.argv[2],sys.argv[3]
 combine(variant,path) if cmd=='combine' else split(variant,path)
