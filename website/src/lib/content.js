import {marked,Renderer} from 'marked';
import entries from '../content-index.json';
const sources=import.meta.glob('../content/*.md',{query:'?raw',import:'default',eager:true});
export {entries};
export function render(entry){
 const md=sources[`../${entry.file}`];
 if(typeof md!=='string')throw new Error(`Missing content: ${entry.file}`);
 const headings=[];const counts=new Map();const renderer=new Renderer();
 renderer.heading=function({tokens,depth}){const text=this.parser.parseInline(tokens);const plain=text.replace(/<[^>]+>/g,'');let id=plain.toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'');const count=counts.get(id)||0;counts.set(id,count+1);if(count)id+=`-${count+1}`;headings.push({text:plain,id,depth});return `<h${depth} id="${id}">${text}</h${depth}>`;};
 return {html:marked.parse(md,{renderer}),headings};
}
