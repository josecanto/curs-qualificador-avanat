# Activitats i exercicis · Versió CEEDCV

> Cada activitat diu **què fer**, **on** i **com sabeu que està bé**. Les fórmules estan en sintaxi d'Aules (`;` entre arguments, coma decimal) i s'han comprovat amb el motor de Moodle. Els IDs segueixen les fitxes de `normativa/`.

---

# SESSIÓ 1 · Repensar el qualificador

## Activitat 1.1 · Qüestionari inicial (10 min)

1. Com calculeu la nota final? *(mitjana de tasques · percentatges per tipus d'activitat · per criteris d'avaluació · altres)*
2. Com està organitzat el qualificador? *(per tasques · per temes o UT · per CE o RA · mixt)*
3. Els criteris d'avaluació de la programació apareixen al qualificador? Useu fórmules o ítems manuals?

✅ **Comprovació:** heu enviat el formulari i podeu comparar-vos amb el grup.

---

## Activitat 1.2 · Detectar problemes en un qualificador real (20 min)

Observeu el qualificador per unitats de la Sessió 1 (`captures/s1-01-qualificador-mal-dissenyat.png` o l'equivalent d'Informàtica I o AFI) i trobeu-hi 2 o 3 problemes:
- Com està organitzat?
- Què s'avalua realment: tasques o criteris?
- Es veu el grau d'assoliment de cada CE o RA?
- Té en compte el progrés?
- És clar per a l'alumnat?

✅ **Comprovació:** heu trobat almenys tres d'estos problemes: organització per unitats, fragmentació, mitjana, compensació entre CE o RA, notes no interpretables, agregacions incoherents.

---

## Activitat 1.3 · Aprovaríeu este mòdul? (5 min)

AFI, *Gestió de la documentació jurídica i empresarial*: UT1 6 · UT2 5 · UT3 7 · UT4 7 · Examen final 5 → **aprova**.
Per RA: RA1, RA3 i RA4 bé; **RA2 (informació jurídica) no assolit**.

✅ **Comprovació:** sabeu explicar per què el qualificador diu una cosa i la realitat una altra.

---

## Treball en línia 1 · Analitzar el vostre qualificador (setmana 1)

1. Obriu **Qualificacions → Configuració del butlletí d'avaluació** d'un curs vostre.
2. Responeu: com està organitzat; quina agregació usa cada categoria; si els criteris de la programació hi apareixen; si té en compte el progrés; si una CE o un RA no assolit pot quedar compensat; si l'alumne entén què ha de millorar.
3. Anoteu **una decisió pedagògica implícita** que no hàgeu pres conscientment.

✅ **Comprovació:** una anàlisi d'una pàgina per a la Sessió 2. Plantilla a `aula/treball-en-linia.html`.

---

# SESSIÓ 2 · Automatització, anàlisi i fórmules

## Activitats de xat

