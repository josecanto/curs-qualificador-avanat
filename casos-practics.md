# Casos pràctics · Sessió 2, Bloc D · Versió CEEDCV

**Cinc escenaris del CEEDCV** · anàlisi longitudinal · decisions pedagògiques · fórmules aplicades

| Cas | Ensenyament | Tema |
|---|---|---|
| 1 | FP · AFI · Gestió de la documentació jurídica i empresarial | Millora real o esforç concentrat al final |
| 2 | Batxillerat · Informàtica I | Alumne constant que no progressa |
| 3 | ESPA · Àmbit cientificotecnològic, mòdul IV | El grup millora per la raó equivocada |
| 4 | ESPA · Àmbit cientificotecnològic, mòdul IV | Una competència que cada tutor avalua diferent |
| 5 | FP · AFI · Gestió de la documentació jurídica i empresarial | El qualificador i la docent no coincideixen |

> **Metodologia per a la persona formadora (6–8 min per cas):**
> 1. Mostra les dades.
> 2. 90 segons de xat: «Quina és la vostra lectura inicial?».
> 3. Presenta els dos nivells d'anàlisi (superficial → pedagògica).
> 4. Mostra la fórmula i llig-la en veu alta.
> 5. Llança la pregunta de debat (30 s més de xat).
> 6. Passa al cas següent.
>
> **Si vas just de temps:** casos 1, 3 i 5.

Les fórmules estan en sintaxi d'Aules i s'han comprovat amb el motor de Moodle (`eines/prova-formules/formules-ceedcv.json`). Els pesos dels RA i de les CE són exemples didàctics.

---

## Cas 1 · Millora real o esforç concentrat al final? (AFI)

**Context.** La Laia cursa el CFGS d'Administració i Finances a distància i treballa a temps complet. Lliura de manera irregular, però les notes del mòdul de *Gestió de la documentació jurídica i empresarial* mostren una tendència aparentment positiva.

| RA · evidència | S3 | S6 | S9 | S12 (final) | Càlcul actual |
|---|---|---|---|---|---|
| RA4 · Contracte de compravenda | 4 | — | 6 | 8 | Evolutiu: la final |
| RA2 · Recerca de normativa al BOE i al DOGV | 5 | 6 | — | 7 | Mitjana |
| RA1 · Qüestionari sobre administracions públiques | 6 | 5 | 4 | 5 | Mitjana |
| RA5 · Instància i recurs administratiu | — | 4 | — | 6 | Evolutiu: l'última |
| RA3 · Estatuts i acta de constitució | 3 | 4 | 5 | 6 | Evolutiu: l'última |

**Nivell 1 · Lectura superficial.** Amb els pesos d'exemple (RA1 15 %, RA2 15 %, RA3 25 %, RA4 25 %, RA5 20 %) la nota és ≈ 6,4 i tots els RA arriben a 5. Aprova. El RA4 passa de 4 a 8.

**Nivell 2 · Lectura pedagògica.**
- **Esforç concentrat en RA4.** De S9 a S12 puja 2 punts en una sola tasca; de S3 a S9 havia pujat 2 punts en sis setmanes. Sap que la tasca final compta més? Ha usat models ja emplenats?
- **RA1 en descens:** 6 → 5 → 4 i rebot a 5. Dedica el temps a les tasques que «compten» i descuida la part més teòrica.
- **No-lliuraments selectius:** RA2 de S9 i RA5 de S3 i S9 buides.

> 🔍 **Pregunta clau:** el 8 del contracte final és fruit de l'aprenentatge del mòdul o d'un esforç concentrat al final? I el nostre disseny ho incentiva?

**Alternativa — 70 % evidència final + 30 % procés en RA4**
```
=if([[RA4_FINAL]]>0;[[RA4_FINAL]]*0,7+average([[RA4_T1]];[[RA4_T2]])*0,3;average([[RA4_T1]];[[RA4_T2]]))
```
Amb 4, 6 i 8 → 8 × 0,7 + 5 × 0,3 = **7,1**.

