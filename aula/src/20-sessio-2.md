---
fitxer: sessio-2.html
nav: Sessió 2
kicker: Setmana 2 · Sessió síncrona
titol: Automatització, anàlisi i fórmules
lead: Partim de decisions pedagògiques explícites, qualifiquem per criteris i construïm el sistema que ho aplica. Després aprenem a llegir el que el qualificador ens diu de l'alumnat.
descripcio: Models de càlcul, Números ID, qualificació per criteris, mínims per RA, patrons d'alarma i què mostrar a l'alumnat.
---

## 1 · Automatitzar és fer explícites les decisions

En Carles cursa Informàtica I a distància. Per a la **CE3** (programació) ha fet tres pràctiques:

| ID a Aules | Pràctica | Nota |
|---|---|---|
| `CE3_P1` | Calculadora de despeses (setmana 3) | 4 |
| `CE3_P2` | Gestor de notes amb llistes (setmana 7) | 6 |
| `CE3_PFINAL` | Joc de preguntes amb fitxers (setmana 12) | 8 |

> ✋ **Quina nota reflecteix millor el grau d'assoliment de la CE3, i per què?** Doneu una lògica, no només una xifra.

Hi ha tres respostes defensables:

- **«Un 8, és el seu nivell actual»**: l'última evidència és la més representativa.
- **«Un 6, la mitjana»**: totes les evidències compten igual i es premia la constància.
- **«Depén de com ho hages dissenyat»**: sense un model triat, no es pot respondre.

> 💡 **Si no decidim, el sistema decideix per nosaltres.** Aules, per defecte, fa la mitjana. Fer la mitjana també és una decisió: no és neutre.

**Automatitzar** vol dir prendre la decisió una vegada, en dissenyar el qualificador, i escriure-la com una regla que s'aplica a tot l'alumnat:

| Virtut | Què vol dir |
|---|---|
| **Coherència** | La mateixa regla per a tothom |
| **Equitat** | La regla és visible i justificable davant una reclamació |
| **Transparència** | Està a la programació i l'alumnat la coneix des del principi |

> «Automatitzar no elimina el judici docent: el fa explícit.»

## 2 · Tres models de càlcul

| Model | Lògica | En Carles (4 · 6 · 8) | Risc |
|---|---|---|---|
| **Acumulatiu** | Totes les evidències valen igual | 6 | Amaga el progrés |
| **Evolutiu** | L'última evidència és el grau d'assoliment actual | 8 | Premia qui només treballa al final |
| **Suficiència** | La final, si abans hi ha un mínim | 8 | Cal fixar bé el mínim |

**Acumulatiu**

```
=average([[CE3_P1]];[[CE3_P2]];[[CE3_PFINAL]])
```

**Evolutiu**: si la pràctica final té nota, val la final; si no, la segona.

```
=if([[CE3_PFINAL]]>0;[[CE3_PFINAL]];[[CE3_P2]])
```

**Suficiència**: la final, si la mitjana de les anteriors arriba a 5.

```
=if(average([[CE3_P1]];[[CE3_P2]])>=5;[[CE3_PFINAL]];[[CE3_P2]])
```

### Un exemple complet en FP

AFI, Gestió de la documentació jurídica i empresarial, **RA4** (emplenar els models de contractació privats):

| ID a Aules | Evidència | Quan |
|---|---|---|
| `RA4_T1` | Contracte de compravenda | Setmana 4 |
| `RA4_T2` | Contracte d'arrendament | Setmana 8 |
| `RA4_FINAL` | Dossier de contractes signats digitalment | Setmana 12 |

**En llengua natural:** si ha presentat el dossier final, és el que representa el grau d'assoliment del RA4; si no, la mitjana dels dos contractes.

```
=if([[RA4_FINAL]]>0;[[RA4_FINAL]];average([[RA4_T1]];[[RA4_T2]]))
```

> 💡 La pregunta no és quina fórmula és millor, sinó **quin model reflecteix la vostra concepció de l'avaluació**. I ha d'estar a la programació abans de començar.

## 3 · Els Números ID

Cada ítem que apareix en una fórmula necessita un **Número ID**, entre claudàtors dobles. Patró proposat per al centre:

| Element | ID | Exemple |
|---|---|---|
| Competència específica | `CE1` | Informàtica I, ESPA |
| Resultat d'aprenentatge | `RA4` | AFI |
| Criteri d'una CE | `CA1_3` | Criteri 1.3 |
| Criteri d'un RA | `RA4_E` | Criteri 4.e) |
| Evidència | `CE3_P2` · `RA4_FINAL` | Pràctica 2 · dossier final |

