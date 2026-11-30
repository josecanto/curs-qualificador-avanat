---
fitxer: practiques.html
nav: Quadern de pràctiques
kicker: Activitats i exercicis
titol: Quadern de pràctiques
lead: Les activitats de les dues sessions i els exercicis de fórmules amb exemples d'Informàtica I, AFI i ESPA. Intenteu-los abans d'obrir la solució.
descripcio: Activitats de les sessions, exercicis de fórmules amb solució desplegable i autoavaluació.
---

## Sessió 1 · Activitats

### 1.1 · Com useu ara el qualificador?

1. Com calculeu la nota final? *(mitjana de tasques · percentatges per tipus d'activitat · per criteris d'avaluació · altres)*
2. Com està organitzat el qualificador? *(per tasques · per temes o UT · per CE o RA · mixt)*
3. Els criteris d'avaluació de la vostra programació apareixen al qualificador? Useu fórmules o ítems manuals?

### 1.2 · Detectar problemes en un qualificador real

Observeu el qualificador de la [Sessió 1](sessio-1.html#4-analisi-d-un-qualificador-real) i trobeu-hi dos o tres problemes.

> ✋ **Preguntes guia.** Com està organitzat? Què s'avalua realment: tasques o criteris? Es veu el grau d'assoliment de cada CE o RA? Té en compte el progrés? És clar per a l'alumnat?

<details markdown="1">
<summary>Comprovació</summary>

Està bé si heu trobat almenys tres d'estos problemes: organització per unitats, fragmentació, ús de la mitjana, compensació entre competències o RA, notes que l'alumnat no pot interpretar, agregacions incoherents.

</details>

### 1.3 · Aprovaríeu este mòdul?

AFI, Gestió de la documentació jurídica i empresarial: UT1 6 · UT2 5 · UT3 7 · UT4 7 · Examen final 5 → **aprova**.
Per RA: RA1, RA3 i RA4 bé; **RA2 (informació jurídica) no assolit**.

Expliqueu en dues frases per què el qualificador diu una cosa i la realitat una altra.

## Sessió 2 · Activitats de xat

| Activitat | Què heu d'escriure al xat |
|---|---|
| 2.1 · El vostre qualificador en una frase | Una metàfora, una queixa o un orgull |
| 2.2 · Quina nota té en Carles en CE3? | Informàtica I, pràctiques 4 · 6 · 8: la nota i la lògica |
| 2.3 · Quin model triaríeu? | Acumulatiu, evolutiu o de suficiència, i per què, pensant en una matèria o mòdul vostre |
| 2.4 · Un criteri real | Un criteri en llengua natural (p. ex. «per a aprovar el mòdul cal superar tots els RA») |
| 2.5 · Quina eina triaríeu? | Rúbrica, resultats o activitats separades per a una activitat vostra que avalue diversos criteris, i per què |
| 2.5 · Quin patró veieu més? | «El patró que més he vist és el ___, sobretot en…» |

> ✋ **Activitat 2.4: classifiqueu el vostre criteri.** És de **mínim** (un llindar que no es pot compensar) o de **compensació** (com es combinen dues competències o RA)?

## Exercicis de fórmules

Escriviu les fórmules amb la sintaxi d'Aules: `;` entre arguments i coma decimal. Teniu la [guia de fórmules](formules.html) i els [referents d'avaluació](referents.html) a mà.

### Exercici 1 · Una CE a partir dels seus criteris (Informàtica I)

La nota de la CE3 (programació) és la mitjana dels seus tres criteris: `CA3_1`, `CA3_2` i `CA3_3`.

<details markdown="1">
<summary>Solució</summary>

```
=average([[CA3_1]];[[CA3_2]];[[CA3_3]])
```

Amb 6, 7 i 8 dona 7.

</details>

### Exercici 2 · La millor de tres pràctiques (Informàtica I)

La nota del criteri 3.3 és la millor de les pràctiques `CE3_P1`, `CE3_P2` i `CE3_PFINAL`.

*Pista:* hi ha una funció que retorna el valor més alt.

<details markdown="1">
<summary>Solució</summary>

```
=max([[CE3_P1]];[[CE3_P2]];[[CE3_PFINAL]])
```

</details>

### Exercici 3 · L'última evidència d'un RA (AFI)

Si `RA4_FINAL` té nota, és la nota del RA4. Si no, la mitjana de `RA4_T1` i `RA4_T2`.

*Pista:* una tasca sense nota val 0 dins de la fórmula.

<details markdown="1">
<summary>Solució</summary>

```
=if([[RA4_FINAL]]>0;[[RA4_FINAL]];average([[RA4_T1]];[[RA4_T2]]))
```

Amb 4, 6 i 8 dona 8. Si la final està buida, dona 5.

</details>

### Exercici 4 · Mínim per RA (AFI)

La nota del mòdul és la ponderada dels RA (RA1 15 %, RA2 15 %, RA3 25 %, RA4 25 %, RA5 20 %) si tots arriben a 5. Si algun no hi arriba, com a màxim un 4.