💬 **Debat:** és més just el 70/30 que el 100 % evolutiu? Per a una alumna adulta que treballa, quin model té més sentit?

📌 *Respostes habituals: «el 70/30 premia el procés, però qui treballa no pot ser constant»; «en FP, el que importa és si al final sap emplenar el contracte». Useu-ho per a remarcar que el model depén del context i ha d'estar a la programació.*

---

## Cas 2 · La paradoxa de l'alumne constant (Informàtica I)

**Context.** En Marc cursa 1r de Batxillerat a distància. Lliura totes les pràctiques d'*Informàtica I* a temps i participa en els treballs en grup. Les notes quasi no canvien. Aprova, però el docent té la sensació que hauria pogut arribar molt més lluny.

| CE | S2 | S4 | S6 | S8 | S10 | S12 | Lliurat |
|---|---|---|---|---|---|---|---|
| CE1 · Sistemes informàtics (muntatge i configuració) | — | — | 6 | — | — | 7 | 40 % |
| CE2 · Continguts digitals i treball col·laboratiu | 8 | 8 | 8 | 8 | 8 | 8 | 100 % |
| CE3 · Programació | 6 | 7 | 6 | 7 | 6 | 6 | 100 % |
| CE4 · Ciutadania digital | 7 | 6 | 7 | 6 | 7 | 6 | 100 % |

**Nivell 1.** Nota ≈ 6,9. Alumne constant i sense incidències.

**Nivell 2.**
- **Oscil·lació perfecta** entre 6 i 7 en CE3 i CE4: les pràctiques no discriminen prou als extrems.
- **CE1 subrepresentada** (40 %): les pràctiques de muntatge i configuració demanen maquinari a casa; potser les evita.
- **CE2 alta i programació estable:** treu sempre un 8 en els treballs col·laboratius (criteri 2.2), però la programació no avança.
- **Cap variació des de la primera setmana:** les pràctiques no li suposen un repte.

| Hipòtesi A · disseny | Hipòtesi B · motivació |
|---|---|
| Les pràctiques no discriminen prou nivells | Sap el mínim per a traure un 6–7 |
| No hi ha reptes de programació de dificultat alta | Evita la dificultat per no baixar notes |
| **Intervenció:** pràctiques amb ampliacions opcionals | **Intervenció:** parlar dels seus objectius |

**Ítem de progrés en CE3**
```
=if(and([[CE3_P1]]>0;[[CE3_PFINAL]]>0);round([[CE3_PFINAL]]-[[CE3_P1]];1);0)
```
En Marc: de 6 a 6, progrés 0. Versió normalitzada, que no perjudica qui ja partia d'alt:
```
=if(and([[CE3_P1]]>0;[[CE3_PFINAL]]>0);round(([[CE3_PFINAL]]-[[CE3_P1]])/(10-[[CE3_P1]])*10;1);0)
```
De 3 a 7 → 5,7. De 7 a 8 → 3,3.

💬 **Debat:** com interpretaríeu un 0 al camp «Progrés»? Problema de disseny o d'actitud?

📌 *Si el grup tendeix a culpar l'alumne, redirigiu: «Les pràctiques tenen prou recorregut cap a la dificultat alta?»*

---

## Cas 3 · El grup que millora per la raó equivocada (ESPA IV)

**Context.** Un grup de vint persones adultes del mòdul IV de l'àmbit cientificotecnològic. Al llarg del quadrimestre han fet tres informes d'experiment (CE2). La docent els avalua amb una rúbrica de quatre criteris i, perquè cada criteri arribe al qualificador, els quatre com a resultats (o com a ítems manuals): la rúbrica sola dona una única nota.