> ⚠ **Majúscules i guió baix; sense espais, accents ni punts** (`CA1.3` no és un bon ID). Dissenyeu la nomenclatura en paper abans de crear els ítems.

## 4 · Una activitat, diversos criteris: les eines de Moodle

La pràctica final d'en Carles evidencia el criteri 3.1 (estructura del programa), el 3.2 (sintaxi) i el 3.3 (programar, provar i depurar). Aules, per defecte, dona **una nota per activitat**. Si només li posem un 8 global, no sabem si ha fallat en la depuració.

Moodle té quatre eines i cada una fa una cosa diferent. La clau és saber **què arriba al qualificador**:

| Eina | Què arriba al qualificador | Retroacció per criteri | S'usa en fórmules |
|---|---|---|---|
| **Rúbrica o guia d'avaluació** | **Una sola nota**: la suma dels criteris | Sí, nivell i comentari per criteri | Només la nota total |
| **Resultats** | **Un ítem per criteri**, amb escala | Sí, com a nivell | Sí |
| **Una activitat per criteri** | Una nota per activitat | Sí | Sí |
| **Competències** | Res: el seguiment és a part | Pla d'aprenentatge de l'alumne | No |

### La rúbrica: el detall per a l'alumne

Una rúbrica és una taula amb una fila per criteri i uns nivells que expliquen què vol dir assolir-lo. L'alumne la veu abans de lliurar i rep un comentari per criteri. Exemple per a la pràctica final (redacció pròpia, no normativa):

| Criteri | No assolit (1) | En procés (2) | Assolit (3) | Excel·lent (4) |
|---|---|---|---|---|
| 3.1 Estructura del programa | No identifica les parts | Identifica algunes parts | Identifica les parts i com es relacionen | A més, ho justifica i ho documenta |
| 3.2 Sintaxi | Errors que impedixen executar-lo | Correcta, amb errors puntuals | Correcta | Correcta, amb les estructures més adequades |
| 3.3 Programar, provar i depurar | No funciona | Funciona parcialment | Funciona i s'ha provat | Funciona, provat i depurat amb casos límit |

> ⚠ **La rúbrica no envia cada fila al qualificador.** Dona una sola nota a l'activitat. Per a tindre cada criteri per separat cal una de les altres eines.

### Els resultats: un ítem al qualificador per criteri

Els **resultats** (*outcomes*) són l'eina de Moodle que crea un ítem del qualificador per a cada criteri, ligat a una activitat. A la **Tasca**, el formulari de qualificar mostra un desplegable per criteri amb una escala. Cada resultat és una columna pròpia del qualificador i es pot usar en una fórmula com qualsevol altre ítem.

1. Creeu una **escala** del curs amb quatre nivells: *No assolit, En procés, Assolit, Excel·lent*.
2. Creeu un **resultat** del curs per criteri (`CA3_1`, `CA3_2`, `CA3_3`), tots amb eixa escala.
3. A la **configuració de la Tasca**, secció *Resultats*, marqueu els tres.
4. En corregir, trieu el nivell de cada criteri als desplegables, a més de la rúbrica.
5. Al qualificador apareixen tres columnes noves. Amagueu-les i calculeu la CE amb una fórmula (apartat següent).

Admeten resultats la Tasca, el Qüestionari, el Fòrum, la Lliçó, la Base de dades, el Glossari, H5P i SCORM. La Consulta no.

> ⚠ **Rúbrica i desplegables són doble entrada**: no hi ha cap connexió automàtica entre les files de la rúbrica i els resultats. És el preu de tindre el detall per a l'alumne i els criteris al qualificador.

### Una activitat per criteri

El camí que no demana cap configuració especial: dividir l'evidència en activitats més xicotetes, cada una amb la seua nota. Funciona sempre, però fragmenta l'experiència de l'alumnat i multiplica la correcció. Té sentit quan les parts ja són productes diferenciats.

### Competències

El marc de **competències** de Moodle permet vincular competències a les activitats i que l'alumne vega el seu pla. Serveix per al **seguiment**, no per a la nota: es marquen per finalització de l'activitat o a mà, i no entren al qualificador ni a les fórmules.

### Quina triar?

