# Casos pràctics · Sessió 2, Bloc D

**Cinc escenaris reals** · anàlisi longitudinal · decisions pedagògiques · fórmules aplicades

Cada cas inclou: taula de dades · dos nivells d'anàlisi · fórmula recomanada · dilema pedagògic · pregunta de debat.

> **Metodologia per a la persona formadora (6–8 min per cas):**
> 1. Mostra les dades.
> 2. 90 segons de xat: «Quina és la vostra lectura inicial?».
> 3. Presenta els dos nivells d'anàlisi (superficial → pedagògica).
> 4. Mostra la fórmula recomanada i llig-la en veu alta.
> 5. Llança la pregunta de debat (30 s més de xat).
> 6. Passa al cas següent.
>
> **Si vas just de temps:** els casos 1, 3 i 5 són els més representatius; el 2 i el 4 poden quedar com a treball autònom.

Les fórmules estan escrites amb la sintaxi del guió. Per a Aules, vegeu l'Annex A de `guio-formador.md` ⚠.

---

## Cas 1 · Millora real o efecte esprint?

**Context.** L'Aigerim és una alumna adulta d'anglés B2 que treballa a temps complet. Ha lliurat amb irregularitat, però les notes mostren una tendència aparentment positiva. A final de curs, el docent es pregunta si la nota de la darrera tasca reflecteix el seu nivell real.

| Competència / tasca | S3 | S6 | S9 | S12 (final) | Fórmula actual |
|---|---|---|---|---|---|
| PCTE — Carta formal | 4 | — | 6 | 8 | evolutiu: usa `[[PCTE_FINAL]]` |
| CTO — Podcast | 5 | 6 | — | 7 | acumulatiu: `AVERAGE(T1,T2,T3)` |
| CTE — Informe | 6 | 5 | 4 | 5 | acumulatiu: `AVERAGE` |
| Mediació | — | 4 | — | 6 | evolutiu: usa l'última |
| EC — Participació al fòrum | 3 | 4 | 5 | 6 | manual |

**Nivell 1 · Lectura superficial.** Nota global (model mixt) ≈ 6,4. Aprova. La PCTE passa de 4 a 8: progressió clara.

**Nivell 2 · Lectura pedagògica.**
- **Efecte esprint en PCTE:** de S9 a S12 puja 2 punts en una sola tasca; de S3 a S9 havia pujat 2 punts en sis setmanes. Possibles causes: sap que la tasca final compta més, més temps lliure al desembre, recursos externs (plantilles, correctors automàtics).
- **CTE en descens:** 6 → 5 → 4 i rebot a 5. Patró típic de qui dedica el temps a la tasca que «compta» i descuida les receptives.
- **No-lliuraments selectius:** CTO S9, Mediació S3 i S9 buides, EC S3 molt baixa. No lliura quan la nota no compta «directament». El qualificador no ho detecta.

> 🔍 **Pregunta clau:** la nota final de PCTE és fruit de l'aprenentatge del curs o de concentrar l'esforç en l'última setmana? I, si és el segon, el nostre disseny ho permet o ho incentiva sense voler?

**Fórmula actual — 100 % evolutiva, incentiva l'esprint**
```
=IF([[PCTE_FINAL]]<>"", [[PCTE_FINAL]], AVERAGE([[PCTE_T1]],[[PCTE_T2]]))
```

**Alternativa — 70 % nivell final + 30 % consistència del procés**
```
=IF([[PCTE_FINAL]]<>"", [[PCTE_FINAL]]*0.7 + AVERAGE([[PCTE_T1]],[[PCTE_T2]])*0.3, AVERAGE([[PCTE_T1]],[[PCTE_T2]]))
```
Amb T1 = 4, T2 = 6, FINAL = 8 → 8 × 0,7 + 5 × 0,3 = 5,6 + 1,5 = **7,1**. Numèricament canvia poc, però el sistema ja no incentiva l'esprint: el procés compta un 30 %.

