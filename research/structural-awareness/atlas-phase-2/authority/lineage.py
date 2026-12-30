"""Public documentary links, distinct from conceptual and navigation edges."""
def history(cards,refs):
    links=[
      ('Q13','R13','shared_mapping','UC6 · dos vistas incorporadas al mapeo. Crédito compartido con Oleksii.'),
      ('Q26','MAT','external_attribution','Atomic Check-to-Act · mención nominal de Iván Abril Palma en un README externo.'),
      ('Q62','R62','discussion','Nelson amplía el ejemplo de respuesta tardía.'),
      ('R62','A62','proposed_annex','D2 · el anexo propuesto recoge el intercambio.'),
      ('DT159','U72','related_discussion','Carmen Vargas Carrera · WG0-087, versión 0.2. El depósito y el hilo UC72 mantienen identidades distintas.'),
      ('U72','R72','coordination_accepted','Alexandre Leforestier acepta coordinar próximos pasos.')]
    roles=dict(Q13='contribution',Q26='contribution',Q62='contribution',R13='mapping_response',R62='response',
        MAT='external_credit',A62='proposal',DT159='submitted',U72='coordination_offer',R72='coordination_response',
        UC20='discussion',UC21='test_proposal')
    return dict(items={k:dict(title=refs[k][0],locator=refs[k][1],scope=refs[k][2],status=status,
        mentions=[i for i,c in cards.items() if k in c['sources']]) for k,status in roles.items()},
        links=[dict(source=a,target=b,relation=r,scope=v) for a,b,r,v in links],
        institutional_adoption_inferred=False)
