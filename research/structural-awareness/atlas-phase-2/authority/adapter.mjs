import {publicAtlas,nodeText,edgeText,reviewAffected} from './input/positioning.mjs';
export {reviewAffected};
// Project only the additional concept layer. Never mutate the full reader.
export function positionLayer(data,edition,url,count,encoding='o200k_base'){
 if(typeof count!=='function'||!edition)throw Error('Provide revision and tokenizer');
 const topics={}, clusters={atlas:'Atlas'};
 const nodes=Object.values(data.nodes).map(card=>{
   let n={id:card.id,title:card.label,summary:card.description,type:'concepto',tagWeights:{},clusters:['atlas'],
     url:url+card.id+'.html',original:card.original_url};
   n.contextTokens=count(nodeText(n,topics));
   n.positionHeaderTokens=count('# Positioning · '+n.title+'\nEntry concept: '+n.url+'\n\n');
   return n;
 });
 const index=new Map(nodes.map(n=>[n.id,n]));
 const edges=Object.entries(data.edges).map(([id,[a,b,p]])=>[id,a,b,p,data.annotations[id]||p,'','concepto']);
 const graph={tokenization:{encoding,accounting:'reading text only'},edition,nodes,edges,clusters,topics,positionings:{},documents:[],
   edgeTokenCosts:Object.fromEntries(edges.map(e=>[e[0],count(edgeText(e,index))])),
   sessionProfiles:{roles:{lector:{}},purposes:{explore:{}}}};
 return publicAtlas(graph,{id:'perspective-beyond-concepts',visibility:'public',edition,revision:edition});
}
// No route is inferred. A reading can omit a link through filtering, budget or a different traversal.
export function readOccurrence(atlas,path,i,params,walk,parent){
 const p=path.position,x=path.steps[i];
 if(!x||path.steps.slice(0,i).some(y=>y.abcd==='D'))throw Error('branch closed');
 if(x.prefix.join('/')!==path.prefix.slice(0,i+1).join('/')||x.from!==x.prefix.at(-1)||x.to!==path.prefix[i+1])throw Error('prefix mismatch');
 const q=new URLSearchParams(params);
 q.set('posicionamiento',x.from);
 if(!q.has('sentido'))q.set('sentido',x.direction==='forward'?'salientes':'entrantes');
 const {view,step}=atlas.read(q);
 const target=view.selection.find(n=>n.id===x.to&&n.routeEdge===x.edge_id&&n.parent===x.from);
 if(!target)return {state:'REVIEW_PENDING',cause:'EDGE_NOT_IN_READING',original:x.edge_id};
 return step({walk,step:walk+'-'+i,parent,producer:'Perspective Beyond G0',consumer:'reviewer',process:p.activity,
   question:p.question,scope:p.scope,observedAt:p.as_of,capability:p.capability,prefix:x.prefix,direction:x.direction},
   [{space:'perspective-beyond-concepts',revision:p.graph_revision,id:x.edge_id+'-'+i,node:x.to,edge:x.edge_id,
   role:x.abcd,basis:x.abcd_reason,locator:x.item_refs.join(', '),evidence:x.item_refs.join(', '),
   profileVersion:'00M/0.8',subjectScope:p.scope,issuer:x.reviewer,nativeResult:x.basis.delivered,state:'proposed'}]);
}
