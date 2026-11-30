---
fitxer: formules.html
nav: Guia de fórmules
kicker: Referència
titol: Guia de fórmules per a Aules
lead: Com s'escriuen les fórmules al qualificador d'Aules, les tres regles que eviten quasi tots els errors i les fórmules del taller llestes per a copiar.
descripcio: Sintaxi d'Aules, errors típics i les fórmules del taller per a Informàtica I, AFI i ESPA, comprovades i llestes per a copiar.
---

## 1 · Com és una fórmula d'Aules

```
=if([[RA4_FINAL]]>0;[[RA4_FINAL]];average([[RA4_T1]];[[RA4_T2]]))
```

| Part | Què és |
|---|---|
| `=` | Tota fórmula comença amb el signe igual |
| `[[RA4_FINAL]]` | El **Número ID** d'un ítem, entre claudàtors dobles |
| `if(…;…;…)` | Funció: condició; valor si és cert; valor si és fals |
| `;` | Separa els arguments d'una funció |
| `0,7` | Els decimals, amb coma (com els mostra Aules) |

## 2 · Funcions disponibles

| Funció | Què fa | Exemple |
|---|---|---|
| `average(a;b;…)` | Mitjana | `average([[CA1_1]];[[CA1_2]])` |
| `sum(a;b;…)` | Suma | `sum([[CE2_T1]];[[CE2_T2]])` |
| `max(a;b;…)` | El valor més alt | `max([[CE3_P1]];[[CE3_P2]])` |
| `min(a;b;…)` | El valor més baix | `min([[RA1]];[[RA2]];[[RA3]])` |
| `round(x;d)` | Arredoneix a *d* decimals | `round([[RA4]];1)` |
| `if(cond;a;b)` | Si la condició es compleix, *a*; si no, *b* | `if([[RA5]]>=5;[[RA5]];0)` |
| `and(c1;c2;…)` | Cert si es compleixen totes | `and([[CE8]]>=4;[[CE9]]>=4)` |
| `or(c1;c2;…)` | Cert si se'n compleix alguna | `or([[CE3_P1]]>0;[[CE3_P2]]>0)` |

**Comparadors:** `>`, `<`, `>=`, `<=`, `==` (igual). Una comparació val 1 si és certa i 0 si és falsa; això permet comptar coses, com les tasques lliurades.

> ⚠ **No existeixen:** `ISBLANK`, `NOT`, l'operador «diferent de» (`<>` o `!=`) ni els textos entre cometes (`"Apte"`). Una fórmula només pot retornar números.

## 3 · Les tres regles d'or

### 1. Separeu sempre amb punt i coma

Amb la interfície en valencià, la coma és el separador decimal. Si separeu amb comes, Aules les llig com a decimals i la fórmula dona error.

| ❌ Incorrecte | ✓ Correcte |
|---|---|
| `=average([[CA1_1]],[[CA1_2]])` | `=average([[CA1_1]];[[CA1_2]])` |
| `=if([[RA5]]>=5,[[RA5]],0)` | `=if([[RA5]]>=5;[[RA5]];0)` |

Els decimals podeu escriure'ls amb coma (`0,7`); el punt (`0.7`) també s'accepta.

### 2. Una nota buida val 0

Una tasca sense qualificar compta com a 0 dins de la fórmula. Per a preguntar «té nota?», useu `[[X]]>0`:

```
=if([[CE3_PFINAL]]>0;[[CE3_PFINAL]];[[CE3_P2]])
```

Si totes les notes que usa la fórmula estan buides, el resultat també queda buit.

### 3. Poseu parèntesis a les comparacions

Aules fa les comparacions **abans** que les sumes i les restes. `[[A]]-[[B]]>2` es calcula com `[[A]]-([[B]]>2)`, i el resultat és absurd.

| ❌ Incorrecte | ✓ Correcte |
|---|---|
| `=if([[RA5]]-[[RA4]]>2;1;0)` | `=if(([[RA5]]-[[RA4]])>2;1;0)` |