| Activitat | Què heu d'escriure |
|---|---|
| 2.1 · El vostre qualificador en una frase | Una metàfora, una queixa o un orgull |
| 2.2 · Quina nota té en Carles en CE3? | Informàtica I: pràctiques 4 · 6 · 8. La nota i la lògica |
| 2.3 · Quin model triaríeu? | Acumulatiu, evolutiu o de suficiència, pensant en una matèria o mòdul vostre |
| 2.4 · Un criteri real | Un criteri en llengua natural (p. ex. «cada RA ha d'arribar a 5») |
| 2.5 · Quin patró veieu més? | «El patró que més he vist és el ___, sobretot en…» |

## Activitat 2.6 · Cinc casos pràctics (14 min)

Vegeu [`casos-practics.md`](casos-practics.md).

---

## Exercicis de fórmules (per a casa, amb solucions)

### Exercici 1 · Una CE a partir dels seus criteris (Informàtica I)
La nota de CE3 (programació) és la mitjana dels criteris `CA3_1`, `CA3_2` i `CA3_3`.

### Exercici 2 · La millor de tres pràctiques (Informàtica I)
La nota del criteri 3.3 és la millor de les pràctiques `CE3_P1`, `CE3_P2` i `CE3_PFINAL`.

### Exercici 3 · Mínim per RA (AFI)
La nota del mòdul és la ponderada dels RA (15 / 15 / 25 / 25 / 20 %) si tots arriben a 5; si no, com a màxim un 4.

### Exercici 4 · Compensació amb llindar (ESPA IV)
CE8 i CE9 es fan mitjana si totes dues arriben a 4; si no, compta la més baixa.

### Exercici 5 · Percentatge de lliuraments (ESPA IV)
Un ítem ocult que diga quin percentatge (sobre 10) de les quatre tasques `CE2_T1`…`CE2_T4` s'han lliurat.

### Exercici 6 · Resultats: de l'escala a la nota (Informàtica I)
Els criteris `CA3_1`, `CA3_2` i `CA3_3` es qualifiquen com a **resultats** amb una escala de 4 nivells (1 = No assolit … 4 = Excel·lent). Calculeu la CE3 sobre 10 com a mitjana dels tres criteris, de manera que el nivell 1 valga 0 i el 4 valga 10, i que un criteri sense qualificar no done un valor negatiu.

### Exercici 7 · Troba l'error
1. `=average([[CA1_1]],[[CA1_2]])`
2. `=if([[RA5]]-[[RA4]]>2;1;0)`
3. `if(min([[RA1]];[[RA2]])>=5;1;0)`
4. `=max([CE3_P1];[CE3_P2])`
5. `=([[CA3_1]]-1)/3*10` (el criteri és un resultat amb escala 1–4)

---

## Solucions

1. `=average([[CA3_1]];[[CA3_2]];[[CA3_3]])` — amb 6, 7 i 8 dona 7.
2. `=max([[CE3_P1]];[[CE3_P2]];[[CE3_PFINAL]])`
3. `=if(min([[RA1]];[[RA2]];[[RA3]];[[RA4]];[[RA5]])>=5;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2;min(4;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2))` — amb tots els RA a 8 menys RA5 = 4, dona 4.
4. `=if(and([[CE8]]>=4;[[CE9]]>=4);([[CE8]]+[[CE9]])/2;min([[CE8]];[[CE9]]))` — 7 i 6 → 6,5 · 9 i 2 → 2.
5. `=(([[CE2_T1]]>0)+([[CE2_T2]]>0)+([[CE2_T3]]>0)+([[CE2_T4]]>0))/4*10` — cada comparació val 1 si la tasca té nota.
6. `=round(average(max(0;([[CA3_1]]-1)/3*10);max(0;([[CA3_2]]-1)/3*10);max(0;([[CA3_3]]-1)/3*10));1)` — nivells 3, 4 i 2 → 6,7. `([[CA3_1]]-1)/3*10` passa de l'escala 1–4 a 0–10 i el `max(0;…)` evita un valor negatiu quan el criteri no està qualificat (val 0).
7. 1) comes en lloc de `;` · 2) falten parèntesis: `([[RA5]]-[[RA4]])>2` · 3) falta el `=` · 4) claudàtors simples · 5) sense `max(0;…)`, un criteri sense qualificar dona −3,3.

## Autoavaluació final (opcional)

1. Què s'avalua en Batxillerat i ESPA, i què en FP?
2. Per què la mitjana de 4, 6 i 8 no reflecteix el grau d'assoliment actual?
3. Com es pot qualificar per criteris si una tasca n'evidencia tres?
4. Què heu de fer abans d'escriure qualsevol fórmula?
5. Quin patró és especialment important en l'alumnat adult a distància?
6. Una rúbrica envia cada fila al qualificador? Quina eina sí que ho fa?

**Respostes:** 1) Competències específiques a través dels criteris; en FP, resultats d'aprenentatge a través dels criteris. 2) Dona el mateix pes als errors inicials que a l'evidència final. 3) Amb un ítem manual per criteri i la CE o el RA calculat a partir d'ells. 4) Dissenyar la nomenclatura i assignar el Número ID a tots els ítems. 5) L'abandó silenciós: descens i no-lliuraments. 6) No: dona una sola nota. Els resultats creen un ítem per criteri; si no estan habilitats, ítems manuals.
