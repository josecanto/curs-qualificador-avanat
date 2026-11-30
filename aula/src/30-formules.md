---
fitxer: formules.html
nav: Guia de fórmules
kicker: Referència
titol: Guia de fórmules per a Aules
lead: Com s'escriuen les fórmules al qualificador d'Aules, les tres regles que eviten quasi tots els errors i les fórmules del taller llestes per a copiar.
descripcio: Sintaxi d'Aules, errors típics i totes les fórmules del taller, comprovades i llestes per a copiar.
---

## 1 · Com és una fórmula d'Aules

```
=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]];average([[PCTE_T1]];[[PCTE_T2]]))
```

| Part | Què és |
|---|---|
| `=` | Tota fórmula comença amb el signe igual |
| `[[PCTE_FINAL]]` | El **Número ID** d'un ítem, entre claudàtors dobles |
| `if(…;…;…)` | Funció: condició; valor si és cert; valor si és fals |
| `;` | Separa els arguments d'una funció |
| `0,7` | Els decimals, amb coma (com els mostra Aules) |

## 2 · Funcions disponibles

| Funció | Què fa | Exemple |
|---|---|---|
| `average(a;b;…)` | Mitjana | `average([[T1]];[[T2]])` |
| `sum(a;b;…)` | Suma | `sum([[T1]];[[T2]])` |
| `max(a;b;…)` | El valor més alt | `max([[T1]];[[T2]];[[T3]])` |
| `min(a;b;…)` | El valor més baix | `min([[CTO]];[[CTE]])` |
| `round(x;d)` | Arredoneix a *d* decimals | `round([[PCTE]];1)` |
| `if(cond;a;b)` | Si la condició es compleix, *a*; si no, *b* | `if([[PCTE]]>=5;[[PCTE]];0)` |
| `and(c1;c2;…)` | Cert si es compleixen totes les condicions | `and([[CTO]]>=4;[[CTE]]>=4)` |
| `or(c1;c2;…)` | Cert si se'n compleix alguna | `or([[T1]]>0;[[T2]]>0)` |
| `floor(x)`, `ceil(x)`, `abs(x)` | Arredonir cap avall, cap amunt, valor absolut | `floor([[PCTE]])` |

**Comparadors:** `>`, `<`, `>=`, `<=`, `==` (igual). Una comparació val 1 si és certa i 0 si és falsa.

> ⚠ **No existeixen:** `ISBLANK`, `NOT`, l'operador «diferent de» (`<>` o `!=`) ni els textos entre cometes (`"Apte"`). Una fórmula només pot retornar números.

## 3 · Les tres regles d'or

### 1. Separeu sempre amb punt i coma

Amb la interfície en valencià, la coma és el separador decimal. Si escriviu `if([[T3]]>0,[[T3]],[[T2]])`, Aules llig les comes com a decimals i la fórmula dona error.

| ❌ Incorrecte | ✓ Correcte |
|---|---|
| `=average([[T1]],[[T2]])` | `=average([[T1]];[[T2]])` |
| `=if([[T3]]>0,[[T3]],[[T2]])` | `=if([[T3]]>0;[[T3]];[[T2]])` |

Els decimals podeu escriure'ls amb coma (`0,7`), que és com Aules els mostrarà després; el punt (`0.7`) també s'accepta.

### 2. Una nota buida val 0

Una tasca sense qualificar compta com a 0 dins de la fórmula. Per a preguntar «té nota?», useu `[[X]]>0`:

```
=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]];[[PCTE_T2]])
```

Si totes les notes que usa la fórmula estan buides, el resultat també queda buit.

### 3. Poseu parèntesis a les comparacions

Aules fa les comparacions **abans** que les sumes i les restes. `[[A]]-[[B]]>2` es calcula com `[[A]]-([[B]]>2)`, i el resultat és absurd.

| ❌ Incorrecte | ✓ Correcte |
|---|---|
| `=if([[A]]-[[B]]>2;1;0)` | `=if(([[A]]-[[B]])>2;1;0)` |

## 4 · Les fórmules del taller

Totes s'han comprovat amb el motor de càlcul de Moodle i valors de prova. Substituïu els IDs pels vostres.

### Models de càlcul

**Acumulatiu**: mitjana de totes les tasques.