| Si voleu… | Useu |
|---|---|
| Que l'alumne entenga el criteri i reba comentaris | **Rúbrica** |
| Que cada criteri entre al qualificador i a les fórmules | **Resultats** |
| El mateix, però els resultats no estan habilitats | Rúbrica + **ítems manuals** (nota passada a mà o amb *Qualificacions → Importa*) |
| Seguir les competències sense que pesen en la nota | **Competències** |

> 💡 **Combinació recomanada:** rúbrica per a la retroacció i resultats per a la nota.

> ⚠ **Comproveu al vostre Aules** abans de dissenyar res: si veieu **Resultats** i **Escales** al menú *Més* del qualificador (els habilita l'administració del centre, no el docent), si podeu crear-los al curs, si la Tasca mostra la secció *Resultats* i si els ítems de resultat accepten **Número ID**. Sense Número ID no es poden usar a les fórmules.

## 5 · Calcular la CE o el RA a partir dels criteris

Arriben els criteris com a resultats o com a **ítems manuals** (columnes del qualificador no vinculades a cap activitat), la competència es calcula a partir d'ells. Amb ítems manuals, amb notes de 0 a 10:

**Una CE com a mitjana dels seus criteris**

```
=average([[CA3_1]];[[CA3_2]];[[CA3_3]])
```

**Amb resultats** (escala de 1 a 4): cal convertir-la a nota sobre 10, de manera que el nivell 1 valga 0 i el 4 valga 10.

```
=round(average(max(0;([[CA3_1]]-1)/3*10);max(0;([[CA3_2]]-1)/3*10);max(0;([[CA3_3]]-1)/3*10));1)
```

`([[CA3_1]]-1)/3*10` passa de l'escala 1–4 a 0–10. El `max(0;…)` hi és perquè un criteri sense qualificar val 0, per davall del nivell 1. Amb nivells 3, 4 i 2 dona 6,7.

**Un RA amb criteris que no pesen igual** (es dona més pes a emplenar el model, 4.e)

```
=round([[RA4_A]]*0,1+[[RA4_B]]*0,1+[[RA4_C]]*0,1+[[RA4_D]]*0,15+[[RA4_E]]*0,25+[[RA4_F]]*0,15+[[RA4_G]]*0,05+[[RA4_H]]*0,1;1)
```

> 💡 Una mitjana ponderada simple també es pot fer sense fórmula, amb l'agregació **Mitjana ponderada de qualificacions** de la categoria. La fórmula és necessària quan hi ha condicions.

### Altres usos dels ítems manuals

- **Progrés:** `=if(and([[CE3_P1]]>0;[[CE3_PFINAL]]>0);round([[CE3_PFINAL]]-[[CE3_P1]];1);0)`
- **Ajust professional** limitat a un punt, documentat i visible.
- **Control** (ocults a l'alumnat): percentatge de lliuraments, dispersió entre grups.

## 6 · Condicions: mínims i compensació

### Mínim per RA (FP)

> **Criteri:** la nota del mòdul és la ponderada dels RA (15 / 15 / 25 / 25 / 20 %), però només si tots arriben a 5. Si algun no hi arriba, la nota és com a màxim un 4.

```
=if(min([[RA1]];[[RA2]];[[RA3]];[[RA4]];[[RA5]])>=5;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2;min(4;[[RA1]]*0,15+[[RA2]]*0,15+[[RA3]]*0,25+[[RA4]]*0,25+[[RA5]]*0,2))
```

| RA1 | RA2 | RA3 | RA4 | RA5 | Ponderada | Nota del mòdul |
|---|---|---|---|---|---|---|
| 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| 7 | 6 | 8 | 5 | 9 | 7 | 7 |
| 8 | 8 | 8 | 8 | 4 | 7,2 | **4** |

> ⚠ Els pesos i la regla són **exemples**: apliqueu els de la vostra programació i la normativa d'avaluació vigent.

### Compensació amb llindar (ESPA)

> **Criteri:** les CE8 i CE9 de l'àmbit cientificotecnològic (raonament i simbolisme matemàtic) es fan mitjana si totes dues arriben a 4; si no, compta la més baixa.

```
=if(and([[CE8]]>=4;[[CE9]]>=4);([[CE8]]+[[CE9]])/2;min([[CE8]];[[CE9]]))
```

Amb 7 i 6 dona 6,5. Amb 9 i 2 dona 2.

> 💡 **Primer en llengua natural, després en fórmula.** Si no sabeu explicar en un paràgraf què fa la vostra fórmula, probablement no reflecteix cap decisió real.

## 7 · Llegir el qualificador com a docent

### El cas de la Rosa (ESPA, mòdul IV)

La Rosa té 46 anys i cursa el mòdul IV per a obtindre el graduat. A meitat del quadrimestre:

| CE1 · Problemes | CE3 · Informació | CE8 · Raonament matemàtic | CE10 · Patrimoni natural | Mitjana |
|---|---|---|---|---|
| 8 | 7 | 3 | 6 | 6 |

| Lectura superficial | Lectura pedagògica |
|---|---|
| Mitjana de 6: va bé | Dificultat molt marcada en CE8 |
| No cal intervenir | Resol problemes quotidians, però no els modelitza |
| Següent alumna | Intervenció específica en modelització, ara |

### Dos informes

| Informe | Qui el veu | Per a què serveix |
|---|---|---|
| **Informe d'usuari** | L'alumne | Veure quina CE o quin RA ha de reforçar: autoregulació |
| **Informe de l'avaluador** | Vosaltres | Veure tot el grup: si tots fallen en el mateix, cal revisar el disseny |

### Patrons d'alarma

| Patró | Exemple | Què indica | Què fer |
|---|---|---|---|
| **Estable sense millora** | 6 · 6 · 6 (tot lliurat) | Les tasques no li suposen un repte | Proposar una ampliació |
| **Descompensat amb bona mitjana** | CE1 8 · CE8 3 | Una competència feble amagada | Intervenció específica |
| **Descens i abandó silenciós** | 7 · 4 · — · — | S'està desconnectant | Missatge personal **ja** |

> ⚠ **L'abandó és l'alarma principal al CEEDCV.** Alumnat adult, treball i família: desapareix sense avisar. Un ítem ocult amb el percentatge de lliuraments ho fa visible d'un colp d'ull:

```
=(([[CE2_T1]]>0)+([[CE2_T2]]>0)+([[CE2_T3]]>0)+([[CE2_T4]]>0))/4*10
```

Cada comparació val 1 si la tasca té nota: dues de quatre dona un 5.

## 8 · Què mostrar i què amagar

Si qualifiqueu per criteris, Informàtica I té 13 criteris i l'àmbit d'ESPA més de 40. Mostrar-ho tot no és transparència: és sobrecàrrega.

| ✓ Mostrar a l'alumnat | ⊘ Amagar (només docent) |
|---|---|
| Nota de cada CE o RA | Ítems intermedis de càlcul |
| Nota de cada activitat | Criteris desglossats (fins al feedback) |
| Criteris i pesos, en text a la guia | Ítems d'ajust i de control |
| Feedback | Notes fins acabar de corregir el grup |
| Nota final | Variables tècniques |

> 💡 **Amagar un ítem no trenca la fórmula** que el fa servir. I amagar la nota fins haver pujat el feedback fa que l'alumnat llija primer el feedback.

> ⚠ Amagar no és opacitat: la **lògica del càlcul** ha d'estar a la programació i a la guia de la matèria o mòdul.

## 9 · La ruta a Aules, pas a pas

1. Al curs, obriu **Qualificacions → Configuració del butlletí d'avaluació**.
2. Comproveu que tots els ítems que usarà la fórmula tenen **Número ID**. En una activitat: *Paràmetres → Paràmetres comuns del mòdul → Número ID*. En un element manual: menú ⋯ → *Edita*.
3. **Afig → Afig un element de qualificació**: nom descriptiu («Nota del mòdul»), qualificació màxima i Número ID.
4. Al menú ⋯ de l'element, **Edita el càlcul** i escriviu la fórmula començant per `=`.
5. Deseu i comproveu el resultat a l'**Informe de l'avaluador** amb un estudiant de prova.

> ⚠ **Si dona error:** copieu l'ID del camp *Número ID*, comproveu el `=` inicial, els claudàtors dobles i el `;` entre arguments. Detalls a la [guia de fórmules](formules.html).

## 10 · Tres idees per a emportar-vos

1. **Automatitzar és fer explícites les decisions pedagògiques**, en nom del judici docent i no en lloc d'ell.
2. **El qualificador és una eina d'anàlisi**: al CEEDCV, la primera alarma que ha de detectar és l'abandó.
3. **La visibilitat és una decisió pedagògica**: mostreu les CE o els RA i documenteu sempre la lògica.

> ✋ **Per a la sessió de tancament** presentareu el qualificador que heu dissenyat per a una matèria o mòdul vostre: coherent, amb una decisió pedagògica clara i explicable. Vegeu el [treball en línia 2](treball-en-linia.html#treball-en-linia-2-dissenyar-el-vostre-qualificador).
