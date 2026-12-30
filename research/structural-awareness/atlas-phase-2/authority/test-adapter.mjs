import {positionLayer,readOccurrence,reviewAffected} from './adapter.mjs';
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const data=JSON.parse(readFileSync('site/atlas.json'));
const rev=data.paths['tegrity.ai'].position.graph_revision;
// UTF-8 bytes only for the test budget. Supply o200k_base for token accounting.
const graph=positionLayer(data,rev,'https://example.org/',s=>Buffer.byteLength(s),'test-bytes');
let matched=0,pending=0;
for(const [domain,path] of Object.entries(data.paths)){
 let prev;
 for(let i=0;i<path.steps.length;i++){
   const r=readOccurrence(graph,path,i,'tokens=2000000',domain,prev);
   if(r.state==='REVIEW_PENDING'){console.log(domain,r,path.steps[i].from,path.steps[i].to);pending++;break}
   assert.equal(r.positions[0].role,path.steps[i].abcd);
   assert.equal(r.positions[0].edge,path.steps[i].edge_id);
   assert.equal(r.boundary.coverage,'UNKNOWN');
   prev=r.frame.step;matched++;
 }
}
assert.deepEqual(reviewAffected({lot:'7'},{lot:'8'},{permit:['lot']}),['lot','permit']);
console.log({matched,pending});
assert.equal(matched,25);
assert.equal(readOccurrence(graph,data.paths['jubap.net'],0,'sentido=entrantes&tokens=2000000','blocked').state,'REVIEW_PENDING');
