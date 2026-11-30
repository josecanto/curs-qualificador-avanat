---
fitxer: casos.html
nav: Casos pràctics
kicker: Sessió 2 · Bloc D
titol: Cinc casos pràctics
lead: Cinc situacions reals de grups d'EOI. Mireu les dades, feu la vostra lectura i, després del debat, obriu l'anàlisi.
descripcio: Cinc escenaris amb dades reals: progrés, constància, rúbriques, coordinació i judici professional.
---

## Com treballar cada cas

1. **Mireu les dades** i feu una primera lectura: què vos diuen?
2. **Escriviu-la al xat** en una o dues frases.
3. Després del debat, obriu **la lectura pedagògica** i la **fórmula** proposada.
4. Responeu la **pregunta de debat**: no hi ha una única resposta correcta.

> 💡 En cada cas hi ha dos nivells de lectura: el **superficial** (la nota global) i el **pedagògic** (el que hi ha darrere). La diferència entre els dos és el que aprenem a veure.

## 1 · Millora real o efecte esprint?

L'Aigerim és una alumna adulta d'anglés B2 que treballa a temps complet. Ha lliurat amb irregularitat, però les notes mostren una tendència aparentment positiva.

| Competència / tasca | S3 | S6 | S9 | S12 (final) | Càlcul actual |
|---|---|---|---|---|---|
| PCTE · Carta formal | 4 | — | 6 | 8 | Evolutiu: la final |
| CTO · Pòdcast | 5 | 6 | — | 7 | Mitjana |
| CTE · Informe | 6 | 5 | 4 | 5 | Mitjana |
| Mediació | — | 4 | — | 6 | Evolutiu: l'última |
| EC · Participació al fòrum | 3 | 4 | 5 | 6 | Manual |

> ✋ **La vostra lectura.** La nota global és aproximadament 6,4 i la PCTE passa de 4 a 8. Com valoreu la seua evolució?

<details markdown="1">
<summary>Lectura pedagògica</summary>

- **Efecte esprint en PCTE.** De S9 a S12 puja 2 punts en una sola tasca; de S3 a S9 havia pujat 2 punts en sis setmanes. Pot ser perquè sap que la final compta més, perquè ha tingut més temps o perquè ha usat recursos externs.
- **CTE en descens.** 6 → 5 → 4 i rebot a 5. Típic de qui dedica el temps a la tasca que «compta» i descuida les receptives.
- **No-lliuraments selectius.** CTO de S9 i mediació de S3 i S9 buides: no lliura quan la nota no compta directament.

**La pregunta clau:** el 8 final és fruit de l'aprenentatge del curs o d'un esforç concentrat al final? I, si és el segon, el nostre disseny l'incentiva sense voler?

**Fórmula alternativa:** 70 % nivell final + 30 % procés.

```
=if([[PCTE_FINAL]]>0;[[PCTE_FINAL]]*0,7+average([[PCTE_T1]];[[PCTE_T2]])*0,3;average([[PCTE_T1]];[[PCTE_T2]]))
```

Amb 4, 6 i 8: 8 × 0,7 + 5 × 0,3 = **7,1**. La nota canvia poc, però el sistema ja no incentiva l'esprint final.

</details>

> 💬 **Debat.** El model 70/30 és més just que el 100 % evolutiu? Quin missatge dona cada model a l'alumnat? I a una alumna adulta que treballa i no pot ser constant?

## 2 · La paradoxa de l'alumne constant

En Marc, francés C1, lliura totes les tasques a temps, no falta mai i participa als fòrums. Les notes quasi no canvien. Rep un apte, però el docent té la sensació que hauria pogut arribar molt més lluny.

| Competència | S2 | S4 | S6 | S8 | S10 | S12 | Lliurat |
|---|---|---|---|---|---|---|---|
| CTO | 6 | 7 | 6 | 7 | 6 | 7 | 100 % |
| CTE | 7 | 6 | 7 | 6 | 7 | 6 | 100 % |
| PCTO | — | — | 6 | — | — | 7 | 40 % |
| PCTE | 6 | 6 | 7 | 6 | 6 | 6 | 100 % |
| Mediació | — | 6 | — | 6 | — | 6 | 50 % |
| EC | 8 | 8 | 8 | 8 | 8 | 8 | 100 % |

> ✋ **La vostra lectura.** Nota global ≈ 6,7, alumne constant i sense incidències. Tot correcte?

<details markdown="1">
<summary>Lectura pedagògica</summary>