## 4 · Les fórmules del taller

Totes s'han comprovat amb el motor de càlcul de Moodle i valors de prova. Els **pesos** són exemples: substituïu-los pels de la vostra programació.

### Batxillerat · Informàtica I

**Una CE com a mitjana dels seus criteris**

```
=average([[CA3_1]];[[CA3_2]];[[CA3_3]])
```

**Nota de la matèria** (CE1 25 %, CE2 30 %, CE3 30 %, CE4 15 %)

```
=[[CE1]]*0,25+[[CE2]]*0,3+[[CE3]]*0,3+[[CE4]]*0,15
```

**Acumulatiu**

```
=average([[CE3_P1]];[[CE3_P2]];[[CE3_PFINAL]])
```

**Evolutiu**

```
=if([[CE3_PFINAL]]>0;[[CE3_PFINAL]];[[CE3_P2]])
```

**Suficiència**

```
=if(average([[CE3_P1]];[[CE3_P2]])>=5;[[CE3_PFINAL]];[[CE3_P2]])
```

**Millor de tres pràctiques**

```
=max([[CE3_P1]];[[CE3_P2]];[[CE3_PFINAL]])
```

**Progrés** i **progrés normalitzat**

```
=if(and([[CE3_P1]]>0;[[CE3_PFINAL]]>0);round([[CE3_PFINAL]]-[[CE3_P1]];1);0)
```

```
=if(and([[CE3_P1]]>0;[[CE3_PFINAL]]>0);round(([[CE3_PFINAL]]-[[CE3_P1]])/(10-[[CE3_P1]])*10;1);0)
```

### Criteris avaluats com a resultats (escala de 1 a 4)

Un resultat és un ítem d'escala: els seus valors són 1 (*No assolit*), 2, 3 i 4 (*Excel·lent*). Per a usar-lo com a nota cal convertir-lo. Un criteri sense qualificar val 0, per davall del nivell 1: per això el `max(0;…)`.

**Un criteri: de l'escala 1–4 a nota sobre 10**

```
=round(max(0;([[CA3_1]]-1)/3*10);1)
```

Nivell 1 → 0 · 2 → 3,3 · 3 → 6,7 · 4 → 10 · sense qualificar → 0.

**La CE3 com a mitjana dels tres criteris**

```
=round(average(max(0;([[CA3_1]]-1)/3*10);max(0;([[CA3_2]]-1)/3*10);max(0;([[CA3_3]]-1)/3*10));1)
```

**La CE3 amb pesos** (30 / 30 / 40 %)

```
=round(max(0;([[CA3_1]]-1)/3*10)*0,3+max(0;([[CA3_2]]-1)/3*10)*0,3+max(0;([[CA3_3]]-1)/3*10)*0,4;1)
```

**Nombre de criteris assolits** (nivell 3 o més)

```
=([[CA3_1]]>=3)+([[CA3_2]]>=3)+([[CA3_3]]>=3)
```

**La CE3 amb mínim**: si algun criteri no arriba a *Assolit*, com a màxim un 4

```
=if(min([[CA3_1]];[[CA3_2]];[[CA3_3]])>=3;round(average(max(0;([[CA3_1]]-1)/3*10);max(0;([[CA3_2]]-1)/3*10);max(0;([[CA3_3]]-1)/3*10));1);min(4;round(average(max(0;([[CA3_1]]-1)/3*10);max(0;([[CA3_2]]-1)/3*10);max(0;([[CA3_3]]-1)/3*10));1)))
```

> ⚠ Un resultat només es pot usar en una fórmula si té **Número ID**. Comproveu que el vostre Aules ho permet.

### FP · AFI · Gestió de la documentació jurídica i empresarial

**Un RA a partir dels seus criteris amb pesos**

