# Activitats i exercicis

> Cada activitat diu **què fer**, **on** i **com sabeu que està bé**. Les fórmules estan escrites amb la sintaxi dels guions; per a escriure-les a Aules, vegeu l'Annex A de `guio-formador.md`.

---

# SESSIÓ 1 · Repensar el qualificador

## Activitat 1.1 · Qüestionari inicial (10 min)

**Objectiu:** fer-vos una imatge real de com useu ara el qualificador.

Respondre de manera intuïtiva, pensant en el que feu habitualment:
1. Com calculeu la nota final de l'alumnat? *(mitjana de tasques · mitjana ponderada · tenint en compte l'evolució · altres)*
2. Com teniu organitzat el qualificador? *(per tasques · per unitats · per competències · parcialment per competències)*
3. Useu fórmules? Useu ítems manuals? Per a què?

✅ **Comprovació:** heu enviat el formulari i podeu comparar la vostra resposta amb els resultats del grup.

---

## Activitat 1.2 · Detectar problemes en un qualificador real (20 min)

**Objectiu:** mirar un qualificador amb ulls pedagògics.

![Qualificador no competencial](captures/s1-01-qualificador-mal-dissenyat.png)

1. **Observeu** el qualificador 30 segons sense analitzar-lo.
2. **Individualment (5–7 min)**, identifiqueu 2 o 3 problemes amb aquestes preguntes:
   - Com està organitzat?
   - Què s'està avaluant realment?
   - Reflecteix competències o activitats?
   - Té en compte el progrés?
   - És clar per a l'alumnat?
3. **Poseu-los en comú.**

✅ **Comprovació:** heu trobat almenys tres dels cinc problemes: organització per unitats, fragmentació, mitjana, compensació de competències, no interpretable.

**Repte extra:** mireu l'agregació de cada unitat i la qualificació màxima dels totals. Hi ha coherència?

---

## Activitat 1.3 · Aprovaríeu aquest alumne? (5 min)

UD1: 6 · UD2: 5 · UD3: 7 · UD4: 7 · Examen final: 5 → **aprova**.
En detall: producció escrita bé, producció oral bé, comprensió escrita malament.

✅ **Comprovació:** sabeu explicar per què el sistema diu una cosa i la realitat una altra.

---

## Treball en línia 1 · Analitzar el vostre qualificador (setmana 1)

**Objectiu:** entendre el vostre qualificador, **no canviar-lo encara**.

1. Obriu **Qualificacions → Configuració del butlletí d'avaluació** d'un curs vostre.
2. Responeu per escrit (al fòrum o a la tasca del curs):
   - Com està organitzat (tasques, unitats, competències)?
   - Quina agregació usa cada categoria? Hi ha mitjanes?
   - Té en compte el progrés?
   - Es poden compensar competències?
   - Un alumne que mira l'*Informe d'usuari* entén què ha de millorar?
3. Anoteu **una decisió pedagògica** que hi haja implícita i que no hàgeu pres conscientment.

✅ **Comprovació:** teniu una anàlisi d'una pàgina que portareu a la Sessió 2.

---

# SESSIÓ 2 · Automatització, anàlisi i fórmules

## Activitat 2.1 · El vostre qualificador en una frase (xat, 3 min)

Escriviu, en una frase, com descriuríeu el vostre qualificador a algú que no el coneix (metàfora, queixa, orgull…).

## Activitat 2.2 · Quina nota té en Carles? (xat, 2 min)

PCTE_T0 = 0 · PCTE_T1 = 4 · PCTE_T2 = 6 · PCTE_T3 = 8. Quina nota li donaríeu en producció escrita, i **per què**? Doneu una lògica, no només una xifra.

## Activitat 2.3 · Quin model triaríeu? (xat, 4 min)

Pensant en un curs real: **acumulatiu**, **evolutiu** o **de suficiència**? Escriviu la tria i el motiu en una frase.

## Activitat 2.4 · Un criteri real en llengua natural (xat, 3 min)

Escriviu un criteri del vostre sistema (o que voldríeu tindre), p. ex. «si no supera el 5 en comprensió oral, no aprova».

✅ **Comprovació:** sabeu si és un criteri de **compensació** o de **requisit mínim**.