```
=average([[PCTE_T1]];[[PCTE_T2]];[[PCTE_T3]])
```

**Evolutiu**: l'última evidència, si n'hi ha.

```
=if([[PCTE_T3]]>0;[[PCTE_T3]];[[PCTE_T2]])
```

**Suficiència**: la final, si la mitjana prèvia arriba a 5.

```
=if(average([[PCTE_T1]];[[PCTE_T2]])>=5;[[PCTE_T3]];[[PCTE_T2]])
```

**Última evidència**: la final; si no n'hi ha, la mitjana de les anteriors.

```
=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]];average([[PCTE_T1]];[[PCTE_T2]]))
```

**Millor de tres**

```
=max([[PCTE_T1]];[[PCTE_T2]];[[PCTE_T3]])
```

**70 % nivell final + 30 % procés**

```
=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]]*0,7+average([[PCTE_T1]];[[PCTE_T2]])*0,3;average([[PCTE_T1]];[[PCTE_T2]]))
```

### Combinar competències

**Ponderada** (CTO 70 %, CTE 30 %)

```
=[[CTO]]*0,7+[[CTE]]*0,3
```

**Compensació amb llindar 4**

```
=if(and([[CTO]]>=4;[[CTE]]>=4);([[CTO]]+[[CTE]])/2;min([[CTO]];[[CTE]]))
```

**Requisit mínim**

```
=if([[PCTE]]>=5;[[PCTE]];0)
```

**Requisit mínim suau**

```
=if([[PCTE]]>=5;[[PCTE]];[[PCTE]]/2)
```

### Ítems manuals

**Rúbrica amb pesos** (coherència i correcció prioritzades)

```
=round([[PCTE_ADEQUACIO]]*0,2+[[PCTE_COHERENCIA]]*0,35+[[PCTE_CORRECCIO]]*0,3+[[PCTE_RIQU]]*0,15;1)
```

**Progrés** (final menys inicial)

```
=if(and([[PCTE_T1]]>0;[[PCTE_FINAL]]>0);round([[PCTE_FINAL]]-[[PCTE_T1]];1);0)
```

**Progrés normalitzat** (sobre el recorregut possible fins al 10)

```
=if(and([[PCTE_T1]]>0;[[PCTE_FINAL]]>0);round(([[PCTE_FINAL]]-[[PCTE_T1]])/(10-[[PCTE_T1]])*10;1);0)
```

**Ajust professional limitat** (com a màxim +1, només si la nota arriba a 4)

```
=if([[PCTE_NOTA]]>=4;[[PCTE_NOTA]]+min([[PCTE_AJUST]];1);[[PCTE_NOTA]])
```

**Ítem de control** (1 = revisar, si la diferència entre grups supera 2 punts)

```
=if((max([[MED_GA]];[[MED_GB]];[[MED_GC]];[[MED_GD]])-min([[MED_GA]];[[MED_GB]];[[MED_GC]];[[MED_GD]]))>2;1;0)
```

> ⚠ **Límits.** El resultat d'un element calculat queda sempre entre la seua qualificació mínima i màxima: un progrés negatiu es mostra com a 0 si el mínim és 0. Al progrés normalitzat, una primera nota de 10 provoca una divisió entre zero.

## 5 · Si la fórmula no funciona

| Què passa | Causa probable | Solució |
|---|---|---|
| Error en desar la fórmula | Un ID mal escrit (majúscula, espai, guió) | Copieu l'ID del camp *Número ID* i enganxeu-lo |
| Error en desar la fórmula | Falta el `=` o heu posat claudàtors simples | `=` al principi i `[[ID]]` |
| Error de «multiplicació implícita» | Arguments separats amb comes | Separeu amb `;` |
| La fórmula no s'accepta | `ISBLANK`, `NOT`, `<>` o textos | Useu `[[X]]>0` i retorneu números |
| Resultat absurd en una condició | Comparació sense parèntesis | `([[A]]-[[B]])>2` |
| Resultat estrany amb no-lliuraments | La nota buida compta com a 0 | Afegiu una condició `[[X]]>0` |

> 💡 **Abans d'usar-la amb alumnat real**, proveu la fórmula al curs de proves amb un estudiant i casos extrems: totes les notes, alguna buida, una nota per davall del llindar.
