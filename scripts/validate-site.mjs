import {readFile,readdir,stat,access} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import path from 'node:path';
const fail=[];const entries=JSON.parse(await readFile('website/src/content-index.json','utf8'));const map=JSON.parse(await readFile('inventory/publication-map.json','utf8'));
if(map.length!==74)fail.push(`Inventory has ${map.length} pages, expected 74`);
if(new Set(map.map(x=>x.sourcePage)).size!==74)fail.push('Duplicate source page');
if(new Set(map.map(x=>x.proposedUrl)).size!==74)fail.push('Duplicate proposed URL');
const exists=async f=>{try{await access(f);return true;}catch{return false;}};
const files=async dir=>(await Promise.all((await readdir(dir,{withFileTypes:true})).map(async e=>e.isDirectory()?files(path.join(dir,e.name)):[path.join(dir,e.name)]))).flat();
for(const e of entries){
 const target=path.join('dist',e.url,'index.html');if(!await exists(target))fail.push(`Missing ${e.url}`);
 const source=await readFile(path.join('website/src',e.file),'utf8');if(/<block\b|<\/block>/.test(source))fail.push(`Unconverted Coda markup ${e.url}`);
}
const htmlFiles=(await files('dist')).filter(f=>f.endsWith('.html')&&!f.startsWith('dist/bylaws/'));
let checkedLinks=0;
for(const f of htmlFiles){
 const body=await readFile(f,'utf8');
 for(const m of body.matchAll(/(?:href|src)="([^"#]+)"/g)){
  const href=m[1].replaceAll('&amp;','&');if(!href.startsWith('/'))continue;checkedLinks++;
  const pathname=decodeURIComponent(href.split(/[?#]/)[0]);const target=path.join('dist',pathname);
  if(!await exists(target)&&!await exists(path.join(target,'index.html')))fail.push(`Broken local link ${href} in ${f}`);
 }
 if(/https:\/\/coda\.io\/blobs\//.test(body))fail.push(`Signed Coda blob remains in ${f}`);
 if(/https:\/\/coda\.io\/d\/_d0im_UNe_ZY/.test(body))fail.push(`Unmigrated Coda page link in ${f}`);
 if(/source-pages\.json|source-tables\.json|Form Results/.test(body))fail.push(`Administrative content in ${f}`);
}
const published=await files('dist');for(const f of published)if(/private-inventory|publication-map|source-pages|source-tables/.test(f))fail.push(`Private inventory leaked: ${f}`);
// The first migration used a byte-identical baseline. An explicitly approved
// header edit is now recorded as a strict per-file manifest, retaining that baseline.
const baseline=process.env.DEMCLUBS_BASELINE||path.resolve('../demclubs-migration-private/bylaws-baseline');let identical=0;
const approvedPath='inventory/bylaws-approved-output.json';
if(await exists(approvedPath)){
 const approved=JSON.parse(await readFile(approvedPath,'utf8'));
 const after=await files('dist/bylaws');
 if(after.length!==Object.keys(approved.files).length)fail.push('Bylaws approved file count changed');
 for(const [relative,hash] of Object.entries(approved.files)){
  const target=path.join('dist/bylaws',relative);
  if(!await exists(target)){fail.push(`Missing approved Bylaws file ${relative}`);continue;}
  const bytes=await readFile(target);
  if(createHash('sha256').update(bytes).digest('hex')!==hash)fail.push(`Changed approved Bylaws output ${relative}`);
  if(await exists(path.join(baseline,relative))&&(await readFile(path.join(baseline,relative))).equals(bytes))identical++;
 }
}else if(await exists(baseline)){
 const before=await files(baseline);const after=await files('dist/bylaws');if(before.length!==after.length)fail.push('Bylaws file count changed');
 for(const f of before){const relative=path.relative(baseline,f);const target=path.join('dist/bylaws',relative);if(!await exists(target)){fail.push(`Missing Bylaws file ${relative}`);continue;}const a=await readFile(f),b=await readFile(target);if(!a.equals(b))fail.push(`Changed Bylaws output ${relative}`);else identical++;}
}
const result={sourcePages:map.length,manualPages:entries.filter(e=>e.group==='manual').length,astroSourcePages:entries.length,htmlPages:htmlFiles.length,checkedLocalLinks:checkedLinks,identicalBylawsFiles:identical,failures:fail};
await readFile('dist/bylaws/index.html');console.log(JSON.stringify(result,null,2));
await import('node:fs/promises').then(fs=>fs.writeFile('inventory/validation.json',JSON.stringify(result,null,2)+'\n'));
if(fail.length)process.exitCode=1;
