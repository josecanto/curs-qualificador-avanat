# Fitxa resum · El qualificador avançat d'Aules al CEEDCV

## La idea en una frase
**No avaluem activitats: avaluem el grau d'assoliment de les competències específiques o dels resultats d'aprenentatge, a través dels seus criteris. Automatitzar és fer explícites les decisions pedagògiques.**

## 1. Organitzeu el qualificador pels referents d'avaluació

| Ensenyament | Categories | Ítems |
|---|---|---|
| Batxillerat · PXSI I | `CE1`–`CE5` | Criteris `CA1_1`…`CA5_4` i evidències `CE1_P1`… |
| FP · AFI · GDJE | `RA1`–`RA5` | Criteris `RA1_A`…`RA5_K` i evidències `RA4_T1`… |
| ESPA · ACT mòdul IV | `CE1`–`CE11` | Criteris del nivell II `CA1_1`…`CA11_4` |

Les tasques són **evidències** de criteris, no unitats d'avaluació.

## 2. Trieu el model de càlcul (i poseu-lo a la programació)

| Model | Lògica | 4 · 6 · 8 |
|---|---|---|
| Acumulatiu | Tot compta igual | 6 |
| Evolutiu | L'última evidència és el grau d'assoliment | 8 |
| Suficiència | La final, si abans hi ha un mínim (≥ 5) | 8 |

## 3. Números ID
- `CE1`, `RA4` per a les categories; `CA1_3`, `RA4_E` per als criteris; `CE1_PFINAL`, `RA4_T2` per a les evidències.
- Majúscules i guió baix; sense espais, accents ni punts.
- Claudàtors **dobles** només dins de la fórmula: `[[CA1_3]]`.

## 4. Fórmules de referència (comprovades amb el motor de Moodle)
**Separeu amb `;`, decimals amb coma, parèntesis a les comparacions. Nota buida = 0.**

| Decisió | Fórmula per a Aules |
|---|---|
| CE a partir dels criteris | `=average([[CA1_1]];[[CA1_2]];[[CA1_3]];[[CA1_4]])` |
| Última evidència | `=if([[CE1_PFINAL]]>0;[[CE1_PFINAL]];[[CE1_P2]])` |
| Mòdul FP amb mínim per RA | `=if(min([[RA1]];…;[[RA5]])>=5;ponderada;min(4;ponderada))` |
| Compensació amb llindar | `=if(and([[CE8]]>=4;[[CE9]]>=4);([[CE8]]+[[CE9]])/2;min([[CE8]];[[CE9]]))` |
| Percentatge de lliuraments | `=(([[T1]]>0)+([[T2]]>0)+([[T3]]>0)+([[T4]]>0))/4*10` |

*Ruta:* Qualificacions → Configuració del butlletí d'avaluació → **Afig un element de qualificació** → ⋯ → **Edita el càlcul**. Fórmula completa del mòdul FP: Annex A de `guio-formador.md`.

## 5. Ítems manuals
1. **Un ítem per criteri** quan una tasca n'evidencia diversos.
2. **Progrés** (final − inicial, o normalitzat).
3. **Ajust professional** limitat (màxim +1), documentat i visible.
4. **Control**: lliuraments, dispersió entre grups (ocults).

## 6. Patrons d'alarma

| Patró | Exemple | Què fer |
|---|---|---|
| Estable sense millora | 6 · 6 · 6 | Proposar un repte |
| Descens i abandó | 7 · 4 · — | Missatge personal **ja** |
| Descompensat amb bona mitjana | CE1 8 · CE8 3 | Intervenir en la CE feble |
| Patró de grup | Una CE baixa en tot el grup o diferent entre tutors | Revisar instrucció i coordinació |

## 7. Què mostrar i què amagar

| Mostrar | Amagar |
|---|---|
| Nota per CE o RA i nota final | Ítems de càlcul intermedis |
| Nota de cada activitat i feedback | Criteris desglossats (fins al feedback) |
| Criteris i pesos en text a la guia | Ítems d'ajust i de control |

## Errors típics
| Problema | Solució |
|---|---|
| La fórmula dona error | Copieu l'ID del camp *Número ID*; reviseu `=` i `[[ ]]` |
| Error de «multiplicació implícita» | Heu separat amb comes: useu `;` |
| La condició dona un resultat absurd | Parèntesis: `([[A]]-[[B]])>2` |
| Resultat estrany amb no-lliuraments | La nota buida compta com a 0 |