## Activitat 2.5 · Quin patró veieu més? (xat, 2 min)

«El patró que més vegades he vist és el ___ (estable sense millora / descens i abandó / descompensat), sobretot en…»

## Activitat 2.6 · Cinc casos pràctics (14 min)

Treballeu els casos de [`casos-practics.md`](casos-practics.md): 60–90 s de lectura inicial al xat per cas, i després la lectura pedagògica conjunta.

---

## Exercicis de fórmules (per a casa, amb solucions)

### Exercici 1 · La millor de tres
Calculeu la nota d'una competència com la millor de tres tasques. IDs: `PCTE_T1`, `PCTE_T2`, `PCTE_T3`.
*Pista:* `MAX()` retorna el valor més alt.

### Exercici 2 · Requisit mínim
La nota de PCTE si és ≥ 5, i 0 si és inferior.
*Extensió:* la versió suavitzada, que divideix la nota entre 2.

### Exercici 3 · Comprensió ponderada
La nota de comprensió combina CTO (70 %) i CTE (30 %).
*Pista:* multipliqueu cada ítem pel seu pes decimal; la suma dels pesos ha de ser 1.

### Exercici 4 · Ampliació: progrés normalitzat
Calculeu el progrés en PCTE com a percentatge del recorregut possible entre la primera tasca i la final (sobre 10).

---

## Treball en línia 2 · Dissenyar el vostre qualificador (setmana 2)

**Objectiu:** tindre un qualificador competencial, coherent i explicable, per a presentar a la sessió de tancament.

1. **Nomenclatura en paper**, abans de crear res: llista d'IDs (`CTO_T1`, `PCTE_FINAL`…).
2. Creeu les **categories** per competència (CTO, CTE, PCTO, PCTE, MED i, si escau, EC).
3. Assigneu el **Número ID** a cada ítem.
4. Trieu el **model de càlcul** d'almenys **una** categoria (comenceu per la que més dubtes us genera) i escriviu la fórmula.
5. Decidiu **què amagueu** a l'alumnat.
6. Redacteu el **paràgraf per a la guia docent** que explica la lògica en llengua natural.

✅ **Comprovació:**
- La fórmula no dona error a l'*Informe de l'avaluador* amb un estudiant de prova.
- Sabeu explicar en un paràgraf, sense fórmules, què fa.
- L'*Informe d'usuari* (amb *Canvia rol a… → Estudiant*) mostra les competències i no les columnes intermèdies.

---

## Solucions

1. `=MAX([[PCTE_T1]],[[PCTE_T2]],[[PCTE_T3]])`
2. `=IF([[PCTE]]>=5, [[PCTE]], 0)` · suau: `=IF([[PCTE]]>=5, [[PCTE]], [[PCTE]]/2)`
3. `=[[CTO]]*0.7 + [[CTE]]*0.3` — reflecteix que, en aquest nivell, es considera més important la comprensió oral.
4. `=IF(AND([[PCTE_T1]]>0, [[PCTE_FINAL]]>0), ROUND(([[PCTE_FINAL]]-[[PCTE_T1]])/(10-[[PCTE_T1]])*10, 1), 0)` — de 3 a 7 → 5,7; de 7 a 8 → 3,3.

Versions per a Aules: Annex A de `guio-formador.md`.

## Autoavaluació final (opcional)

1. Per què la mitjana de 2, 4 i 8 no reflecteix el nivell actual?
2. Quines són les unitats d'avaluació del model competencial?
3. Què vol dir «automatitzar» el qualificador?
4. Què s'ha de fer **abans** d'escriure qualsevol fórmula?
5. Si amague un ítem intermedi, la fórmula que el fa servir continua funcionant?

**Respostes:** 1) Dona el mateix pes als errors inicials que a l'evidència final: mesura el passat. 2) CTO, CTE, PCTO, PCTE i mediació. 3) Prendre una decisió pedagògica una vegada i escriure-la com una regla que s'aplica igual a tot l'alumnat. 4) Assignar el Número ID a tots els ítems referenciats (i dissenyar la nomenclatura). 5) Sí: amagar només afecta la visibilitat per a l'alumnat.
