"""Public Atlas phase 2 extension. No role is inferred from a node or a tag."""
from collections import defaultdict
JF={'A':['JF.F1','JF.F2','JF.F3'],'B':['JF.F2','JF.F3','JF.F4']}
REQUIRED='origin activity question scope capability as_of dictionary_version graph_revision'.split()

def walk(position,edges,proposals,budget=8):
    if any(not position.get(k) for k in REQUIRED):raise ValueError('incomplete position')
    prefix=[position['origin']]
    records=[]
    stop='END_OF_PROPOSAL'
    for p in proposals:
        if len(records)>=budget:
            stop='BUDGET';break
        edge=edges[p['edge_id']]
        a,b=edge[:2]
        if p['direction']=='reverse':a,b=b,a
        elif p['direction']!='forward':raise ValueError('direction')
        if a!=prefix[-1] or p['prefix']!=prefix:raise ValueError('stale or discontinuous path')
        if b in prefix:stop='CYCLE';break
        if p.get('relevant') is False:stop='CUT_NO_RELEVANCE';break
        role=p.get('abcd')
        if role in (None,'UNKNOWN','REVIEW_PENDING'):stop='REVIEW_PENDING';break
        if role not in ('A','B','C','D'):raise ValueError('role')
        if not all(p.get(k) for k in ('abcd_reason','item_refs','reviewer','confidence','basis')):
            stop='REVIEW_PENDING';break
        if not p['basis'].get({'A':'delivered','B':'method','C':'route','D':'material_barrier'}[role]):
            stop='REVIEW_PENDING';break
        records.append(dict(p,**{'from':a,'to':b,'eligible_jf':JF.get(role,[]),'as_of':position['as_of']}))
        prefix=prefix+[b]
        if role=='D':stop='D';break
    return dict(position=position,steps=records,terminal_kind=stop,prefix=prefix,
                review='proposal',independent_passes=0)

def compose(question,scope,cutoff,required,offers,mappings):
    """Match only explicitly comparable predicates. Keep the source position intact."""
    if not question or not scope or not required:raise ValueError('missing receiving position')
    matched=defaultdict(list);limits=[];roots=set()
    for x in offers:
        key=x.get('predicate')
        if not all(x.get(k) for k in ('producer','function','authority','scope','lineage','predicate','received','effective','expires','proposition')):
            limits.append('UNKNOWN');continue
        if x['scope']!=scope or (x['producer'],key) not in mappings or key not in required:
            limits.append('NOT_COMPOSABLE');continue
        if not (x['effective']<=cutoff<x['expires'] and x['received']<=cutoff):
            limits.append('OUT_OF_WINDOW');continue
        if x.get('role') not in ('A','B') or not x.get('basis') or x.get('value') is None:
            limits.append('UNRESOLVED');continue
        roots.add(x['lineage'])
        matched[key].append(x)
    missing=sorted(set(required)-matched.keys())
    conflicts=[k for k,v in matched.items() if len({x['value'] for x in v})>1]
    if conflicts:state='INCOMPATIBLE'
    elif not matched and 'UNKNOWN' in limits:state='UNKNOWN'
    elif not matched and 'NOT_COMPOSABLE' in limits:state='NOT_COMPOSABLE'
    elif missing or limits:state='INSUFFICIENT'
    else:state='COVERED'
    return dict(question=question,scope=scope,cutoff=cutoff,source_positions=offers,
        status=state,missing=missing,limits=limits,conflicts=conflicts,roots=sorted(roots),
        coverage=sorted(matched),self_limit='Sólo las fuentes y correspondencias declaradas. Dependencias indirectas sin comprobar.',
        grants_authority=False)
