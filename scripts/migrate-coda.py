"""One-time, local migration. Raw Coda exports stay outside this public repository."""
import json,re,pathlib,html,hashlib,collections,csv,os
ROOT=pathlib.Path(__file__).resolve().parents[1]
PRIVATE=pathlib.Path(os.environ.get('DEMCLUBS_SOURCE_DIR',ROOT.parent/'demclubs-migration-private'))
source=json.loads((PRIVATE/'source-pages.json').read_text())
tables=json.loads((PRIVATE/'source-tables.json').read_text())
pages=source['outline']['pages']; byid={p['pageUri']:p for p in pages}
manual='pages/section-oavA1q2Uxq'; tech='pages/section-iwmIBfHVV8'
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def under(p,id):
 while p:
  if p['pageUri']==id:return True
  p=byid.get(p.get('parentPageUri'))
 return False
def hidden(p):return p['isHidden'] or bool(p.get('parentPageUri') and hidden(byid[p['parentPageUri']]))
def route(p):
 if p['title']=='Home':return '/'
 if under(p,manual):
  if p['pageUri']==manual:return '/club-manual/'
  return '/club-manual/'+('appendices/' if p.get('parentPageUri')=='pages/section-VZwDtxc4la' else '')+slug(p['title'])+'/'
 if under(p,tech):
  if p['pageUri']==tech:return '/tech-tools/'
  return '/tech-tools/'+('conferencing/' if p.get('parentPageUri')=='pages/section-EYxzqDj7u3' else '')+slug(p['title'])+'/'
 if p['title']=='Links':return '/resources/'
 if under(p,'pages/section-qT07GsEl2S'):
  if p['title']=='Clubs':return '/clubs/'
  return '/clubs/'+('geographic/' if p['title']in['North','East','South','Metro West'] else '')+slug(p['title'])+'/'
 if p['title']=='Calendar':return '/calendar/'
 if p['title']=='Videos':return '/resources/videos/'
 if p['title']in['Contacts','GO Team Liaisons','Geographic','Dem Clubs Table','Statistics','Dem Clubs by Area','Gender of President']:return '/internal/'+slug(p['title'])+'/'
 if under(p,'pages/section-25FIrEwIrh'):return '/help/'+('' if p['title']=='Help' else slug(p['title'])+'/')
 return '/archive/'+slug(p['title'])+'/'
def status(p):
 if under(p,manual):return 'preview-public' if p['title']!='District Lookups' else 'preview-official-lookup; submissions-private'
 if under(p,tech):return 'preview-public' if not hidden(p) else 'hold-hidden-empty'
 if p['title']in['Home','Links','Videos']:return 'preview-public'
 if p['title']=='Calendar':return 'hold-live-feed-design'
 if under(p,'pages/section-qT07GsEl2S'):return 'hold-public-field-review'
 if p['title']in['Contacts','GO Team Liaisons','Geographic','Dem Clubs Table','Statistics','Dem Clubs by Area','Gender of President']:return 'private-admin'
 return 'hold-hidden-review'
def reason(p):
 s=status(p)
 if s=='preview-public':return 'Editorial content migrated; source visibility retained here for publication review.'
 if 'lookup' in s:return 'Coda Pack form replaced by official lookup link; 3 saved address submissions excluded.'
 if 'feed' in s:return 'Synced calendar requires a maintained public feed; attendee and sync-account fields excluded.'
 if 'field' in s:return 'Directory needs a public-field whitelist; officer contacts, EIN and administrative fields withheld.'
 if s=='private-admin':return 'Administrative or personal data; no public output.'
 return 'Hidden source or archive; preserved privately pending editorial publication decision.'
def stable(url):return url.split('?')[0] if '/blobs/' in url else url
assets={}; links={}
def collect(obj,owner,kind='reference'):
 if isinstance(obj,dict):
  if isinstance(obj.get('url'),str):addurl(obj['url'],owner,kind,obj.get('name',''))
  for v in obj.values():collect(v,owner,kind)
 elif isinstance(obj,list):
  for v in obj:collect(v,owner,kind)
 elif isinstance(obj,str):
  for u in re.findall(r'https?://[^\s<>"\)]+',obj):addurl(u.rstrip('.,'),owner,kind)