- **Oscil·lació perfecta** entre 6 i 7 en CTO i CTE, mai un 5 ni un 8: les tasques no discriminen prou als extrems.
- **PCTO subrepresentada** (40 %), però quan la fa trau 6–7: potser evita l'oral per inseguretat.
- **EC alta i competències estables:** sap maximitzar la participació, però les competències no avancen.
- **Cap variació des de la primera setmana:** les tasques no li suposen un repte.

| Hipòtesi A · disseny | Hipòtesi B · motivació |
|---|---|
| Les tasques no discriminen prou nivells | Sap el mínim per a traure un 6–7 |
| No hi ha tasques de dificultat alta | Evita la dificultat per no baixar notes |
| **Intervenció:** tasques de nivell alt | **Intervenció:** parlar dels seus objectius |

**Fórmula:** un ítem de progrés que fa visible la falta de progressió.

```
=if(and([[PCTE_T1]]>0;[[PCTE_FINAL]]>0);round([[PCTE_FINAL]]-[[PCTE_T1]];1);0)
```

En Marc: de 6 a 6, progrés 0. Versió normalitzada, que no perjudica qui ja partia d'alt:

```
=if(and([[PCTE_T1]]>0;[[PCTE_FINAL]]>0);round(([[PCTE_FINAL]]-[[PCTE_T1]])/(10-[[PCTE_T1]])*10;1);0)
```

</details>

> 💬 **Debat.** Com interpretaríeu un 0 al camp «Progrés» a final de curs? És un problema del disseny del curs o de l'actitud de l'alumne?

## 3 · El grup que fa bé la tasca per la raó equivocada

Vint alumnes d'alemany B1 a distància. La PCTE ha millorat entre la primera i la darrera tasca. Però el desglossament per criteris de rúbrica, creat amb ítems manuals, mostra un patró inesperat.

| Criteri de rúbrica | T1 | T2 | T3 | Tendència |
|---|---|---|---|---|
| Adequació al context | 4,2 | 5,8 | 7,1 | ↑ +2,9 |
| Coherència i cohesió | 5,1 | 5,3 | 5,4 | → +0,3 |
| Correcció lingüística | 4,8 | 4,5 | 4,2 | ↓ −0,6 |
| Riquesa lèxica | 4,1 | 4,0 | 3,8 | ↓ −0,3 |
| **Nota global PCTE** | 4,6 | 5,0 | 5,7 | ↑ +1,1 |

> ✋ **La vostra lectura.** La nota global millora 1,1 punts. Ha funcionat el curs?

<details markdown="1">
<summary>Lectura pedagògica</summary>

- **Adequació +2,9:** el grup ha après el que s'ha treballat explícitament i el que la rúbrica premia.
- **Coherència +0,3:** l'organització del discurs quasi no millora.
- **Correcció −0,6:** efecte col·lateral; menys atenció als errors.
- **Riquesa −0,3:** quan les tasques es compliquen, tornen al vocabulari segur.

**Diagnosi:** el grup ha après a superar el sistema, no a escriure millor. Sense el desglossament per criteris, això és invisible.

**Fórmula:** pesos diferenciats per a cada criteri.

```
=round([[PCTE_ADEQUACIO]]*0,2+[[PCTE_COHERENCIA]]*0,35+[[PCTE_CORRECCIO]]*0,3+[[PCTE_RIQU]]*0,15;1)
```

| Criteri | Nota T3 | Pes | Contribució |
|---|---|---|---|
| Adequació | 7,1 | 20 % | 1,42 |
| Coherència | 5,4 | 35 % | 1,89 |
| Correcció | 4,2 | 30 % | 1,26 |
| Riquesa | 3,8 | 15 % | 0,57 |
| **PCTE** | | | **5,1** (abans 5,7) |

</details>

> 💬 **Debat.** Si l'alumnat sap que la coherència i la correcció pesen més, canviarà d'estratègia? Seria bo o dolent que estudiara «per al qualificador»?

## 4 · La competència que el grup no veia

Una EOI usa per primera vegada un qualificador competencial en tots els grups d'un nivell. Al final del primer semestre, la coordinadora compara les mitjanes.

