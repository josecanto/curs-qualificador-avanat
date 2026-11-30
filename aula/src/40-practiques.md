---
fitxer: practiques.html
nav: Quadern de pràctiques
kicker: Activitats i exercicis
titol: Quadern de pràctiques
lead: Les activitats de les dues sessions i els exercicis de fórmules. Intenteu-los abans d'obrir la solució.
descripcio: Activitats de les sessions, exercicis de fórmules amb solució desplegable i autoavaluació.
---

## Sessió 1 · Activitats

### 1.1 · Com useu ara el qualificador?

Responeu de manera intuïtiva, pensant en el que feu habitualment:

1. Com calculeu la nota final de l'alumnat? *(mitjana de tasques · mitjana ponderada · tenint en compte l'evolució · altres)*
2. Com teniu organitzat el qualificador? *(per tasques · per unitats · per competències · parcialment per competències)*
3. Useu fórmules? Useu ítems manuals? Per a què?

### 1.2 · Detectar problemes en un qualificador real

Observeu el qualificador de la [Sessió 1](sessio-1.html#4-analisi-d-un-qualificador-real) i trobeu-hi dos o tres problemes.

> ✋ **Preguntes guia.** Com està organitzat? Què s'està avaluant realment? Reflecteix competències o activitats? Té en compte el progrés? És clar per a l'alumnat?

<details markdown="1">
<summary>Comprovació</summary>

Està bé si heu trobat almenys tres d'aquests problemes: organització per unitats, fragmentació de les destreses, ús de la mitjana, compensació de competències, notes que l'alumnat no pot interpretar, agregacions incoherents entre unitats.

</details>

### 1.3 · L'aprovaríeu?

UD1: 6 · UD2: 5 · UD3: 7 · UD4: 7 · Examen final: 5 → **aprova**.
En detall: producció escrita bé, producció oral bé, comprensió escrita malament.

Expliqueu en dues frases per què el sistema diu una cosa i la realitat una altra.

## Sessió 2 · Activitats de xat

| Activitat | Què heu d'escriure al xat |
|---|---|
| 2.1 · El vostre qualificador en una frase | Una metàfora, una queixa o un orgull sobre el vostre qualificador |
| 2.2 · Quina nota té en Carles? | La nota de PCTE per a 4 · 6 · 8 i la lògica que la justifica |
| 2.3 · Quin model triaríeu? | Acumulatiu, evolutiu o de suficiència, i per què, pensant en un curs real |
| 2.4 · Un criteri real | Un criteri del vostre sistema en llengua natural (p. ex. «si no supera el 5 en CTO, no aprova») |
| 2.5 · Quin patró veieu més? | «El patró que més he vist és el ___, sobretot en…» |

> ✋ **Activitat 2.4: classifiqueu el vostre criteri.** És un criteri de **compensació** (com es combinen dues competències) o de **requisit mínim** (un llindar que no es pot compensar)?

## Exercicis de fórmules

Escriviu les fórmules amb la sintaxi d'Aules: `;` entre arguments i coma decimal. Teniu la [guia de fórmules](formules.html) a mà.

### Exercici 1 · La millor de tres

Calculeu la nota d'una competència com la millor de tres tasques. IDs: `PCTE_T1`, `PCTE_T2`, `PCTE_T3`.

*Pista:* hi ha una funció que retorna el valor més alt.

<details markdown="1">
<summary>Solució</summary>

```
=max([[PCTE_T1]];[[PCTE_T2]];[[PCTE_T3]])
```

Amb 4, 8 i 6, el resultat és 8.

</details>

### Exercici 2 · Requisit mínim

La nota de PCTE si és 5 o més, i 0 si és inferior. **Ampliació:** la versió suau, que divideix la nota entre 2 quan no arriba al 5.

<details markdown="1">
<summary>Solució</summary>

```
=if([[PCTE]]>=5;[[PCTE]];0)
```

Versió suau:

```
=if([[PCTE]]>=5;[[PCTE]];[[PCTE]]/2)
```

Amb un 4: la primera dona 0 i la suau dona 2.

</details>

### Exercici 3 · Comprensió ponderada

La nota de comprensió combina CTO (70 %) i CTE (30 %).

*Pista:* multipliqueu cada ítem pel seu pes decimal. Els pesos han de sumar 1.

<details markdown="1">
<summary>Solució</summary>

```
=[[CTO]]*0,7+[[CTE]]*0,3
```

Amb CTO 6 i CTE 9 dona 6,9. Reflecteix que, en este nivell, es dona més importància a la comprensió oral.

</details>

### Exercici 4 · L'última evidència

Si `PCTE_FINAL` té nota, és la nota de PCTE. Si no, la mitjana de `PCTE_T1` i `PCTE_T2`.

*Pista:* una tasca sense nota val 0 dins de la fórmula.

<details markdown="1">
<summary>Solució</summary>

```
=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]];average([[PCTE_T1]];[[PCTE_T2]]))
```

Amb 4, 6 i 8 dona 8. Si la final està buida, dona 5.

</details>

### Exercici 5 · Compensació amb llindar

Si CTO i CTE són totes dues 4 o més, la mitjana de les dues. Si no, la més baixa.

<details markdown="1">
<summary>Solució</summary>

```
=if(and([[CTO]]>=4;[[CTE]]>=4);([[CTO]]+[[CTE]])/2;min([[CTO]];[[CTE]]))
```

Comproveu-la: CTO 7 i CTE 6 → 6,5 · CTO 9 i CTE 2 → 2.

</details>

### Exercici 6 · Ampliació: progrés normalitzat

Calculeu el progrés en PCTE com a proporció del recorregut possible entre la primera tasca i el 10, sobre 10 i amb un decimal. Si falta alguna de les dues notes, el resultat ha de ser 0.

<details markdown="1">
<summary>Solució</summary>

```
=if(and([[PCTE_T1]]>0;[[PCTE_FINAL]]>0);round(([[PCTE_FINAL]]-[[PCTE_T1]])/(10-[[PCTE_T1]])*10;1);0)
```

De 3 a 7 → 5,7. De 7 a 8 → 3,3. El primer alumne ha avançat proporcionalment molt més.

</details>

### Exercici 7 · Troba l'error

Cada fórmula té un error. Quin?

1. `=average([[PCTE_T1]],[[PCTE_T2]])`
2. `=if([[A]]-[[B]]>2;1;0)`
3. `=if(ISBLANK([[PCTE_FINAL]]);[[PCTE_T2]];[[PCTE_FINAL]])`
4. `if([[PCTE]]>=5;[[PCTE]];0)`
5. `=max([PCTE_T1];[PCTE_T2])`

<details markdown="1">
<summary>Solució</summary>

1. Separa amb comes: ha de ser `;`.
2. Falten parèntesis: `([[A]]-[[B]])>2`.
3. `ISBLANK` no existeix: `=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]];[[PCTE_T2]])`.
4. Falta el `=` del principi.
5. Els claudàtors han de ser dobles: `[[PCTE_T1]]`.

</details>

## Autoavaluació

Responeu mentalment i després obriu cada resposta.

<details markdown="1">
<summary>1. Per què la mitjana de 2, 4 i 8 no reflecteix el nivell actual?</summary>

Perquè dona el mateix pes als errors inicials que a l'evidència final: mesura el passat, no el progrés.

</details>

<details markdown="1">
<summary>2. Quines són les unitats d'avaluació del model competencial?</summary>

Les activitats de llengua: CTO, CTE, PCTO, PCTE i mediació. Les tasques són evidències d'estes competències.

</details>

<details markdown="1">
<summary>3. Què vol dir «automatitzar» el qualificador?</summary>

Prendre una decisió pedagògica una sola vegada i escriure-la com una regla que s'aplica igual a tot l'alumnat.

</details>

<details markdown="1">
<summary>4. Què heu de fer abans d'escriure qualsevol fórmula?</summary>

Dissenyar la nomenclatura d'IDs i assignar el Número ID a tots els ítems que la fórmula farà servir.

</details>

<details markdown="1">
<summary>5. Si amague un ítem intermedi, la fórmula que el fa servir continua funcionant?</summary>

Sí. Amagar només afecta el que veu l'alumnat.

</details>

<details markdown="1">
<summary>6. Un alumne passa de 7 a 4 i després no lliura. Què hauríeu de fer?</summary>

És el patró de descens i possible abandó: contacte personal i immediat, oferint suport, abans de la tasca final.

</details>
