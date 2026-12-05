const fs = require('fs');
const path = require('path');
const sharp = require('sharp');
const out = __dirname;
const W = 1200;
const C = {ink:'#17324D',blue:'#286B9B',teal:'#007F83',green:'#23784B',amber:'#AE6815',red:'#A7443E',muted:'#5B6A79',line:'#CBD6DF',pale:'#EEF4F8',mint:'#E9F5F1',sand:'#FFF3DF',rose:'#FAECEA',white:'#FFFFFF'};
const esc = s => String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
let a=[];
function text(x,y,lines,size=28,color=C.ink,weight=400,anchor='start',leading=1.28){
  if(!Array.isArray(lines))lines=[lines];
  a.push(`<text x="${x}" y="${y}" fill="${color}" font-family="Arial, sans-serif" font-size="${size}" font-weight="${weight}" text-anchor="${anchor}">${lines.map((l,i)=>`<tspan x="${x}" dy="${i?size*leading:0}">${esc(l).replace(/Q([abc])/g,'Q<tspan baseline-shift="sub" font-size="75%">$1</tspan>')}</tspan>`).join('')}</text>`);
}
function box(x,y,w,h,fill=C.pale,stroke=C.line,r=10){a.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${stroke}" stroke-width="2"/>`);}
function line(x1,y1,x2,y2,color=C.line,width=3,dash=''){a.push(`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${color}" stroke-width="${width}" ${dash?`stroke-dasharray="${dash}"`:''}/>`);}
function arrow(x1,y1,x2,y2,color=C.muted){line(x1,y1,x2,y2,color,3); const ang=Math.atan2(y2-y1,x2-x1),l=13; const p1=[x2-l*Math.cos(ang-0.45),y2-l*Math.sin(ang-0.45)],p2=[x2-l*Math.cos(ang+0.45),y2-l*Math.sin(ang+0.45)];a.push(`<path d="M${p1} L${x2},${y2} L${p2}" fill="none" stroke="${color}" stroke-width="3"/>`);}
function circle(x,y,r,fill=C.white,stroke=C.line,width=3){a.push(`<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${width}"/>`);}
function label(x,y,w,h,title,body,fill=C.pale,color=C.ink){box(x,y,w,h,fill);text(x+22,y+40,title,29,color,700);if(body)text(x+22,y+82,body,26,C.ink);}
function title(t,sub){text(36,48,t,34,C.ink,700);if(sub)text(36,88,sub,25,C.muted);}
function note(y,t,color=C.teal){line(36,y-25,1164,y-25,C.line,2);text(36,y+10,t,27,color,600);}
const figs=[];
function fig(id,h,draw){a=[];a.push(`<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="${h}" viewBox="0 0 1200 ${h}"><rect width="1200" height="${h}" fill="white"/>`);draw();a.push('</svg>');const svg=a.join('');fs.writeFileSync(path.join(out,id+'.svg'),svg);figs.push({id,h,svg});}

fig('D3_01',500,()=>{
 title('El dato cambia; la autorización conserva su historia','Ejemplo de reparación diferida: la pregunta es si la base sigue siendo válida ahora.');
 const xs=[40,435,830]; const tt=['1. Se autoriza','2. Cambia el estado','3. Se va a ejecutar'];
 const bb=[['Estado de referencia v₀','Mandato y atestación válidos'],['Nuevo estado v₁','El cambio queda registrado'],['¿Sigue justificada','la misma reparación?']];
 xs.forEach((x,i)=>{label(x,140,330,170,tt[i],bb[i],i===2?C.sand:C.pale);if(i<2)arrow(x+340,220,x+382,220);});
 line(65,365,1130,365,C.line,4);[205,600,995].forEach((x,i)=>{circle(x,365,10,i===2?C.amber:C.blue,i===2?C.amber:C.blue);text(x,410,['Autorizar con v₀','Observar v₁','Recalificar el uso'][i],27,C.ink,600,'middle');});
});
fig('D3_02',530,()=>{
 title('Una interfaz basta cuando conserva las diferencias necesarias');
 text(70,126,'Estado admisible',27,C.muted,600);text(400,126,'Información entregada',27,C.muted,600);text(840,126,'Respuesta requerida',27,C.muted,600);
 label(55,165,240,100,'Mundo w',[''],C.pale);label(55,315,240,100,'Mundo w′',[''],C.pale);
 box(420,215,300,150,C.sand);text(570,270,['Mismo resumen','o(w) = o(w′)'],30,C.amber,700,'middle');
 arrow(305,215,405,260);arrow(305,365,405,315);
 label(855,165,290,100,'Respuesta r(w)',[''],C.mint);label(855,315,290,100,'Otra: r(w′)',[''],C.rose);
 arrow(735,260,840,215);arrow(735,315,840,365);
 note(485,'Si r(w) ≠ r(w′), ese resumen no permite responder exactamente.');
});
fig('D3_03',520,()=>{
 title('Conservar una distinción permite responder una pregunta posterior','SA-O2 y cambio de pregunta: valor positivo de la información preservada.');
 text(40,145,'REPRESENTACIÓN',25,C.muted,700);text(420,145,'PREGUNTA INICIAL',25,C.muted,700);text(825,145,'NUEVA PREGUNTA',25,C.muted,700);
 label(40,180,325,125,'Resumen reducido',['Descarta la traza'],C.pale);label(40,340,325,125,'Soporte conservado',['Retiene la distinción'],C.mint);
 box(455,190,255,100,C.pale);text(582,233,['Ambos pueden','responder r₀'],28,C.ink,600,'middle');
 box(455,350,255,100,C.pale);text(582,393,['Misma capacidad','para r₀'],28,C.ink,600,'middle');
 label(835,180,325,125,'No distingue',['Si perdió lo necesario'],C.sand);label(835,340,325,125,'Puede distinguir',['Si r₁ se lee del soporte'],C.mint);
 [242,402].forEach(y=>{arrow(375,y,440,y);arrow(725,y,820,y);});
});
fig('D3_04',500,()=>{
 title('Recalificar es separar los pares que la decisión necesita');
 label(40,120,320,130,'Antes de consultar',['Mismo resumen','Respuestas diferentes'],C.sand);
 label(440,120,320,130,'Consulta elegible Q',['Disponible y autorizada','Aporta la distinción'],C.pale);
 label(840,120,320,130,'Después de consultar',['Resumen enriquecido','Respuesta determinada'],C.mint);
 arrow(375,185,425,185);arrow(775,185,825,185);
 const pairs=[['w₁','w₁′'],['w₂','w₂′'],['w₃','w₃′']];pairs.forEach((p,i)=>{const x=190+i*400;circle(x-50,337,29,C.white,C.amber);circle(x+50,337,29,C.white,C.amber);text(x-50,346,p[0],26,C.ink,400,'middle');text(x+50,346,p[1],26,C.ink,400,'middle');line(x-15,337,x+15,337,C.amber,3,'7 5');text(x,403,['Q₁ separa este par','Q₁ o Q₂ lo separa','Q₂ separa este par'][i],27,C.teal,600,'middle');});
});
fig('D3_05',550,()=>{
 title('El empate en el caso conocido abre la prueba prospectiva','Se puntúan capacidad previa, adaptación y coste completo durante la trayectoria.');
 const x=[40,445,850];['R2: caso reparado','Fijar capacidades','R3: contexto nuevo'].forEach((s,i)=>label(x[i],125,310,100,s,null,i===2?C.sand:C.pale));arrow(365,175,430,175);arrow(770,175,835,175);
 line(600,230,600,495,C.muted,3,'8 6');
 text(40,285,'Antes del cambio',29,C.ink,700);text(660,285,'Durante la operación',29,C.ink,700);
 text(40,335,['Mecanismo general instalado','Fuentes, permisos y reglas fijados','Preparación incluida en el coste'],27);
 text(660,335,['Evidencia legítima disponible','Reconocimiento y revisión dirigida','Continuidad y coste observados'],27);
 note(500,'Preparar después de conocer R3 abre otra preparación y otro registro de costes.');
});

fig('A3_01',600,()=>{
 title('Tres consultas para separar tres pares conflictivos','Instancia matemática: seis estados (g,t); cada par comparte g y difiere en t.');
 const cols=[425,640,855];text(48,155,'PAR QUE DEBE SEPARARSE',25,C.muted,700);
 ['Qa','Qb','Qc'].forEach((s,i)=>text(cols[i],155,s,33,C.ink,700,'middle'));
 const rows=[['u₁ = {(1,0),(1,1)}',[1,0,1]],['u₂ = {(2,0),(2,1)}',[1,1,1]],['u₃ = {(3,0),(3,1)}',[0,1,1]]];
 rows.forEach(([lab,vals],i)=>{const y=205+i*74;line(40,y+35,1155,y+35,C.line,2);text(48,y+9,lab,28);vals.forEach((v,j)=>{if(v){circle(cols[j],y,19,C.teal,C.teal);text(cols[j],y+9,'✓',26,C.white,700,'middle');}else text(cols[j],y+9,'—',30,C.muted,400,'middle');});});
 text(48,454,'Coste completo',28,C.ink,600);[3,3,5].forEach((n,i)=>text(cols[i],454,String(n),31,i===2?C.teal:C.ink,700,'middle'));
 box(40,495,1115,70,C.mint);text(597,539,'Qc cubre los tres pares por 5; Qa + Qb los cubren por 6.',29,C.teal,700,'middle');
});
fig('A3_02',570,()=>{
 title('El mínimo exacto es cinco','Las cinco coberturas factibles de la instancia; costes estipulados, no tiempos medidos.');
 const data=[['Qc',5],['Qa + Qb',6],['Qa + Qc',8],['Qb + Qc',8],['Qa + Qb + Qc',11]];
 const x0=350,scale=60;
 data.forEach(([lab,val],i)=>{let y=140+i*71;text(310,y+29,lab,28,C.ink,600,'end');box(x0,y,val*scale,44,i?C.pale:C.mint,i?C.line:C.teal,3);text(x0+val*scale+18,y+31,String(val),29,i?C.ink:C.teal,700);});
 note(525,'128 asignaciones binarias enumeradas; una única asignación de energía mínima.');
});
fig('A3_03',560,()=>{
 title('La búsqueda cuántica propone; la verificación comprueba');
 label(40,125,325,150,'Problema cualificado',['Pares, fuentes y costes','Restricciones y versión'],C.pale);
 label(440,125,325,150,'Codificación QUBO',['Energía y penalizaciones','Hamiltoniano diagonal'],C.pale);
 label(840,125,320,150,'Circuito variacional',['Preparar y medir','Candidatos y energías'],C.pale);
 arrow(380,200,425,200);arrow(780,200,825,200);
 label(440,365,325,140,'Optimizador clásico',['Ajusta los parámetros','Repite la búsqueda'],C.pale);
 label(840,365,320,140,'Verificador clásico',['Cobertura, coste y perfil','Consulta aún elegible'],C.mint);
 arrow(1080,290,1080,350);arrow(825,430,780,430);
 line(600,350,600,315,C.muted,3);line(600,315,920,315,C.muted,3);arrow(920,315,920,290);
});
fig('A3_04',575,()=>{
 title('Tres familias: tres objetivos y tres certificados');
 const rows=[
 ['PC: buscar insuficiencia','Encontrar un par conflictivo',['Igual información entregada','Respuestas distintas']],
 ['Seleccionar consultas','Separar todos los pares',['Cobertura suficiente','Fuentes elegibles']],
 ['PR: reparar','Elegir intervenciones',['Acciones factibles y autorizadas','Nueva base verificada']]
 ];
 rows.forEach((r,i)=>{const y=120+i*140;box(40,y,1120,120,i===1?C.mint:C.pale);text(62,y+44,r[0],29,C.ink,700);text(62,y+87,r[1],26);line(515,y+18,515,y+102,C.line,2);text(550,y+43,r[2],28,i===1?C.teal:C.ink,500);});
});
fig('A3_05',580,()=>{
 title('Un cambio local de coeficiente puede cambiar ambos bits','Las cuatro asignaciones se evalúan exactamente; cada energía tiene un mínimo único.');
 const specs=[{x:45,title:'E₀ = −3x − 2y + 4xy',vals:[0,-2,-3,-1],min:2},{x:650,title:'E₁ = −x − 2y + 4xy',vals:[0,-2,-1,1],min:1}];
 specs.forEach(s=>{text(s.x+240,148,s.title,30,C.ink,700,'middle');text(s.x+220,197,'y = 0        y = 1',27,C.muted,500,'middle');['x = 0','x = 1'].forEach((t,i)=>text(s.x,270+i*110,t,26));s.vals.forEach((v,i)=>{const xx=s.x+100+(i%2)*170,yy=220+Math.floor(i/2)*110;box(xx,yy,160,100,i===s.min?C.mint:C.pale,i===s.min?C.teal:C.line,4);text(xx+80,yy+64,String(v),37,i===s.min?C.teal:C.ink,700,'middle');});});
 arrow(560,320,625,320,C.amber);text(600,482,'Sólo cambia −3x a −x',25,C.amber,700,'middle');
 note(525,'El óptimo cambia de (1,0) a (0,1): conservar términos no garantiza búsqueda local.');
});

fig('D4_01',530,()=>{
 title('La responsabilidad propia: cualificar el uso conjunto');
 label(40,125,300,110,'Fuentes de origen',['Resultados válidos'],C.pale);
 label(40,285,300,110,'Contexto de operación',['Pregunta y dependencias'],C.pale);
 label(440,180,345,170,'Receptor EA',['¿Qué justifica el conjunto','para esta operación?','¿Qué cambia su validez?'],C.mint);
 label(885,180,275,170,'Decisor',['Política y autoridad','Decisión sobre acción'],C.pale);
 arrow(355,180,425,230);arrow(355,340,425,290);arrow(800,265,870,265);
 note(475,'La fuente acredita su resultado; el receptor su composición; el decisor autoriza.');
});
fig('D4_02',580,()=>{
 title('Ocho diferenciales que se refuerzan entre sí');
 const items=[['D1','Composición','Relaciones entre resultados'],['D2','Pregunta vigente','Base válida para ese uso'],['D3','Plasticidad','Adaptación del contexto'],['D4','Distinción preservada','Información para revisar'],['D5','Continuidad','Conservar lo justificado'],['D6','Suficiencia operativa','Capacidad dentro del plazo'],['D7','Ventaja prospectiva','Preparación y coste total'],['D8','Cuántica situada','Problema y cálculo vigentes']];
 items.forEach((it,i)=>{let x=35+(i%2)*585,y=120+Math.floor(i/2)*108;box(x,y,560,94,i>=4?C.mint:C.pale);text(x+16,y+38,it[0],29,C.teal,700);text(x+82,y+36,it[1],28,C.ink,700);text(x+82,y+73,it[2],25,C.ink);});
});
fig('D4_03',600,()=>{
 title('Interoperar con garantías existentes; explicitar el contrato receptor','Los grupos conservan sus objetos y propietarios. El mapa representa interfaces propuestas.');
 const inputs=[['Identidad y evidencia','IETF RATS / EAT / WIMSE'],['Procedencia y eventos','W3C PROV / VC; OpenID'],['Gestión y evaluación','NIST AI RMF; ISO/IEC SC42'],['Cuántica y transición','JSC3A; ITU; ETSI; NIST']];
 inputs.forEach((v,i)=>label(35,120+i*105,440,92,v[0],[v[1]],C.pale));
 box(590,210,560,225,C.mint);text(870,258,'Contrato receptor EA',34,C.teal,700,'middle');text(620,310,['Conclusión y base identificadas','Relaciones materiales y límites','Revisión, continuidad y coste'],29,C.ink,500);
 [166,271,376,481].forEach(y=>{line(490,y,540,y,C.line,3);line(540,y,540,323,C.line,3);});arrow(540,323,575,323,C.teal);
 text(605,500,['Producto: requisitos, perfiles y pruebas','reutilizables entre implementaciones.'],28,C.ink,600);
});
fig('D4_04',550,()=>{
 title('Tres líneas cuánticas con garantías distintas');
 const items=[['Fundamento formal',['Composición y preguntas','Herramientas quantum-like'],'D3'],['Cálculo cuántico',['Estimación y optimización','Modelo y acceso definidos'],'QAE / QAOA'],['Garantías quantum-safe',['Criptografía y claves','Migración y agilidad'],'PQC / QKD']];
 items.forEach((v,i)=>{let x=35+i*390;box(x,130,365,235,C.pale);text(x+20,177,v[0],28,C.ink,700);text(x+20,235,v[1],27);text(x+20,330,v[2],27,C.blue,700);arrow(x+180,380,x+180,415,C.teal);});
 box(35,430,1145,80,C.mint);text(607,480,'Pregunta común: ¿qué garantía sostiene ahora esta decisión?',30,C.teal,700,'middle');
});
fig('D4_05',550,()=>{
 title('Separar el aporte arquitectónico del recurso de cálculo');
 text(315,128,'Cálculo clásico',30,C.ink,700,'middle');text(840,128,'Cálculo cuántico',30,C.ink,700,'middle');
 const cells=[{x:180,y:170,c:C.pale,t:['Convencional competente','+ solución clásica']},{x:705,y:170,c:C.pale,t:['Convencional competente','+ solución cuántica']},{x:180,y:335,c:C.mint,t:['Adaptación EA','+ solución clásica']},{x:705,y:335,c:C.mint,t:['Adaptación EA','+ solución cuántica']}];
 cells.forEach(v=>{box(v.x,v.y,445,130,v.c);text(v.x+222,v.y+53,v.t,29,C.ink,600,'middle');});
 text(40,238,['Base','convencional'],26,C.muted,700);text(40,390,['Capacidad','EA'],26,C.teal,700);
 note(500,'Misma pregunta y condiciones de decisión; preparación y adaptación contabilizadas.');
});
fig('D4_06',530,()=>{
 title('Diez requisitos unidos por una responsabilidad verificable');
 const rows=[['Definir la base','RQ1–RQ3',['Pregunta, relaciones materiales,','límites e información pendiente']],['Mantener la validez','RQ4–RQ8',['Revisión, continuidad, capacidad,','problema cuántico y conservación']],['Interoperar y demostrar','RQ9–RQ10',['Propietarios y semántica soportada;','prueba prospectiva y coste completo']]];
 rows.forEach((v,i)=>{const y=120+i*130;box(35,y,1130,112,i===1?C.mint:C.pale);text(57,y+41,v[0],30,C.ink,700);text(57,y+83,v[1],28,C.teal,700);text(575,y+43,v[2],28,C.ink);});
});

fig('A4_01',580,()=>{
 title('La precisión del cálculo no sustituye la validez de su modelo','Dos marginales de fallo 0,1 y 0,1; umbral de política τ = 0,05.');
 const x0=355,x1=1125,sc=(x1-x0)/0.1;
 [0,.01,.03,.05,.1].forEach(v=>{const x=x0+v*sc;line(x,155,x,440,v===.05?C.amber:C.line,v===.05?3:2,v===.05?'8 6':'');text(x,488,v.toFixed(2).replace('.',','),27,v===.05?C.amber:C.muted,500,'middle');});
 text(45,212,['Sólo marginales','Rango conjunto admisible'],26,C.ink,600);line(x0,205,x1,205,C.amber,14);circle(x0+.01*sc,205,13,C.blue,C.white,3);text(x0+.01*sc,150,'0,01 con independencia',27,C.blue,600);
 text(45,340,['Evidencia cualificada','Cota conjunta ≤ 0,03'],26,C.ink,600);line(x0,332,x0+.03*sc,332,C.teal,14);circle(x0+.03*sc,332,12,C.teal,C.white,3);
 note(535,'La garantía robusta depende del conjunto admitido, no sólo de una estimación puntual.');
});
fig('A4_02',540,()=>{
 title('Cuatro objetos que deben seguir correspondiéndose');
 const entries=[{x:35,y:125,t:'Contrato receptor K',b:['Operación, pregunta y autoridad','Precisión, tolerancia y plazo'],c:C.mint},{x:650,y:125,t:'Modelo M',b:['Dependencias, estados y evolución','Fallo F y horizonte T'],c:C.pale},{x:35,y:345,t:'Certificado W',b:['Garantía y condiciones de validez','Versión del problema cubierta'],c:C.pale},{x:650,y:345,t:'Artefacto de cálculo A',b:['Preparación, oráculo o Hamiltoniano','Acceso, circuito y parámetros'],c:C.pale}];
 entries.forEach(v=>label(v.x,v.y,515,155,v.t,v.b,v.c));arrow(565,200,635,200);arrow(905,295,905,330);arrow(635,420,565,420);arrow(290,330,290,295);
});
fig('A4_03',580,()=>{
 title('Dos vías positivas para conservar un certificado');
 text(300,130,'Restricción del problema',30,C.ink,700,'middle');text(890,130,'Reexpresión unitaria fiel',30,C.ink,700,'middle');
 a.push(`<ellipse cx="300" cy="285" rx="215" ry="125" fill="${C.pale}" stroke="${C.blue}" stroke-width="3"/>`);a.push(`<ellipse cx="320" cy="305" rx="125" ry="70" fill="${C.mint}" stroke="${C.teal}" stroke-width="3"/>`);text(300,215,'C anterior',28,C.blue,600,'middle');text(320,313,'C nuevo',28,C.teal,700,'middle');
 box(680,185,190,180,C.pale);box(955,185,190,180,C.mint);text(775,251,['ρ, F, W','y canales Φ'],29,C.ink,600,'middle');text(1050,251,['VρV†, VFV†','VWV†'],29,C.teal,600,'middle');arrow(885,270,940,270,C.teal);text(910,210,'V',30,C.teal,700,'middle');
 text(300,450,['Mismos F y T; evoluciones cubiertas','La cota no aumenta'],28,C.ink,500,'middle');text(910,450,['Mismo problema y horizonte','La cota se conserva'],28,C.ink,500,'middle');
});
fig('A4_04',570,()=>{
 title('Revisar lo afectado y conservar las otras ramas','Esquema de continuidad selectiva: la correspondencia se verifica en cada ruta.');
 const xs=[210,600,990];['Evidencia','Modelo / certificado','Uso receptor'].forEach((v,i)=>text(xs[i],145,v,28,C.muted,700,'middle'));
 [245,420].forEach((y,i)=>{const color=i?C.teal:C.amber,fill=i?C.mint:C.sand;box(50,y-55,320,110,fill);text(210,y-8,i?['Base conservada','Sin cambio material']:['Dependencia nueva','Relación afectada'],27,color,600,'middle');box(440,y-55,320,110,fill);text(600,y-8,i?['Garantía aplicable','Reuso comprobado']:['Revisar obligaciones','Revalidar o rehacer'],27,color,600,'middle');box(830,y-55,320,110,fill);text(990,y-8,i?['Continuidad','respaldada']:['Nueva conclusión','para esta rama'],27,color,600,'middle');arrow(385,y,425,y,color);arrow(775,y,815,y,color);});
});
fig('A4_05',610,()=>{
 title('Un protocolo prospectivo con cambios y controles positivos');
 ['R2: empate documentado','Congelar reglas y recursos','R3: cambio no preparado'].forEach((v,i)=>{box(35+i*390,125,365,90,i===2?C.sand:C.pale);text(217+i*390,180,v,27,C.ink,700,'middle');if(i<2)arrow(410+i*390,170,415+i*390,170);});
 text(35,275,'CAMBIOS QUE EXIGEN REVISIÓN',27,C.muted,700);
 const test=[['T1','Dependencia entre fuentes'],['T2','Actualización selectiva'],['T3','Nueva pregunta receptora']];test.forEach((v,i)=>{box(35+i*390,300,365,100,C.sand);text(55+i*390,339,v[0],29,C.amber,700);text(55+i*390,378,v[1],25,C.ink);});
 text(35,450,'CONTROLES QUE DEBEN CONSERVAR VALOR',27,C.muted,700);
 label(35,475,555,105,'CP1: garantía conservable',['Restricción o transporte demostrado'],C.mint);label(615,475,555,105,'CP2: mismo cálculo',['Precisión y cobertura estadísticas'],C.mint);
});

async function main(){
 const metrics=[];
 for(const f of figs){
   const tm=f.svg.match(/<text x="36" y="48"[^>]*font-size="(\d+)"[^>]*>(.*?)<\/text>/);
   if(tm){const str=tm[2].replace(/<[^>]+>/g,'').replaceAll('&amp;','&');const mm=await sharp({text:{text:esc(str),font:'Arial Bold '+tm[1],dpi:72}}).metadata();if(mm.width>1128){const sz=Math.max(26,Math.floor(Number(tm[1])*1128/mm.width*.98));f.svg=f.svg.replace(tm[0],tm[0].replace('font-size="'+tm[1]+'"','font-size="'+sz+'"'));metrics.push({figure:f.id,titleWidth:mm.width,old:Number(tm[1]),size:sz});}}
   fs.writeFileSync(path.join(out,f.id+'.svg'),f.svg);
   await sharp(Buffer.from(f.svg)).resize(2400,f.h*2).png().toFile(path.join(out,f.id+'.png'));
 }
 fs.writeFileSync(path.join(out,'type_metrics.json'),JSON.stringify(metrics,null,2));
 const thumbW=600,cellH=350,cols=3,rows=Math.ceil(figs.length/cols);const composites=[];
 for(let i=0;i<figs.length;i++){const f=figs[i];const buf=await sharp(path.join(out,f.id+'.png')).resize({width:thumbW,height:cellH-32,fit:'inside'}).png().toBuffer();const meta=await sharp(buf).metadata();const label=`<svg width="600" height="32"><rect width="600" height="32" fill="white"/><text x="12" y="24" font-family="Arial" font-size="21" fill="#17324d">${f.id}</text></svg>`;composites.push({input:Buffer.from(label),left:(i%cols)*thumbW,top:Math.floor(i/cols)*cellH});composites.push({input:buf,left:(i%cols)*thumbW,top:Math.floor(i/cols)*cellH+32});}
 await sharp({create:{width:thumbW*cols,height:cellH*rows,channels:3,background:'white'}}).composite(composites).png().toFile(path.join(out,'contact_sheet.png'));
 fs.writeFileSync(path.join(out,'figure_manifest.json'),JSON.stringify(figs.map(({id,h})=>({id,width:1200,height:h,png:id+'.png',svg:id+'.svg',kind:'author-drawn exact technical illustration'})),null,2));
 console.log(JSON.stringify({figures:figs.length,ids:figs.map(f=>f.id),output:out}));
}
main().catch(e=>{console.error(e);process.exit(1)});
