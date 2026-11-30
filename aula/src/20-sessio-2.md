---
fitxer: sessio-2.html
nav: Sessió 2
kicker: Setmana 2 · Sessió síncrona
titol: Automatització, anàlisi i fórmules
lead: Partim de decisions pedagògiques explícites i construïm el sistema que les aplica. Després aprenem a llegir el que el qualificador ens diu de l'alumnat.
descripcio: Models de càlcul, Números ID, ítems manuals, condicions, patrons d'alarma i què mostrar a l'alumnat.
---

## 1 · Automatitzar és fer explícites les decisions

En Carles, alumne de B1 d'anglés, ha fet tres tasques de producció escrita:

| Tasca | Contingut | Nota |
|---|---|---|
| `PCTE_T1` | Carta de presentació (setmana 2) | 4 |
| `PCTE_T2` | Ressenya d'un film (setmana 6) | 6 |
| `PCTE_T3` | Tasca integradora final (setmana 11) | 8 |

> ✋ **Quina nota li donaríeu en producció escrita, i per què?** No cal una xifra exacta: doneu una lògica.

Hi ha tres respostes defensables:

- **«Un 8, és el seu nivell actual»**: l'última evidència és la més representativa.
- **«Un 6, la mitjana»**: totes les evidències compten igual i es premia la constància.
- **«Depén de com ho hages dissenyat»**: sense un model triat, no es pot respondre.

> 💡 **Si no decidim, el sistema decideix per nosaltres.** Aules, per defecte, fa la mitjana. Fer la mitjana també és una decisió: no és neutre. En Carles tindria un 6, encara que el seu nivell actual siga un 8.

**Automatitzar** vol dir prendre la decisió una sola vegada, en dissenyar el qualificador, i escriure-la com una regla que s'aplica a tot l'alumnat. Té tres virtuts:

| Virtut | Què vol dir |
|---|---|
| **Coherència** | La mateixa regla per a tothom |
| **Equitat** | La regla és visible i justificable davant una reclamació |
| **Transparència** | Es documenta a la guia docent i l'alumnat la coneix des del principi |

> «Automatitzar no elimina el judici docent: el fa explícit.»

## 2 · Tres models de càlcul

| Model | Lògica | En Carles (4 · 6 · 8) | Risc |
|---|---|---|---|
| **Acumulatiu** | Totes les evidències valen igual | 6 | Amaga el progrés |
| **Evolutiu** | L'última evidència és el nivell actual | 8 | Premia qui només treballa al final |
| **Suficiència** | La tasca final, si abans hi ha un mínim | 8 | Cal fixar bé el mínim |

**Acumulatiu**

```
=average([[PCTE_T1]];[[PCTE_T2]];[[PCTE_T3]])
```

**Evolutiu**: si la tasca final té nota, val la final; si no, la anterior.

```
=if([[PCTE_T3]]>0;[[PCTE_T3]];[[PCTE_T2]])
```

**Suficiència**: la final, però només si la mitjana de les anteriors arriba a 5.

```
=if(average([[PCTE_T1]];[[PCTE_T2]])>=5;[[PCTE_T3]];[[PCTE_T2]])
```

> 💡 La pregunta no és quina fórmula és millor, sinó **quin model reflecteix la vostra concepció de l'avaluació**. Un cop decidit, comuniqueu-lo a l'alumnat abans de començar el curs.

### Un exemple complet: «prioritza l'última evidència»

| ID a Aules | Tasca | Quan |
|---|---|---|
| `PCTE_T1` | Carta de presentació personal | Setmana 3 |
| `PCTE_T2` | Ressenya d'un esdeveniment cultural | Setmana 7 |
| `PCTE_FINAL` | Dossier integrador (3 textos) | Setmana 12 |

**En llengua natural:** si ha presentat la tasca final, és la que representa el seu nivell; si no, fem la mitjana de les dues primeres.

```
=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]];average([[PCTE_T1]];[[PCTE_T2]]))
```

## 3 · Els Números ID

Cada ítem que apareix en una fórmula necessita un **Número ID**, que s'escriu entre claudàtors dobles: `[[PCTE_T1]]`. Sense ID, la fórmula no funciona.

