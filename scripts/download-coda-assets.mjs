// Run only against the private inventory; signed URLs never enter git or public output.
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const privateRoot=process.env.DEMCLUBS_SOURCE_DIR||fileURLToPath(new URL('../../demclubs-migration-private',import.meta.url));
const plan=JSON.parse(await readFile(`${privateRoot}/asset-download-plan.json`,'utf8'));
const dir=new URL('../website/public/media/coda/',import.meta.url);await mkdir(dir,{recursive:true});
const results={};
async function download(a){
 let url=a.url;
 const driveId=url.match(/drive\.google\.com\/file\/d\/([^/]+)/)?.[1]||url.match(/drive\.google\.com\/open\?id=([^&]+)/)?.[1];
 if(driveId)url=`https://drive.google.com/uc?export=download&id=${driveId}`;
 try{
  const res=await fetch(url,{signal:AbortSignal.timeout(30000)});if(!res.ok)throw Error(`HTTP ${res.status}`);
  const type=res.headers.get('content-type')||'';if(type.includes('text/html'))throw Error('HTML response; permission or download page, not an asset');
  const bytes=Buffer.from(await res.arrayBuffer());
  const ext=type.includes('pdf')?'pdf':type.includes('webp')?'webp':type.includes('png')?'png':type.includes('jpeg')?'jpg':type.includes('gif')?'gif':type.includes('svg')?'svg':type.includes('presentationml')?'pptx':type.includes('ms-powerpoint')?'ppt':type.includes('wordprocessingml')?'docx':a.name.match(/\.(pdf|pptx?|docx?|zip)$/i)?.[1]||url.match(/\.(pdf|pptx?|docx?|zip)(?:[?#]|$)/i)?.[1]||'bin';
  const file=`${a.id}.${ext}`;await writeFile(new URL(file,dir),bytes);
  results[a.id]={path:`/media/coda/${file}`,bytes:bytes.length,type,sha256:createHash('sha256').update(bytes).digest('hex'),status:'downloaded'};
 }catch(e){results[a.id]={status:'external-reference',error:e.message};}
}
const allowed=plan.filter(a=>a.previewAllowed);
for(let i=0;i<allowed.length;i+=4)await Promise.all(allowed.slice(i,i+4).map(download));
await writeFile(`${privateRoot}/download-results.json`,JSON.stringify(results,null,2));
await writeFile(new URL('../inventory/asset-download-status.json',import.meta.url),JSON.stringify(results,null,2));
console.log(JSON.stringify({total:allowed.length,downloaded:Object.values(results).filter(x=>x.path).length,unavailable:Object.entries(results).filter(([,x])=>!x.path)},null,2));