💬 **Debat:** el model 70/30 és més just que el 100 % evolutiu? Quin missatge dona cada model a l'alumnat?

📌 *Respostes habituals:* «el 70/30 premia el procés, però l'alumna adulta que treballa no pot mantindre la constància»; «l'important és si al final sap fer-ho». Useu-ho per a remarcar que el model no és universal: depén del context (alumnat adult, modalitat, nivell).

> ⚠ El document original parla en un punt del «7 de la PCTE final», però la taula diu 8. S'ha mantingut el 8 de la taula; reviseu quina és la dada correcta.

---

## Cas 2 · La paradoxa de l'alumne constant

**Context.** En Marc, francés C1, lliura totes les tasques a temps, no falta mai i participa als fòrums. Les notes quasi no canvien en tot el curs. Rep un apte, però el docent té la sensació que hauria pogut arribar molt més lluny.

| Competència | S2 | S4 | S6 | S8 | S10 | S12 | Lliurat |
|---|---|---|---|---|---|---|---|
| CTO | 6 | 7 | 6 | 7 | 6 | 7 | 100 % |
| CTE | 7 | 6 | 7 | 6 | 7 | 6 | 100 % |
| PCTO | — | — | 6 | — | — | 7 | 40 % |
| PCTE | 6 | 6 | 7 | 6 | 6 | 6 | 100 % |
| Mediació | — | 6 | — | 6 | — | 6 | 50 % |
| EC | 8 | 8 | 8 | 8 | 8 | 8 | 100 % |

**Nivell 1.** Nota global ≈ 6,7. Aprova amb comoditat. Alumne constant, sense incidències.

**Nivell 2.**
- **Oscil·lació perfecta** en CTO i CTE (6, 7, 6, 7…), mai 5 ni 8: les tasques no discriminen prou als extrems.
- **PCTO subrepresentada** (40 %), però quan la fa trau 6–7: possiblement evita l'oral per inseguretat i limita el seu propi progrés.
- **EC alta però competències estables:** sap maximitzar la participació; per què no avancen les competències lingüístiques?
- **Absència de variància inicial:** de la primera setmana ja oscil·la entre 6 i 7. Les tasques no són un repte real.

| Hipòtesi A · problema de disseny | Hipòtesi B · problema de motivació |
|---|---|
| Les tasques no discriminen prou nivells | «Juga a guanyar» sense aprendre de veritat |
| No hi ha tasques de dificultat alta | Sap el mínim per a traure un 6–7 |
| Fa el mínim perquè no rep cap estímul | Evita la dificultat per no baixar notes |
| **Intervenció:** redissenyar tasques de nivell alt | **Intervenció:** conversa sobre els seus objectius |

**Ítem manual `PCTE_PROGRES` — diferència entre inici i final**
```
=IF(AND([[PCTE_T1]]>0, [[PCTE_FINAL]]>0), ROUND([[PCTE_FINAL]]-[[PCTE_T1]], 1), 0)
```
En Marc: 6 → 6, progrés = 0. Un 0 visible és una informació concreta per a iniciar una conversa; no és punitiu.

**Ítem `PCTE_PROGRES_NORM` — progrés sobre el recorregut possible**
```
=IF(AND([[PCTE_T1]]>0, [[PCTE_FINAL]]>0), ROUND(([[PCTE_FINAL]]-[[PCTE_T1]])/(10-[[PCTE_T1]])*10, 1), 0)
```
De 3 a 7 → 4/7 × 10 = 5,7. De 7 a 8 → 1/3 × 10 = 3,3. El primer ha avançat proporcionalment molt més.

💬 **Debat:** com interpretaríeu un 0 al camp «Progrés» a final de curs? Problema del disseny o de l'actitud?

📌 *No té resposta única. El qualificador no jutja: obri preguntes. Si el grup tendeix a culpar l'alumnat, redirigiu: «Pot ser que les tasques no tinguen prou recorregut cap a la dificultat alta?»*