def addurl(u,owner,kind,name=''):
 if not u.startswith(('http://','https://')):return
 key=stable(u); entry=links.setdefault(key,{'url':key,'owners':[],'kind':kind})
 if owner not in entry['owners']:entry['owners'].append(owner)
 isasset='/blobs/' in u or re.search(r'\.(pdf|pptx?|docx?|png|jpe?g|webp|gif|svg|zip)(?:[?#]|$)',u,re.I) or 'drive.google.com/file/' in u or 'drive.google.com/open?' in u
 if isasset:
  a=assets.setdefault(key,{'url':u,'origin':key,'owners':[],'kind':kind,'name':name})
  if owner not in a['owners']:a['owners'].append(owner)
  if name and not a['name']:a['name']=name
for p in pages:
 collect(source['pages'][p['pageUri']],p['pageUri'])
 if p.get('coverPhoto'):addurl(p['coverPhoto']['url'],p['pageUri'],'cover')
for id,r in tables['rows'].items():collect(r,id,'table-cell')
for id,a in enumerate(assets.values(),1):a['id']=f'asset-{id:03d}';a['previewAllowed']=any(o in byid and status(byid[o]).startswith('preview') for o in a['owners']) or any(o in ['tables/grid--rnuDRLir9','tables/grid-Ub9y9Ui-EK','tables/grid-3kBrDrbyjl','tables/grid-KNHLeoccu-']for o in a['owners'])
(PRIVATE/'asset-download-plan.json').write_text(json.dumps(list(assets.values()),indent=2))
inventory=ROOT/'inventory';inventory.mkdir(exist_ok=True)
publication=[]
for p in pages:
 c=source['pages'][p['pageUri']]
 publication.append({'title':p['title'],'sourcePage':p['pageUri'],'parent':p.get('parentPageUri'),'sourceHidden':p['isHidden'],'effectivelyHidden':hidden(p),'proposedUrl':route(p),'status':status(p),'reason':reason(p),'blocks':c['totalBlocks'],'tables':len(c['tables']),'commentThreads':len(c['commentThreads']),'updatedAt':p['updatedAt']})
(inventory/'publication-map.json').write_text(json.dumps(publication,indent=2))
with (inventory/'publication-map.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=publication[0].keys());w.writeheader();w.writerows(publication)
(inventory/'url-publication-map.md').write_text('# URL and publication map\n\nAll 74 Coda pages are accounted for. “Preview” is a local review status, not approval to publish previously hidden material. Hidden ancestors are included in effective visibility. Administrative raw exports are outside this public repository.\n\n| Source page | Proposed URL | Source hidden / effective hidden | Publication status |\n|---|---|---|---|\n'+'\n'.join(f"| {p['title']} | {p['proposedUrl']} | {p['sourceHidden']} / {p['effectivelyHidden']} | {p['status']} |" for p in publication)+'\n')
tablemap=[]
for id,t in tables['tables'].items():
 r=tables['rows'][id]
 tablemap.append({'source':id,'name':t['name'],'kind':t['gridType'],'sourceTable':t.get('sourceTableUri'),'expectedRows':t['rowCount'],'exportedRows':len(r['rows']),'sourcePages':t['sourcePages'],'columns':[{'name':c['name'],'computed':bool(c.get('formula'))}for c in t['columns']],'views':[{'name':v['name'],'layout':v.get('viewLayout'),'hiddenColumns':len(v.get('hiddenColumnIds',[])),'hasFilter':bool(v.get('sharedFilter'))}for v in t['views']],'publication':'preview-static-table' if id in ['tables/grid--rnuDRLir9','tables/grid-Ub9y9Ui-EK','tables/grid-3kBrDrbyjl','tables/grid-KNHLeoccu-'] else 'hold-private-review'})
(inventory/'table-inventory.json').write_text(json.dumps(tablemap,indent=2))
# Only editorial asset metadata belongs in the public repository. Full manifest is private.
(inventory/'asset-inventory.json').write_text(json.dumps([{k:v for k,v in a.items()if k!='url'}for a in assets.values()if a['previewAllowed']],indent=2))
(inventory/'link-inventory.json').write_text(json.dumps([v for v in links.values()if any(o in byid and status(byid[o]).startswith('preview') for o in v['owners'])],indent=2))
content=ROOT/'website/src/content';content.mkdir(parents=True,exist_ok=True)
downloaded=json.loads((PRIVATE/'download-results.json').read_text())if(PRIVATE/'download-results.json').exists()else{}
localbyorigin={a['origin']:downloaded[a['id']]['path']for a in assets.values()if a['id']in downloaded and downloaded[a['id']].get('path')}
def rewrite(u):
 if stable(u)in localbyorigin:return localbyorigin[stable(u)]
 if 'coda.io/d/_d0im_UNe_ZY/'in u:
  tail=u.rsplit('_su',1)[-1].split('#')[0]
  matches=[p for p in pages if p['pageUri'].endswith(tail)]
  if len(matches)==1 and status(matches[0]).startswith('preview'):return route(matches[0])
  if 'Club-Manual' in u:return '/club-manual/'
 return u
def slate(x):
 if x is None:return ''
 if isinstance(x,(float,int)):return str(x)
 if isinstance(x,str):return html.escape(x)
 if isinstance(x,list):return ', '.join(slate(v)for v in x)
 if 'url'in x:return '<a href="'+html.escape(rewrite(x['url']),quote=True)+'">'+html.escape(x.get('name')or x['url'])+'</a>'
 if x.get('type')=='dt':return html.escape(x.get('input',''))
 if x.get('type')=='num':return html.escape(str(x.get('scalar',x.get('value',x.get('num','')))))
 if 'text'in x:
  s=html.escape(x['text']);return '<strong>'+s+'</strong>' if x.get('bold')else s
 if 'value'in x:return slate(x['value'])
 if 'root'in x:return slate(x['root'])
 if 'children'in x:
  s=''.join(slate(v)for v in x['children']);return '<p>'+s+'</p>' if x.get('type')=='Line'else s
 return html.escape(str(x.get('name',x.get('content',''))))
def tablehtml(t):
 if t['tableUri']=='tables/grid-_sIBIJ-bge' or t.get('sourceTableUri')=='tables/grid-_sIBIJ-bge':return ''
 cols=t['columns'];view=(t.get('views')or[{}])[0];hiddenids=view.get('hiddenColumnIds',[])
 order=view.get('orderedColumnIds')or[c['columnId']for c in cols]
 cols=sorted([c for c in cols if c['columnId']not in hiddenids],key=lambda c:order.index(c['columnId'])if c['columnId']in order else 1000)
 r=tables['rows'][t['tableUri']]['rows']
 return '<div class="table-scroll" tabindex="0" role="region" aria-label="'+html.escape(t['name'])+'"><table><caption>'+html.escape(t['name'])+'</caption><thead><tr>'+''.join('<th scope="col">'+html.escape(c['name'])+'</th>'for c in cols)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+slate(row['values'].get(c['columnId'],{}).get('value'))+'</td>'for c in cols)+'</tr>'for row in r)+'</tbody></table></div>'
