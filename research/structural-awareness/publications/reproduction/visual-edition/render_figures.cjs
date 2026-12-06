/* Render the reproducible SVG sources to the PNG files embedded in Docs.
   Requires sharp. Set SHARP_MODULE to its installed entrypoint if needed. */
const fs=require('node:fs/promises');
const path=require('node:path');
const sharp=require(process.env.SHARP_MODULE||'sharp');
(async()=>{
 const root=path.resolve(process.argv[2]||'.');
 const names=(await fs.readdir(root)).filter(n=>/^(P[1-4]|R[1-3]|A4-S1)_F\d\d\.svg$/.test(n)).sort();
 let records=[];
 for(const n of names){
  const data=await fs.readFile(path.join(root,n));
  const dest=path.join(root,n.replace(/\.svg$/,'.png'));
  await sharp(data,{density:192}).resize({width:2400}).png().toFile(dest);
  let meta=await sharp(dest).metadata();records.push({file:path.basename(dest),width:meta.width,height:meta.height});
 }
 await fs.writeFile(path.join(root,'raster-sizes.json'),JSON.stringify(records,null,2));
 console.log(JSON.stringify({rendered:records.length,pixels:records.reduce((s,r)=>s+r.width*r.height,0)}));
})().catch(e=>{console.error(e);process.exit(1)});