| Criteri | T1 | T2 | T3 | Tendència |
|---|---|---|---|---|
| `CA3_4` · Síntesi en un informe o presentació | 4,2 | 5,8 | 7,1 | ↑ +2,9 |
| `CA2_2` · Formular hipòtesis i identificar variables | 5,1 | 5,3 | 5,4 | → +0,3 |
| `CA2_3` · Dissenyar l'experiment i analitzar les dades | 4,8 | 4,5 | 4,2 | ↓ −0,6 |
| `CA4_3` · Argumentar amb la terminologia adequada | 4,1 | 4,0 | 3,8 | ↓ −0,3 |
| **Mitjana dels quatre criteris** | 4,6 | 4,9 | 5,1 | ↑ +0,6 |

**Nivell 1.** La nota mitjana de l'informe millora i el grup arriba a l'aprovat.

**Nivell 2.**
- **Síntesi +2,9:** el grup ha après a presentar l'informe amb el format i les seccions que es demanen.
- **Hipòtesis +0,3:** quasi no millora.
- **Anàlisi de dades −0,6:** és el nucli del mètode científic (criteri 2.3) i empitjora.
- **Terminologia −0,3:** quan l'informe es complica, tornen a un llenguatge quotidià.

> 🔍 **Diagnosi:** el grup ha après a fer informes ben presentats, no a investigar millor. Sense els criteris desglossats, és invisible.

**Fórmula amb pesos diferenciats** (es prioritzen hipòtesis i anàlisi de dades)
```
=round([[CA2_2]]*0,3+[[CA2_3]]*0,35+[[CA3_4]]*0,15+[[CA4_3]]*0,2;1)
```

| Criteri | T3 | Pes | Contribució |
|---|---|---|---|
| `CA2_2` | 5,4 | 30 % | 1,62 |
| `CA2_3` | 4,2 | 35 % | 1,47 |
| `CA3_4` | 7,1 | 15 % | 1,07 |
| `CA4_3` | 3,8 | 20 % | 0,76 |
| **Nota de l'informe** | | | **4,9** (abans 5,1) |

💬 **Debat:** si l'alumnat sap que l'anàlisi de dades pesa més, canviarà d'estratègia? Seria bo que estudiara «per al qualificador»?

📌 *Si el qualificador reflecteix el que és important de la competència, estudiar per al qualificador és aprendre ciència. L'estem usant com a eina de regulació de l'aprenentatge.*

---

## Cas 4 · La competència que cada tutor avalua diferent (ESPA IV)

**Context.** Al CEEDCV, el mòdul IV de l'àmbit cientificotecnològic té quatre grups amb tutors diferents. La coordinació compara les mitjanes per CE al final del quadrimestre.

| CE | Grup A | Grup B | Grup C | Grup D | Mitjana | Desviació típica |
|---|---|---|---|---|---|---|
| CE1 · Resolució de problemes | 7,2 | 6,8 | 7,1 | 7,0 | 7,0 | 0,17 |
| CE2 · Mètode científic | 6,1 | 5,9 | 6,3 | 6,0 | 6,1 | 0,17 |
| CE5 · Solucions tecnològiques | 6,8 | 7,2 | 6,5 | 7,1 | 6,9 | 0,32 |
| CE8 · Raonament matemàtic | 6,3 | 6,1 | 6,4 | 6,2 | 6,3 | 0,13 |
| **CE7 · Sostenibilitat, salut i economia** | 5,8 | 4,1 | 7,2 | 3,9 | 5,3 | **1,55** |
| CE11 · Cos humà i hàbits saludables | 7,8 | 7,6 | 7,9 | 7,7 | 7,8 | 0,13 |

**Nivell 1.** La CE7 té la mitjana més baixa: és la més difícil.

**Nivell 2.** La clau és la **desviació típica**: 1,55 davant de 0,13–0,32. Una diferència de 3,3 punts entre grups del mateix mòdul no s'explica per l'alumnat:
- **Criteris aplicats de manera diferent:** la CE7 té cinc criteris molt amplis (medi ambient, salut, economia sostenible, participació).
- **Instrucció diferent:** cada tutor pot haver posat l'accent en una part.
- **Evidències diferents:** un grup avalua un projecte, un altre un qüestionari.

