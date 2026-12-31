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

def receive(offer,question,scope,cutoff,policy):
    """EHD local projection. Never inherit a sender's role or authorization."""
    sender=offer.get('role','UNKNOWN')
    result={'sender_role':sender,'receiver_role':'UNKNOWN','status':'UNKNOWN',
            'unreported':[k for k in ('B','C','D') if k!=sender and k not in offer.get('qualifiers',{})]}
    def end(status):
        return result|{'status':status}
    def absent(v):return v is None or v=='' or v=='UNKNOWN'
    fields=('producer','function','authority','scope','lineage','predicate','received',
            'effective','expires','proposition','profile_version','determination','basis')
    if any(absent(offer.get(k)) for k in fields) or absent(offer.get('value')):return result
    if not isinstance(offer.get('unknown_qualifiers'),list):return result
    if not policy or offer['scope']!=scope:return end('NOT_COMPOSABLE')
    if not isinstance(policy,dict):return end('REVIEW_PENDING')
    if (policy.get('question'),policy.get('scope'),policy.get('profile_version'),
        policy.get('proposition'),policy.get('function'),policy.get('authority'))!=(
        question,scope,offer['profile_version'],offer['proposition'],offer['function'],offer['authority']):
        return end('NOT_COMPOSABLE')
    if not (offer['effective']<=cutoff<offer['expires'] and offer['received']<=cutoff):
        return end('OUT_OF_WINDOW')
    if any(absent(policy.get(k)) for k in ('receiver','capability','basis','valid_until','lineage')):
        return end('REVIEW_PENDING')
    if policy['lineage']!=offer['lineage'] or cutoff>=policy['valid_until']:return end('REVIEW_PENDING')
    if offer['unknown_qualifiers'] or offer['determination']!='established':
        return end('UNRESOLVED')
    if sender not in ('A','B') or policy.get('role') not in ('A','B'):return end('UNRESOLVED')
    return result|{'receiver_role':policy['role'],'receiver_basis':policy['basis'],
                   'receiver':policy['receiver'],'status':'QUALIFIED'}

def compose(question,scope,cutoff,required,offers,mappings):
    """Bounded Boolean example. A relation name alone is not a receiving policy."""
    if not question or not scope or not required:raise ValueError('missing receiving position')
    matched=defaultdict(list);limits=[];roots=set();reviews=[]
    for x in offers:
        key=x.get('predicate')
        lookup=(x.get('producer'),key)
        policy=mappings.get(lookup) if isinstance(mappings,dict) else None
        check=receive(x,question,scope,cutoff,policy)
        if key and key not in required:check=check|{'status':'NOT_COMPOSABLE','receiver_role':'UNKNOWN'}
        if check['status']=='QUALIFIED' and type(x.get('value')) is not bool:
            check=check|{'status':'UNRESOLVED','receiver_role':'UNKNOWN'}
        reviews.append(check)
        if check['status']!='QUALIFIED':
            limits.append(check['status']);continue
        roots.add(x['lineage'])
        matched[key].append(x)
    missing=sorted(set(required)-matched.keys())
    conflicts=[k for k,v in matched.items() if len({x['value'] for x in v})>1]
    if conflicts:state='INCOMPATIBLE'
    elif not matched and 'UNKNOWN' in limits:state='UNKNOWN'
    elif not matched and 'REVIEW_PENDING' in limits:state='REVIEW_PENDING'
    elif not matched and 'NOT_COMPOSABLE' in limits:state='NOT_COMPOSABLE'
    elif missing or limits:state='INSUFFICIENT'
    else:state='COVERED'
    return dict(question=question,scope=scope,cutoff=cutoff,source_positions=offers,
        status=state,missing=missing,limits=limits,conflicts=conflicts,roots=sorted(roots),
        receiver_reviews=reviews,coverage=sorted(matched),negative=sorted(k for k,v in matched.items() if any(x['value'] is False for x in v)),self_limit='Sólo las fuentes y correspondencias declaradas. Dependencias indirectas sin comprobar.',
        grants_authority=False)


# Cartography extension: original walk/receive/compose remain unchanged.
def cartographic_discover(position, edges, observations, items, seeds=(), **limits):
    from cartography import discover
    return discover(position, edges, observations, items, seeds, **limits)


def cartographic_inspect(position, edge_id, direction, prefix, records, **context):
    from cartography import inspect_occurrences
    return inspect_occurrences(position, edge_id, direction, prefix, records, **context)


def cartographic_contract():
    from cartography import contract
    return contract()


def cartographic_review_affected(records, items):
    from cartography import review_affected
    return review_affected(records, items)