---

## Cas 3 · El grup que fa bé la tasca per la raó equivocada

**Context.** Vint alumnes d'alemany B1 a distància. La PCTE ha millorat notablement entre la primera i la darrera tasca. Però el desglossament per criteris de rúbrica (ítems manuals) mostra un patró inesperat.

| Criteri de rúbrica | T1 (inici) | T2 (mig) | T3 (final) | Tendència |
|---|---|---|---|---|
| `PCTE_ADEQUACIO` — Adequació al context | 4,2 | 5,8 | 7,1 | ↑ +2,9 |
| `PCTE_COHERENCIA` — Coherència i cohesió | 5,1 | 5,3 | 5,4 | → +0,3 |
| `PCTE_CORRECCIO` — Correcció lingüística | 4,8 | 4,5 | 4,2 | ↓ −0,6 |
| `PCTE_RIQU` — Riquesa lèxica i estilística | 4,1 | 4,0 | 3,8 | ↓ −0,3 |
| **Nota global PCTE** | 4,6 | 5,0 | 5,7 | ↑ +1,1 |

**Nivell 1.** De 4,6 a 5,7: progrés de +1,1. El grup aprova i la tendència és positiva.

**Nivell 2.**
- **Adequació +2,9:** el grup ha après el que s'ha treballat explícitament i el que la rúbrica valora.
- **Coherència +0,3:** l'organització del discurs quasi no millora; és el que més costa treballar a distància.
- **Correcció −0,6:** efecte col·lateral; menys atenció als errors gramaticals.
- **Riquesa −0,3:** opten per vocabulari segur quan les tasques es compliquen (la «U» del progrés).

> 🔍 **Diagnosi:** el grup ha après a superar el sistema, no a escriure millor. Sense el desglossament per ítems manuals, aquesta realitat és invisible.

**Fórmula PCTE amb pesos diferenciats** — coherència (35 %) i correcció (30 %) prioritzades
```
=ROUND( [[PCTE_ADEQUACIO]]*0.20 + [[PCTE_COHERENCIA]]*0.35 + [[PCTE_CORRECCIO]]*0.30 + [[PCTE_RIQU]]*0.15, 1)
```

| Criteri | Nota T3 | Pes | Contribució |
|---|---|---|---|
| Adequació | 7,1 | 20 % | 1,42 |
| Coherència | 5,4 | 35 % | 1,89 |
| Correcció | 4,2 | 30 % | 1,26 |
| Riquesa | 3,8 | 15 % | 0,57 |
| **PCTE calculada** | | | **5,14** (abans 5,7) |

💬 **Debat:** si l'alumnat sap que coherència i correcció pesen més, canviarà d'estratègia? Seria bo o dolent?

📌 *Si l'alumnat canvia perquè el qualificador ho incentiva, l'estem usant com a eina de regulació de l'aprenentatge, no només de registre. Objecció habitual: «llavors estudien per al qualificador». Resposta: si el qualificador reflecteix el que és lingüísticament important, estudiar per al qualificador és estudiar llengua.*

---

## Cas 4 · La competència que el grup no veia

**Context.** Una EOI implanta per primera vegada un qualificador competencial en tots els grups d'un nivell. Al final del primer semestre, la coordinadora veu que en tots els grups la mediació té notes més baixes i, sobretot, una variància entre grups molt alta.

| Competència | Grup A | Grup B | Grup C | Grup D | Mitjana | Desv. típica |
|---|---|---|---|---|---|---|
| CTO | 7,2 | 6,8 | 7,1 | 7,0 | 7,0 | 0,17 |
| CTE | 6,1 | 5,9 | 6,3 | 6,0 | 6,1 | 0,17 |
| PCTO | 6,8 | 7,2 | 6,5 | 7,1 | 6,9 | 0,29 |
| PCTE | 6,3 | 6,1 | 6,4 | 6,2 | 6,3 | 0,12 |
| **Mediació** | 5,8 | 4,1 | 7,2 | 3,9 | 5,3 | **1,52** |
| EC | 7,8 | 7,6 | 7,9 | 7,7 | 7,8 | 0,12 |