| ❌ Eviteu | ✓ Recomanat |
|---|---|
| `Tarea 1` (espais, minúscules, accents) | `PCTE_T1` |
| `PCTE Tarea 1` (espai al mig) | `PCTE_T1` |
| `T1` i `TAREA2` (abreviatures mixtes) | `T1` i `T2` |
| `[PCTE_T1]` (claudàtors a l'ID) | `PCTE_T1` (claudàtors només a la fórmula) |
| `PCTE-T1` (guió normal) | `PCTE_T1` (guió baix) |

> ⚠ **Dissenyeu la nomenclatura en paper abans de crear els ítems.** Patró recomanat: `COMPETENCIA_TASCA` (`CTO_T1`, `PCTE_FINAL`, `MED_T2`). Quan una fórmula té cinc o sis referències, llegir-la depén d'això.

## 4 · Ítems manuals

Un **ítem manual** és una columna del qualificador que no està vinculada a cap activitat. La creeu directament, amb nom, Número ID i qualificació màxima, i la ompliu a mà o amb una fórmula. Resolen un problema real: **una activitat pot avaluar diverses competències**, però Aules només li dona una nota.

### Ús 1 · Descompondre una rúbrica

En lloc d'una nota global per a una redacció, tres ítems: `PCTE_COHERENCIA`, `PCTE_CORRECCIO` i `PCTE_ADEQUACIO`. El feedback és més precís i podeu seguir l'evolució de cada criteri al llarg del curs.

### Ús 2 · Registrar el progrés

```
=if(and([[PCTE_T1]]>0;[[PCTE_FINAL]]>0);round([[PCTE_FINAL]]-[[PCTE_T1]];1);0)
```

De 4 a 7 dona 3; de 6 a 6 dona 0. Tingueu en compte que no és just amb qui ja partia d'una nota alta, i que un progrés negatiu queda en 0 si la qualificació mínima de l'ítem és 0.

### Ús 3 · Ajust professional justificat

Un ítem `AJUST_DOCENT` que permet sumar fins a un punt en casos excepcionals.

| Risc | Com gestionar-lo |
|---|---|
| Subjectivitat | Criteris d'ús escrits |
| Inconsistència dins del grup | Els mateixos criteris per a tothom |
| Difícil de justificar | Només en casos excepcionals |
| Tracte desigual | Visible al qualificador, no amagat |

## 5 · Condicions: compensació i mínims

### Compensació amb llindar

> **Criteri:** si té almenys un 4 en CTO i en CTE, la nota de comprensió és la mitjana. Si alguna és inferior a 4, la nota és la més baixa.

```
=if(and([[CTO]]>=4;[[CTE]]>=4);([[CTO]]+[[CTE]])/2;min([[CTO]];[[CTE]]))
```

| Alumne | CTO | CTE | Resultat | Per què |
|---|---|---|---|---|
| Anna | 7 | 6 | 6,5 | Totes dues ≥ 4 → mitjana |
| Berta | 8 | 3 | 3 | CTE < 4 → la més baixa |
| Carla | 4 | 4 | 4 | Totes dues ≥ 4 → mitjana |
| David | 9 | 2 | 2 | Amb la mitjana tindria un 5,5 i aprovaria |

### Requisit mínim

> **Criteri:** si no arriba al 5 en producció escrita, la nota de PCTE és 0.

```
=if([[PCTE]]>=5;[[PCTE]];0)
```

Versió més suau, que divideix la nota entre dos:

```
=if([[PCTE]]>=5;[[PCTE]];[[PCTE]]/2)
```

> 💡 **Primer en llengua natural, després en fórmula.** Si no sabeu explicar en un paràgraf què fa la vostra fórmula, probablement no reflecteix cap decisió real.

## 6 · Llegir el qualificador com a docent

La qualitat pedagògica no la donen les fórmules sofisticades, sinó **la vostra capacitat d'interpretar les dades**.

### El cas de la Sara (febrer)

| CTO | CTE | PCTE | MED | Mitjana |
|---|---|---|---|---|
| 8 | 3 | 7 | 6 | 6 |

| Lectura superficial | Lectura pedagògica |
|---|---|
| Mitjana de 6: va bé | Dèficit molt marcat en CTE |
| No cal intervenir | La diferència CTO 8 / CTE 3 és anòmala |
| Següent alumne | Problema específic: tipus de text, velocitat lectora, vocabulari, estratègies |

Intervenir al febrer és molt més eficaç que al maig.

### Dos informes

| Informe | Qui el veu | Per a què serveix |
|---|---|---|
| **Informe d'usuari** | L'alumne | Veure en quina competència està fort o fluix: autoregulació |
| **Informe de l'avaluador** | Vosaltres | Veure tot el grup i detectar tendències: si tot el grup falla en mediació, cal revisar el disseny del curs |

### Tres patrons d'alarma

| Patró | Exemple | Què indica | Què fer |
|---|---|---|---|
| **Estable sense millora** | 6 · 6 · 6 (tot lliurat) | Les tasques no li suposen un repte | Proposar un repte addicional |
| **Descens i abandó** | 7 · 4 · — | S'està desconnectant del curs | Missatge personal i immediat |
| **Descompensat amb bona mitjana** | CTO 6 → 8, CTE 5 → 4 | Tendències oposades que es cancel·len | Investigar la divergència i intervenir |

> ⚠ A distància, l'alumnat desapareix sense avís. Revisar l'informe una vegada a la setmana buscant el patró «descens i abandó» és el que més alumnat recupera.

## 7 · Què mostrar i què amagar

Un qualificador competencial pot tindre 20 o 30 columnes. Mostrar-les totes no és transparència: és sobrecàrrega.

| ✓ Mostrar a l'alumnat | ⊘ Amagar (només docent) |
|---|---|
| Notes finals per competència | Ítems intermedis de càlcul |
| Nota de cada activitat | Fórmules i variables tècniques |
| Criteris i ponderacions, en text | Desglossament de rúbrica (fins al feedback) |
| Feedback i comentaris | Notes fins acabar de corregir el grup |
| Nota global final | Ítems d'ajust professional |

> 💡 **Amagar un ítem no trenca la fórmula** que el fa servir. I amagar la nota fins haver pujat el feedback fa que l'alumnat llija primer el feedback.

> ⚠ Amagar no és opacitat: la **lògica del càlcul** ha d'estar escrita a la guia docent des del principi.

## 8 · La ruta a Aules, pas a pas

1. Al curs, obriu **Qualificacions → Configuració del butlletí d'avaluació**.
2. Comproveu que tots els ítems que usarà la fórmula tenen **Número ID**. En una activitat: *Paràmetres → Paràmetres comuns del mòdul → Número ID*. En un element manual: menú ⋯ → *Edita*.
3. Creeu l'element que calcularà la nota: **Afig → Afig un element de qualificació**, amb un nom descriptiu («Nota final PCTE»), la qualificació màxima i el seu Número ID.
4. Al menú ⋯ de l'element, trieu **Edita el càlcul** i escriviu la fórmula començant per `=`.
5. Deseu i comproveu el resultat a l'**Informe de l'avaluador** amb un estudiant de prova.

> ⚠ **Si dona error:** copieu l'ID del camp *Número ID* en lloc d'escriure'l a mà, comproveu que la fórmula comença per `=`, que els claudàtors són dobles i que separeu els arguments amb `;`. Teniu tots els detalls a la [guia de fórmules](formules.html).

## 9 · Tres idees per a emportar-vos

1. **Automatitzar és fer explícites les decisions pedagògiques**, en nom del judici docent i no en lloc d'ell.
2. **El qualificador és una eina d'anàlisi**: vos diu on cal suport, quan intervenir i on ajustar la vostra pràctica.
3. **La visibilitat és una decisió pedagògica**: mostreu el que ajuda a aprendre i documenteu sempre la lògica.

> ✋ **Per a la sessió de tancament** presentareu el qualificador que heu dissenyat. No cal que siga perfecte: ha de ser coherent, reflectir una decisió pedagògica clara i que sapigueu explicar per què heu triat cada opció. Vegeu el [treball en línia 2](treball-en-linia.html#treball-en-linia-2-dissenyar-el-vostre-qualificador).