```
=round([[RA4_A]]*0,1+[[RA4_B]]*0,1+[[RA4_C]]*0,1+[[RA4_D]]*0,15+[[RA4_E]]*0,25+[[RA4_F]]*0,15+[[RA4_G]]*0,05+[[RA4_H]]*0,1;1)
```

**Última evidència en un RA**

```
=if([[RA4_FINAL]]>0;[[RA4_FINAL]];average([[RA4_T1]];[[RA4_T2]]))
```

**70 % evidència final + 30 % procés**

```
=if([[RA4_FINAL]]>0;[[RA4_FINAL]]*0,7+average([[RA4_T1]];[[RA4_T2]])*0,3;average([[RA4_T1]];[[RA4_T2]]))
```

**Nota del mòdul amb mínim de 5 en cada RA** (RA1 15 %, RA2 15 %, RA3 25 %, RA4 25 %, RA5 20 %)

```
=if(min([[RA1]];[[RA2]];[[RA3]];[[RA4]];[[RA5]])>=5;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2;min(4;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2))
```

**Ajust professional limitat** (com a màxim +1, només si el RA arriba a 4)

```
=if([[RA5_NOTA]]>=4;[[RA5_NOTA]]+min([[RA5_AJUST]];1);[[RA5_NOTA]])
```

### ESPA · Àmbit cientificotecnològic, mòdul IV

**Compensació amb llindar entre CE8 i CE9**

```
=if(and([[CE8]]>=4;[[CE9]]>=4);([[CE8]]+[[CE9]])/2;min([[CE8]];[[CE9]]))
```

**Informe científic per criteris amb pesos**

```
=round([[CA2_2]]*0,3+[[CA2_3]]*0,35+[[CA3_4]]*0,15+[[CA4_3]]*0,2;1)
```

**Nota de l'àmbit** (totes les CE pesen igual)

```
=average([[CE1]];[[CE2]];[[CE3]];[[CE4]];[[CE5]];[[CE6]];[[CE7]];[[CE8]];[[CE9]];[[CE10]];[[CE11]])
```

**Percentatge de lliuraments** (ítem ocult)

```
=(([[CE2_T1]]>0)+([[CE2_T2]]>0)+([[CE2_T3]]>0)+([[CE2_T4]]>0))/4*10
```

**Alerta d'abandó** (1 si ha lliurat menys de 3 de 4 tasques)

```
=if((([[CE2_T1]]>0)+([[CE2_T2]]>0)+([[CE2_T3]]>0)+([[CE2_T4]]>0))<3;1;0)
```

**Alerta de dispersió entre grups** (1 si la diferència supera 2 punts)

```
=if((max([[CE7_GA]];[[CE7_GB]];[[CE7_GC]];[[CE7_GD]])-min([[CE7_GA]];[[CE7_GB]];[[CE7_GC]];[[CE7_GD]]))>2;1;0)
```

> ⚠ **Límits.** El resultat d'un element calculat queda sempre entre la seua qualificació mínima i màxima: un progrés negatiu es mostra com a 0 si el mínim és 0.

## 5 · Si la fórmula no funciona

| Què passa | Causa probable | Solució |
|---|---|---|
| Error en desar la fórmula | Un ID mal escrit (majúscula, espai, punt) | Copieu l'ID del camp *Número ID* i enganxeu-lo |
| Error en desar la fórmula | Falta el `=` o heu posat claudàtors simples | `=` al principi i `[[ID]]` |
| Error de «multiplicació implícita» | Arguments separats amb comes | Separeu amb `;` |
| La fórmula no s'accepta | `ISBLANK`, `NOT`, `<>` o textos | Useu `[[X]]>0` i retorneu números |
| Resultat absurd en una condició | Comparació sense parèntesis | `([[A]]-[[B]])>2` |
| Resultat estrany amb no-lliuraments | La nota buida compta com a 0 | Afegiu una condició `[[X]]>0` |

> 💡 **Abans d'usar-la amb alumnat real**, proveu la fórmula al curs de proves amb casos extrems: totes les notes, alguna buida, un RA per davall de 5.
