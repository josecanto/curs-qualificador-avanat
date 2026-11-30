---
fitxer: fitxa-resum.html
nav: Fitxa resum
kicker: Per a tindre a mà
titol: Fitxa resum
lead: Tot el taller en un full, per a imprimir o tindre oberta mentre treballeu al qualificador.
classe: fitxa
descripcio: Tot el taller en una pàgina imprimible: competències, models, IDs, fórmules, patrons i errors típics.
---

## La idea en una frase

> 💡 **No avaluem activitats: avaluem el que l'alumnat és capaç de fer amb la llengua.** Automatitzar és fer explícites les decisions pedagògiques. La mitjana mesura el passat, no el progrés.

## 1 · Organitzeu per competències

| Categoria | Què hi va |
|---|---|
| **CTO** | Evidències de comprensió de textos orals |
| **CTE** | Evidències de comprensió de textos escrits |
| **PCTO** | Evidències de producció i coproducció oral |
| **PCTE** | Evidències de producció i coproducció escrita |
| **MED** | Evidències de mediació |

Les tasques són **evidències** d'una competència, no unitats d'avaluació.

## 2 · Trieu el model de càlcul i comuniqueu-lo

| Model | Lògica | 4 · 6 · 8 |
|---|---|---|
| Acumulatiu | Tot compta igual | 6 |
| Evolutiu | L'última evidència és el nivell | 8 |
| Suficiència | La final, si abans hi ha un mínim (≥ 5) | 8 |

## 3 · Números ID

- Patró `COMPETENCIA_TASCA`: `PCTE_T1`, `PCTE_FINAL`, `CTO_T2`.
- Majúscules i guió baix; sense espais, accents ni guions normals.
- Claudàtors **dobles** només dins de la fórmula: `[[PCTE_T1]]`.
- Dissenyeu-los **abans** de crear els ítems.

## 4 · Fórmules essencials

**Regles:** `;` entre arguments · coma decimal · nota buida = 0 · parèntesis a les comparacions.

| Decisió | Fórmula |
|---|---|
| Mitjana | `=average([[T1]];[[T2]];[[T3]])` |
| Última evidència | `=if([[FINAL]]>0;[[FINAL]];average([[T1]];[[T2]]))` |
| Millor de tres | `=max([[T1]];[[T2]];[[T3]])` |
| Ponderada 70/30 | `=[[CTO]]*0,7+[[CTE]]*0,3` |
| Compensació (llindar 4) | `=if(and([[CTO]]>=4;[[CTE]]>=4);([[CTO]]+[[CTE]])/2;min([[CTO]];[[CTE]]))` |
| Requisit mínim | `=if([[PCTE]]>=5;[[PCTE]];0)` |

**Ruta:** Qualificacions → Configuració del butlletí d'avaluació → Afig un element de qualificació → ⋯ → **Edita el càlcul**.

## 5 · Ítems manuals

1. **Descompondre una rúbrica** (coherència, correcció, adequació).
2. **Registrar el progrés** (final − inicial, o normalitzat).
3. **Ajust professional** limitat (màxim +1), documentat i visible.

## 6 · Tres patrons d'alarma

| Patró | Exemple | Què fer |
|---|---|---|
| Estable sense millora | 6 · 6 · 6 | Proposar un repte |
| Descens i abandó | 7 · 4 · — | Missatge personal **ja** |
| Descompensat amb bona mitjana | CTO 8 · CTE 3 | Intervenir en la competència feble |
| Patró de grup | Mediació baixa en tot el grup | Revisar la vostra instrucció |

## 7 · Què mostrar i què amagar

| Mostrar | Amagar |
|---|---|
| Nota per competència i nota final | Ítems intermedis i de càlcul |
| Nota de cada activitat i feedback | Desglossament de rúbrica (fins al feedback) |
| Criteris en text a la guia docent | Ítems d'ajust i de control |

Amagar un ítem **no** trenca la fórmula.

## 8 · Errors típics

| Problema | Solució |
|---|---|
| Error en desar la fórmula | Copieu l'ID del camp *Número ID*; reviseu `=` i `[[ ]]` |
| Error de «multiplicació implícita» | Heu separat amb comes: useu `;` |
| La condició dona un resultat absurd | Parèntesis: `([[A]]-[[B]])>2` |
| Resultat estrany amb no-lliuraments | La nota buida compta com a 0: useu `[[X]]>0` |
| L'alumnat no entén la nota | Expliqueu la lògica, no la fórmula, a la guia docent |