> 🔍 **Conclusió:** les notes de CE7 no són comparables fins que no hi haja un acord del departament sobre què, com i amb quines tasques s'avalua. El qualificador ha revelat un problema de coordinació.

**Ítem de control (ocult a l'alumnat)**: val 1 si la diferència entre grups supera 2 punts.
```
=if((max([[CE7_GA]];[[CE7_GB]];[[CE7_GC]];[[CE7_GD]])-min([[CE7_GA]];[[CE7_GB]];[[CE7_GC]];[[CE7_GD]]))>2;1;0)
```
Els parèntesis al voltant de la resta són imprescindibles.

💬 **Debat:** si férem ara un acord de departament sobre la CE7, quin seria el primer punt?

📌 *És territori professional delicat; si el xat calla, porteu-ho al disseny: «quina tasca comuna podríem usar en els quatre grups?»*

---

## Cas 5 · Quan el qualificador i la docent no coincideixen (AFI)

**Context.** La Joana és professora d'FP des de fa setze anys. Enguany ha muntat el qualificador del mòdul de *Gestió de la documentació jurídica i empresarial* per RA, amb la regla de la programació: **cada RA ha d'arribar a 5 per a aprovar el mòdul**.

| RA | Nota | Pes | Contribució |
|---|---|---|---|
| RA1 · Administracions públiques | 8,4 | 15 % | 1,26 |
| RA2 · Informació jurídica | 7,4 | 15 % | 1,11 |
| RA3 · Documents societaris | 7,0 | 25 % | 1,75 |
| RA4 · Contractació | 8,0 | 25 % | 2,00 |
| RA5 · Documentació per a organismes públics | **4,0** | 20 % | 0,80 |
| **Ponderada** | | | **6,92** |
| **Nota del mòdul** (RA5 < 5) | | | **4** |

Evolució de RA5 per criteris:

| Criteri | T1 | T2 | T3 |
|---|---|---|---|
| `RA5_D` · Emplenar impresos i models | 6 | 5 | 4 |
| `RA5_E` · Valorar els terminis | 5 | 5 | 4 |
| `RA5_G` · Signatura electrònica | 6 | 6 | 5 |

> 📊 **El que sap la Joana.** La Valentina ha tingut una situació familiar molt difícil al segon trimestre. Participa a les tutories col·lectives, fa bones preguntes i ajuda companyes al fòrum. El descens de RA5 coincideix amb les setmanes difícils.

> 💬 **Dilema central:** el qualificador aplica bé la regla. Pot —i ha de— la Joana aplicar un ajust professional al RA5?

| Opció | Acció | Avantatge | Risc |
|---|---|---|---|
| A | Aplicar la regla. Mòdul no superat | Coherència total | Una alumna mereixedora no supera el mòdul per circumstàncies externes |
| B | Ajust professional de +1 en RA5 (de 4 a 5) | El judici docent complementa el sistema | Cal documentar-ho molt bé |
| C | Canviar el mínim a 4 per a tothom | Equitatiu si hi ha més casos | Canvia les regles a final de curs |
| D | Proposar al departament una revisió per a casos excepcionals | Solució col·legiada | No resol el cas ara |

**Fórmula amb ajust limitat**: `RA5_AJUST` val normalment 0 i mai pot sumar més d'un punt.
```
=if([[RA5_NOTA]]>=4;[[RA5_NOTA]]+min([[RA5_AJUST]];1);[[RA5_NOTA]])
```
Amb l'ajust, RA5 = 5 i el mòdul passaria a una nota de 7,12.

💬 **Debat:** el qualificador hauria de permetre un marge de judici professional, o hauria de ser completament automàtic? I en FP, on cada RA és una capacitat professional, té sentit?

📌 *Sol ser el debat més ric. No tanqueu amb «la resposta correcta». Recordeu que les opcions s'han d'ajustar a la normativa d'avaluació de l'FP i a la programació del departament.*

> 💡 **Idea clau:** el qualificador no substitueix el judici docent: el fa explícit, el complementa i li dona suport.
