import argparse, json, pathlib, sys
LIBS = ('knowledge','tools','cases','evaluation','evidence','assets','profile')
p=argparse.ArgumentParser(); p.add_argument('--root',default='~/.reif/v1'); p.add_argument('action',choices=['init','index','search','validate']); p.add_argument('query',nargs='?',default=''); a=p.parse_args(); root=pathlib.Path(a.root).expanduser().resolve()
if a.action=='init':
 for d in LIBS+('registry',): (root/d).mkdir(parents=True,exist_ok=True)
 print(root); sys.exit(0)
records=[]; errors=[]
for d in LIBS:
 for f in sorted((root/d).glob('**/*.json')):
  if not f.resolve().is_relative_to(root): continue
  try:
   x=json.loads(f.read_text(encoding='utf-8')); assert isinstance(x,dict)
   for k in ('id','title','summary','tags','status','source_refs','test_refs','version','updated_at','license'): assert k in x,k
   assert x['status'] in ('observed','documented','hypothesis','verified','rejected')
   if x['status']=='verified': assert x['source_refs'] and x['test_refs'],'verified requires evidence and tests'
   records.append(dict(x,path=str(f.relative_to(root))))
  except Exception as e: errors.append(str(f)+': '+str(e))
if a.action=='index':
 (root/'registry').mkdir(parents=True,exist_ok=True); (root/'registry/index.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf-8')
elif a.action=='search':
 print(json.dumps([x for x in records if a.query.casefold() in json.dumps(x,ensure_ascii=False).casefold()],ensure_ascii=False,indent=2))
else: print(json.dumps({'records':len(records),'errors':errors},ensure_ascii=False))
if errors: print('\n'.join(errors),file=sys.stderr); sys.exit(1)