| Competència | Grup A | Grup B | Grup C | Grup D | Mitjana | Desviació típica |
|---|---|---|---|---|---|---|
| CTO | 7,2 | 6,8 | 7,1 | 7,0 | 7,0 | 0,17 |
| CTE | 6,1 | 5,9 | 6,3 | 6,0 | 6,1 | 0,17 |
| PCTO | 6,8 | 7,2 | 6,5 | 7,1 | 6,9 | 0,29 |
| PCTE | 6,3 | 6,1 | 6,4 | 6,2 | 6,3 | 0,12 |
| **Mediació** | 5,8 | 4,1 | 7,2 | 3,9 | 5,3 | **1,55** |
| EC | 7,8 | 7,6 | 7,9 | 7,7 | 7,8 | 0,12 |

> ✋ **La vostra lectura.** La mediació té la mitjana més baixa. Què en concloeu?

<details markdown="1">
<summary>Lectura pedagògica</summary>

La clau no és la mitjana de mediació, sinó la **desviació típica**: 1,55 davant de 0,12–0,29 a la resta. Una diferència de 3,3 punts entre grups del mateix nivell no s'explica per l'alumnat. Pot haver-hi:

- **criteris d'avaluació diferents** entre docents;
- **instrucció diferent**: cada grup ha treballat la mediació d'una manera;
- **concepcions diferents** de què és la mediació.

**Conclusió:** les notes de mediació no són fiables fins que no hi haja un acord docent sobre què, com i amb quines tasques s'avalua. El qualificador ha revelat un problema de coordinació.

**Fórmula:** un ítem de control, ocult a l'alumnat, que val 1 si la diferència entre grups supera 2 punts.

```
=if((max([[MED_GA]];[[MED_GB]];[[MED_GC]];[[MED_GD]])-min([[MED_GA]];[[MED_GB]];[[MED_GC]];[[MED_GD]]))>2;1;0)
```

Fixeu-vos en els parèntesis al voltant de la resta: sense ells, Aules faria primer la comparació.

</details>

> 💬 **Debat.** Si féssem ara un acord de claustre sobre els criteris de mediació, quin seria el primer punt?

## 5 · Quan el qualificador i la docent no coincideixen

La Joana fa setze anys que és professora d'anglés B2. Enguany usa per primera vegada el qualificador competencial. Al final del curs, la nota de la Valentina no coincideix amb la seua percepció.

| Competència | S2 | S4 | S7 | S10 | S12 | Càlcul | Nota |
|---|---|---|---|---|---|---|---|
| CTO | 8 | 9 | 8 | 9 | 8 | Mitjana | 8,4 |
| CTE | 7 | 8 | 7 | 8 | 7 | Mitjana | 7,4 |
| PCTE | 6 | 6 | 5 | 5 | 4 | Evolutiu | 4,0 |
| Mediació | 7 | 8 | — | 7 | 7 | Evolutiu | 7,0 |
| EC | 9 | 9 | 9 | 9 | 9 | Manual | 9,0 |

Nota global ponderada: **5,56**. Però el centre té un requisit mínim: una competència per davall de 5 no es pot compensar. **La Valentina no aprova.**

> 📊 **El que sap la Joana.** La Valentina ha tingut una situació familiar molt difícil al segon semestre. Participa molt a les sessions i als fòrums i ajuda les companyes. El descens de PCTE és sobretot en correcció lingüística (de 6 a 4); l'adequació i la coherència aguanten.

> ✋ **Què faríeu?** Penseu-ho abans d'obrir les opcions.

<details markdown="1">
<summary>Les quatre opcions de la Joana</summary>

| Opció | Acció | Avantatge | Risc |
|---|---|---|---|
| A | Aplicar la regla. No apta | Coherència total | Una alumna mereixedora suspén per circumstàncies externes |
| B | Ajust professional de +1 en PCTE | El judici docent complementa el sistema | Cal documentar-ho molt bé |
| C | Baixar el mínim a 4 per a tothom | Equitatiu si hi ha més casos | Canvia les regles a final de curs |
| D | Proposar a coordinació una revisió per a casos excepcionals | Solució col·legiada | No resol el cas ara |

**Fórmula amb ajust limitat:** `PCTE_AJUST` val normalment 0; en casos documentats, 1. Mai pot sumar més d'un punt.

```
=if([[PCTE_NOTA]]>=4;[[PCTE_NOTA]]+min([[PCTE_AJUST]];1);[[PCTE_NOTA]])
```

</details>

> 💬 **Debat.** El qualificador hauria de permetre sempre un marge de judici professional, o hauria de ser completament automàtic?

> 💡 **El qualificador competencial no substitueix el judici docent: el fa explícit, el complementa i li dona suport.** Quan divergeixen, és una oportunitat per a revisar si el disseny reflecteix les decisions que volem prendre.
