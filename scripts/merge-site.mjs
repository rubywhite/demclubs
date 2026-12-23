import {cp,readFile,writeFile} from 'node:fs/promises';
// The existing Bylaws build owns dist/bylaws. Astro owns .build/site.
// Never clean the assembled output after the React build has finished.
await cp('.build/site','dist',{recursive:true});
const production=process.env.CONTEXT==='production'||process.env.SITE_ENV==='production';
await writeFile('dist/robots.txt',production?'User-agent: *\nAllow: /\nSitemap: https://www.demclubs.org/sitemap.xml\n':'User-agent: *\nDisallow: /\n');
const entries=JSON.parse(await readFile('website/src/content-index.json','utf8'));
const urls=[...new Set([...entries.map(e=>e.url),'/about/','/bylaws/'])];
await writeFile('dist/sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+urls.map(url=>'<url><loc>https://www.demclubs.org'+url+'</loc></url>').join('')+'</urlset>\n');
console.log('Assembled Astro pages and preserved /bylaws/ application in dist.');
