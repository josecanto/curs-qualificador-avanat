# Fitxa resum · El qualificador avançat d'Aules a les EOI

## La idea en una frase
**No avaluem activitats: avaluem el que l'alumnat és capaç de fer amb la llengua. Automatitzar és fer explícites les decisions pedagògiques.**

## 1. Organitzeu per competències, no per tasques
| Categoria | Què hi va |
|---|---|
| **CTO** · comprensió de textos orals | Evidències de comprensió oral |
| **CTE** · comprensió de textos escrits | Evidències de comprensió escrita |
| **PCTO** · producció i coproducció oral | Evidències orals |
| **PCTE** · producció i coproducció escrita | Evidències escrites |
| **MED** · mediació | Evidències de mediació |

Les tasques són **evidències** d'una competència. La mitjana **mesura el passat**, no el progrés.

## 2. Trieu el model de càlcul (i comuniqueu-lo)
| Model | Lògica | Exemple 4 → 6 → 8 |
|---|---|---|
| Acumulatiu | Tot compta igual | 6 |
| Evolutiu | L'última evidència és el nivell | 8 |
| Suficiència | La final, si abans hi ha un mínim (≥ 5) | 8 (si la mitjana prèvia ≥ 5) |

## 3. Números ID: dissenyeu-los abans de crear res
- `COMPETENCIA_TASCA`: `PCTE_T1`, `PCTE_FINAL`, `CTO_T2`.
- Majúscules i guió baix. Sense espais, accents ni guions normals.
- Claudàtors **dobles** només dins de la fórmula: `[[PCTE_T1]]`.

## 4. Fórmules de referència (comprovades amb el motor de Moodle)
**Separeu amb `;`, decimals amb coma, parèntesis a les comparacions. Nota buida = 0.**

| Decisió | Fórmula per a Aules |
|---|---|
| Mitjana | `=average([[A]];[[B]])` |
| Última evidència | `=[[FINAL]]+average([[T1]];[[T2]])*(1-min(1;ceil([[FINAL]])))` |
| Millor de tres | `=max([[T1]];[[T2]];[[T3]])` |
| Compensació amb llindar 4 | `=min([[CTO]];[[CTE]])+abs([[CTO]]-[[CTE]])/2*min(1;floor([[CTO]]/4))*min(1;floor([[CTE]]/4))` |
| Requisit mínim | `=[[PCTE]]*min(1;floor([[PCTE]]/5))` |
| Ponderada 70/30 | `=[[CTO]]*0,7+[[CTE]]*0,3` |

*Interruptors:* `min(1;floor(x/5))` = 1 si x ≥ 5 · `min(1;ceil(x))` = 1 si x té nota. Si la vostra Aules accepta `if(cond;a;b)`, també podeu usar-lo. Més fórmules: Annex A de `guio-formador.md`.

*Ruta:* Qualificacions → Configuració del butlletí d'avaluació → **Afig un element de qualificació** → ⋯ → **Edita el càlcul**.

## 5. Ítems manuals: tres usos
1. **Descompondre una rúbrica** (coherència, correcció, adequació).
2. **Registrar el progrés** (final − inicial; millor normalitzat).
3. **Ajust professional** limitat (màxim ±1), documentat i visible.

## 6. Llegiu el qualificador: tres patrons d'alarma
| Patró | Exemple | Què fer |
|---|---|---|
| Estable sense millora | 6 · 6 · 6 | Proposar un repte |
| Descens i abandó | 7 · 4 · — | Missatge personal **ja** |
| Descompensat amb bona mitjana | CTO 8 · CTE 3 | Intervenció específica en la competència feble |
| Patró de grup | MED baixa en tot el grup | Revisar la vostra instrucció |

## 7. Què mostrar i què amagar
| Mostrar | Amagar |
|---|---|
| Nota per competència i nota final | Ítems intermedis i de càlcul |
| Nota de cada activitat i feedback | Desglossament de rúbrica (fins al feedback) |
| Criteris en text a la guia docent | Ítems d'ajust i de control |

Amagar un ítem **no** trenca la fórmula.

## Errors típics
| Problema | Solució |
|---|---|
| La fórmula dona error | Copieu l'ID del camp *Número ID*; reviseu `=` i `[[ ]]` |
| Error de «multiplicació implícita» | Heu separat amb comes: useu `;` |
| La condició dona un resultat absurd | Poseu parèntesis: `([[A]]-[[B]])>2` |
| Resultat estrany amb no-lliuraments | La nota buida compta com a 0 |
| L'alumnat no entén la nota | Expliqueu la lògica (no la fórmula) a la guia docent |
