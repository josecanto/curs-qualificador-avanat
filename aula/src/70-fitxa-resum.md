---
fitxer: fitxa-resum.html
nav: Fitxa resum
kicker: Per a tindre a mà
titol: Fitxa resum
lead: Tot el taller en un full, per a imprimir o tindre oberta mentre treballeu al qualificador.
classe: fitxa
descripcio: Tot el taller en una pàgina imprimible: referents, models, IDs, fórmules, patrons i errors típics.
---

## La idea en una frase

> 💡 **No avaluem activitats: avaluem el grau d'assoliment de les competències específiques o dels resultats d'aprenentatge, a través dels seus criteris.** Automatitzar és fer explícites les decisions pedagògiques. La mitjana mesura el passat, no el progrés.

## 1 · Organitzeu pels referents d'avaluació

| Ensenyament | Categories | Ítems |
|---|---|---|
| Batxillerat · Informàtica I | `CE1`–`CE4` | `CA1_1`…`CA4_3` |
| FP · AFI · GDJE | `RA1`–`RA5` | `RA1_A`…`RA5_K` |
| ESPA · ACT mòdul IV | `CE1`–`CE11` | `CA1_1`…`CA11_4` |

Les tasques són **evidències** de criteris, no unitats d'avaluació.

## 2 · Trieu el model de càlcul

| Model | Lògica | 4 · 6 · 8 |
|---|---|---|
| Acumulatiu | Tot compta igual | 6 |
| Evolutiu | L'última evidència és el grau d'assoliment | 8 |
| Suficiència | La final, si abans hi ha un mínim (≥ 5) | 8 |

## 3 · Números ID

- `CE1`, `RA4` per a categories; `CA1_3`, `RA4_E` per a criteris; `CE3_PFINAL`, `RA4_T2` per a evidències.
- Majúscules i guió baix; sense espais, accents ni punts.
- Claudàtors **dobles** només dins de la fórmula.
- Dissenyeu-los **abans** de crear els ítems.

## 4 · Fórmules essencials

**Regles:** `;` entre arguments · coma decimal · nota buida = 0 · parèntesis a les comparacions.

| Decisió | Fórmula |
|---|---|
| CE a partir dels criteris | `=average([[CA3_1]];[[CA3_2]];[[CA3_3]])` |
| Última evidència | `=if([[RA4_FINAL]]>0;[[RA4_FINAL]];average([[RA4_T1]];[[RA4_T2]]))` |
| Millor de tres | `=max([[CE3_P1]];[[CE3_P2]];[[CE3_PFINAL]])` |
| Compensació (llindar 4) | `=if(and([[CE8]]>=4;[[CE9]]>=4);([[CE8]]+[[CE9]])/2;min([[CE8]];[[CE9]]))` |
| Mínim per RA | `=if(min([[RA1]];…;[[RA5]])>=5;ponderada;min(4;ponderada))` |
| Lliuraments (sobre 10) | `=(([[T1]]>0)+([[T2]]>0)+([[T3]]>0)+([[T4]]>0))/4*10` |

**Ruta:** Qualificacions → Configuració del butlletí d'avaluació → Afig un element de qualificació → ⋯ → **Edita el càlcul**.

## 5 · Una activitat, diversos criteris

| Eina | Al qualificador |
|---|---|
| Rúbrica o guia | **Una sola nota** (el detall és per a l'alumne) |
| **Resultats** | **Un ítem per criteri** (escala 1–4) |
| Una activitat per criteri | Una nota per activitat |
| Competències | Res: només seguiment |

Resultat → nota sobre 10: `=round(max(0;([[CA3_1]]-1)/3*10);1)`

**Ítems manuals:**

1. **Un ítem per criteri** si no hi ha resultats.
2. **Progrés** (final − inicial, o normalitzat).
3. **Ajust professional** limitat (màxim +1), documentat i visible.
4. **Control** ocult: lliuraments, dispersió entre grups.

## 6 · Patrons d'alarma

| Patró | Exemple | Què fer |
|---|---|---|
| Descens i abandó | 7 · 4 · — · — | Missatge personal **ja** |
| Estable sense millora | 6 · 6 · 6 | Proposar una ampliació |
| Descompensat amb bona mitjana | CE1 8 · CE8 3 | Intervenir en la CE feble |
| Patró de grup | Una CE baixa o diferent entre tutors | Revisar instrucció i coordinació |

## 7 · Què mostrar i què amagar

| Mostrar | Amagar |
|---|---|
| Nota per CE o RA i nota final | Ítems de càlcul intermedis |
| Nota de cada activitat i feedback | Criteris desglossats (fins al feedback) |
| Criteris i pesos a la guia | Ítems d'ajust i de control |

Amagar un ítem **no** trenca la fórmula.

## 8 · Errors típics

| Problema | Solució |
|---|---|
| Error en desar la fórmula | Copieu l'ID del camp *Número ID*; reviseu `=` i `[[ ]]` |
| Error de «multiplicació implícita» | Heu separat amb comes: useu `;` |
| La condició dona un resultat absurd | Parèntesis: `([[A]]-[[B]])>2` |
| Resultat estrany amb no-lliuraments | La nota buida compta com a 0: useu `[[X]]>0` |