*Pista:* `min(...)` dona el RA més baix.

<details markdown="1">
<summary>Solució</summary>

```
=if(min([[RA1]];[[RA2]];[[RA3]];[[RA4]];[[RA5]])>=5;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2;min(4;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2))
```

Tots els RA a 8 menys RA5 = 4 → ponderada 7,2, però la nota del mòdul és 4.

</details>

### Exercici 5 · Compensació amb llindar (ESPA)

CE8 i CE9 es fan mitjana si totes dues arriben a 4; si no, compta la més baixa.

<details markdown="1">
<summary>Solució</summary>

```
=if(and([[CE8]]>=4;[[CE9]]>=4);([[CE8]]+[[CE9]])/2;min([[CE8]];[[CE9]]))
```

7 i 6 → 6,5 · 9 i 2 → 2.

</details>

### Exercici 6 · Percentatge de lliuraments (ESPA)

Un ítem ocult que diga, sobre 10, quina part de les quatre tasques `CE2_T1`…`CE2_T4` s'ha lliurat.

*Pista:* una comparació com `[[CE2_T1]]>0` val 1 si és certa.

<details markdown="1">
<summary>Solució</summary>

```
=(([[CE2_T1]]>0)+([[CE2_T2]]>0)+([[CE2_T3]]>0)+([[CE2_T4]]>0))/4*10
```

Dues tasques de quatre → 5. Totes → 10.

</details>

### Exercici 7 · Resultats: de l'escala a la nota (Informàtica I)

Els criteris `CA3_1`, `CA3_2` i `CA3_3` es qualifiquen com a **resultats** amb una escala de 4 nivells (1 = No assolit … 4 = Excel·lent). Calculeu la CE3 sobre 10 com a mitjana dels tres criteris: el nivell 1 ha de valdre 0 i el 4, 10, i un criteri sense qualificar no ha de donar un valor negatiu.

*Pista:* `([[CA3_1]]-1)/3*10` passa de l'escala 1–4 a 0–10.

<details markdown="1">
<summary>Solució</summary>

```
=round(average(max(0;([[CA3_1]]-1)/3*10);max(0;([[CA3_2]]-1)/3*10);max(0;([[CA3_3]]-1)/3*10));1)
```

Nivells 3, 4 i 2 → 6,7. Tots al nivell 1 → 0. Tots al 4 → 10.

</details>

### Exercici 8 · Troba l'error

1. `=average([[CA1_1]],[[CA1_2]])`
2. `=if([[RA5]]-[[RA4]]>2;1;0)`
3. `if(min([[RA1]];[[RA2]])>=5;1;0)`
4. `=max([CE3_P1];[CE3_P2])`
5. `=average([[CA1.1]];[[CA1.2]])`
6. `=([[CA3_1]]-1)/3*10` (el criteri és un resultat amb escala 1–4)

<details markdown="1">
<summary>Solució</summary>

1. Separa amb comes: ha de ser `;`.
2. Falten parèntesis: `([[RA5]]-[[RA4]])>2`.
3. Falta el `=` del principi.
4. Els claudàtors han de ser dobles.
5. Un ID amb punts no és recomanable: useu `CA1_1`.
6. Sense `max(0;…)`, un criteri sense qualificar val 0 i dona −3,3: `=max(0;([[CA3_1]]-1)/3*10)`.

</details>

## Autoavaluació

<details markdown="1">
<summary>1. Què s'avalua en Batxillerat i ESPA, i què en FP?</summary>

En Batxillerat i ESPA, el grau d'assoliment de les competències específiques a través dels seus criteris. En FP, el dels resultats d'aprenentatge a través dels seus criteris.

</details>

<details markdown="1">
<summary>2. Per què la mitjana de 4, 6 i 8 no reflecteix el grau d'assoliment actual?</summary>

Perquè dona el mateix pes als errors inicials que a l'evidència final: mesura el passat, no el progrés.

</details>

<details markdown="1">
<summary>3. Com es pot qualificar per criteris si una tasca n'evidencia tres?</summary>

Amb un ítem manual per criteri i la CE o el RA calculats a partir d'ells.

</details>

<details markdown="1">
<summary>4. Què heu de fer abans d'escriure qualsevol fórmula?</summary>

Dissenyar la nomenclatura d'IDs i assignar el Número ID a tots els ítems que usarà la fórmula.

</details>

<details markdown="1">
<summary>5. Quin patró és especialment important en l'alumnat adult a distància?</summary>

L'abandó silenciós: descens de les notes seguit de no-lliuraments. Cal un contacte personal i immediat.

</details>

<details markdown="1">
<summary>6. Una rúbrica envia cada fila al qualificador? Quina eina sí que ho fa?</summary>

No: dona una sola nota a l'activitat. Els **resultats** creen un ítem del qualificador per criteri; si no estan habilitats, es fan servir ítems manuals.

</details>