**Nivell 1.** La mediació és la més baixa (5,3): és la més difícil, cal millorar la instrucció en general.

**Nivell 2.** La clau és la **desviació típica**: 1,52 davant de 0,12–0,29 en la resta. Un rang de 3,3 punts entre grups del mateix nivell no s'explica per l'alumnat. Tres problemes possibles:
- **Criteris heterogenis:** cada docent avalua la mediació amb criteris diferents.
- **Instrucció heterogènia:** s'ha integrat de manera molt diferent a cada grup.
- **Conceptualització heterogènia:** el Decret 242/2019 la defineix, però la concreció didàctica deixa molt de marge (mediació lingüística o intercultural).

> 🔍 **Conclusió:** les notes de mediació no serveixen per a avaluar fins que no hi haja un acord docent sobre què, com i amb quines tasques s'avalua. Publicar-les així pot ser injust. El qualificador ha revelat un problema de coordinació.

**Ítem de control (ocult a l'alumnat)** — alerta si la dispersió supera 2 punts
```
=IF(MAX([[MED_GA]],[[MED_GB]],[[MED_GC]],[[MED_GD]]) - MIN([[MED_GA]],[[MED_GB]],[[MED_GC]],[[MED_GD]])>2, "REVISAR", "OK")
```
⚠ El qualificador d'Aules només retorna números: en la versió per a Aules, retorneu 1 (revisar) o 0 (correcte). Vegeu l'Annex A.

💬 **Debat:** si les vostres notes de mediació poden ser inconsistents amb les d'un company, com ho gestionaríeu? Ho portaríeu al claustre? Modificaríeu notes ja donades?

📌 *Territori professional delicat; és normal que el xat calle. Repregunteu: «Pensem en positiu: si férem ara un acord de claustre sobre els criteris de mediació, què hi posaríem com a primer punt?». Això porta de la culpa al disseny.*

> ⚠ Amb les dades de la taula, la desviació típica mostral de mediació dona ≈ 1,55 (no 1,52). La conclusió no canvia.

---

## Cas 5 · Quan el qualificador diu una cosa i la docent en veu una altra

**Context.** La Joana fa setze anys que és professora d'anglés B2 i sempre ha confiat en el seu criteri. Enguany aplica per primera vegada el qualificador competencial. A final de curs, el qualificador dona a la Valentina una nota que no coincideix amb la seua percepció.

| Competència | S2 | S4 | S7 | S10 | S12 | Fórmula | Nota final |
|---|---|---|---|---|---|---|---|
| CTO | 8 | 9 | 8 | 9 | 8 | AVERAGE | 8,4 |
| CTE | 7 | 8 | 7 | 8 | 7 | AVERAGE | 7,4 |
| PCTE | 6 | 6 | 5 | 5 | 4 | evolutiu | 4,0 |
| PCTE_COHERENCIA | — | — | 5 | 5 | 4 | manual | — |
| PCTE_CORRECCIO | — | — | 6 | 5 | 4 | manual | — |
| PCTE_ADEQUACIO | — | — | 6 | 6 | 5 | manual | — |
| Mediació | 7 | 8 | — | 7 | 7 | evolutiu | 7,0 |
| EC | 9 | 9 | 9 | 9 | 9 | manual | 9,0 |

| Component | Pes | Nota | Contribució |
|---|---|---|---|
| CTO | 20 | 8,4 | 1,68 |
| CTE | 20 | 7,4 | 1,48 |
| PCTE | 20 | 4,0 | 0,80 |
| PCTO | 20 | n. d. | — |
| Mediació | 10 | 7,0 | 0,70 |
| EC | 10 | 9,0 | 0,90 |
| **Nota global** | 100 | | **5,56 → No apte per criteri PCTE < 5** |

**Nivell 1 · El que diu el qualificador.** PCTE 4,0 < 5. Amb el requisit mínim del centre (una competència per davall de 5 no es compensa), la nota global és irrellevant: no aprova.

**Nivell 2 · El que veu la Joana.**
- **Context personal:** situació familiar molt difícil al segon semestre (ho ha comunicat per missatge).
- **Participació qualitativa:** sessions síncrones, aportacions de qualitat al fòrum, ajuda a companyes. EC = 9 constant.
- **Interpretació del descens:** cau sobretot la correcció (6 → 4); adequació i coherència aguanten (5). Menys temps per a polir, no ha oblidat escriure.
- **Metacognició:** fa les preguntes «correctes»; sap on és.

> 💬 **Dilema central:** el qualificador aplica bé la regla, però la regla no contempla els casos extrems. Pot —i ha de— aplicar un ajust professional per portar la PCTE de 4 a 5?

| Opció | Acció | Avantatge | Risc |
|---|---|---|---|
| A | Aplicar la fórmula sense excepció. No apte | Coherència total. Cap precedent | Una alumna mereixedora suspén per circumstàncies externes |
| B | Ítem manual d'ajust: +1 a PCTE | El judici professional complementa el sistema | Cal documentar-ho molt bé. Expectatives d'excepció |
| C | Canviar la fórmula per a tothom: mínim 4 (retroactiu) | Equitatiu si hi ha més casos | Canvia les regles a final de partida |
| D | Proposar a coordinació una revisió de mínims per a casos excepcionals | Solució estructural i col·legiada | No resol el cas de la Valentina ara |

**Fórmula PCTE amb ajust limitat** — màxim +1, documentat
```
=IF( [[PCTE_NOTA]]>=4, [[PCTE_NOTA]] + MIN([[PCTE_AJUST]], 1), [[PCTE_NOTA]] )
```
`PCTE_AJUST` és un ítem manual que normalment val 0. En casos excepcionals documentats es posa a 1. `MIN(…, 1)` impedeix superar 1 punt, i el camp és visible a l'informe de la docent.

💬 **Debat:** com valoreu l'opció B? El qualificador hauria de permetre sempre un marge de judici professional, o ser completament automàtic?

📌 *Sol ser la conversa més rica de la sessió. Apareixen tres posicions: sistema pur, judici professional, punt mig (sistema amb marge documentat). Deixeu 2–3 minuts. No tanqueu amb «la resposta correcta»: el debat és la lliçó.*

> 💡 **Idea clau:** el qualificador competencial no substitueix el judici docent: el fa explícit, el complementa i li dona suport. Quan divergeixen, no és el qualificador qui falla: és una oportunitat per a revisar si el disseny reflecteix les decisions pedagògiques que volem prendre.

---

## Annex · Versió breu dels casos (guió de la Sessió 2)

El guió de la Sessió 2 inclou una versió més curta de cinc casos, útil si el temps és molt just o com a escalfament:

| Cas | Dades | Lectura | Decisió |
|---|---|---|---|
| 1 · L'aparentment aprovat | CTO 6→8, CTE 5→4, PCTE 7→6 | Mitjana 6, però dinàmiques creuades | Tasques de CTE ara, mentre és recuperable |
| 2 · Rendiment irregular | 8, 4, 7, 5 | Té nivell; li falta consistència | Planificació i formats, no contingut. Reduir la variància |
| 3 · Bon final, procés inconsistent | Writing 3 → 4 → 7, Mediació 6 | Nivell final o consistència? | Decidir-ho abans del curs (p. ex. 10–20 % de contínua) |
| 4 · Mediació baixa en el grup | CTO 7, CTE 5, PCTE 6, MED 4,5 | Patró de grup → problema d'instrucció | Revisar activitats i criteris de mediació |
| 5 · Participació decreixent | 6, —, 5, — | El silenci és el primer indicador | Contacte ràpid i individual; flexibilitat |