entries=[]
for p in pages:
 if not status(p).startswith('preview'):continue
 c=source['pages'][p['pageUri']];md=c['content'];tablebyid={t['tableUri'].rsplit('/',1)[-1]:t for t in c['tables']}
 def block(m):
  id,body=m.group(1),m.group(2)
  if id in tablebyid:return tablehtml(tablebyid[id])
  body=re.sub(r'^# ', '## ',body)
  return '<span id="'+id+'"></span>\n\n'+body
 md=re.sub(r'<block id="([^"]+)"[^>]*>(.*?)</block>',block,md,flags=re.S)
 md=re.sub(r'\[https://coda\.io/d/_d0im_UNe_ZY/[^]]+\]\(([^)]+)\)',lambda m:'['+next((q['title'] for q in pages if route(q)==rewrite(m[1])), 'Related guidance')+']('+rewrite(m[1])+')',md)
 md=re.sub(r'\]\(([^)]+)\)',lambda m:']('+rewrite(m[1])+')',md)
 if p['title']=='District Lookups':md='Find your California State Senate and Assembly representatives using the official address lookup.\n\n[Find your California representatives](https://findyourrep.legislature.ca.gov/)\n\nThe lookup runs on the California Legislature website. DemClubs does not collect or store the address you enter there.'
 # No source comments were returned for Sample Bylaws despite its introductory reference to annotations.
 path=route(p);f=content/(path.strip('/').replace('/','--')or'coda-home');f=f.with_suffix('.md');f.write_text(md+'\n')
 entries.append({'title':p['title'],'url':path,'sourceId':p['pageUri'],'parent':route(byid[p['parentPageUri']])if p.get('parentPageUri') else None,'file':str(f.relative_to(ROOT/'website/src')),'group':'manual' if under(p,manual)else'tools'if under(p,tech)else'resources','sourceHidden':hidden(p),'modified':p['updatedAt']})
(ROOT/'website/src/content-index.json').write_text(json.dumps(entries,indent=2))
print(json.dumps({'pages':len(pages),'previewPages':len(entries),'ownHidden':sum(p['isHidden']for p in pages),'effectiveHidden':sum(hidden(p)for p in pages),'tablesAndViews':len(tablemap),'assets':len(assets),'previewAssets':sum(a['previewAllowed']for a in assets.values())},indent=2))
