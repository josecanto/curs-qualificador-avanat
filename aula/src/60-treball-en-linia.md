---
fitxer: treball-en-linia.html
nav: Treball en línia
kicker: Treball autònom · setmanes 1 i 2
titol: Treball en línia
lead: Dues tasques entre sessions: analitzar el vostre qualificador i dissenyar-ne un de competencial. Podeu omplir les plantilles ací mateix i descarregar o imprimir les respostes.
descripcio: Plantilles per a analitzar el vostre qualificador i dissenyar-ne un de competencial, per a omplir i entregar.
---

## Com funcionen les plantilles

- Escriviu directament als requadres. L'esborrany es guarda **només en este navegador i en este ordinador**.
- En acabar, premeu **Descarrega les respostes** (fitxer de text) o **Imprimeix o desa en PDF**, i pugeu el fitxer a la tasca corresponent del curs a Aules.

> ⚠ Si navegueu en mode privat o esborreu les dades del navegador, l'esborrany es perd. Descarregueu les respostes abans de tancar.

## Treball en línia 1 · Analitzar el vostre qualificador

**Objectiu:** entendre el vostre qualificador, **sense canviar-lo encara**. Es tracta de mirar-lo amb les ulleres de la Sessió 1.

**On:** en un curs real vostre, **Qualificacions → Configuració del butlletí d'avaluació** i, amb *Canvia rol a… → Estudiant*, l'**Informe d'usuari**.

<form data-save="treball-en-linia-1" onsubmit="return false">

<div data-q="Curs analitzat">
<label class="q" for="t1-curs">Quin curs heu analitzat? (idioma, nivell, modalitat)</label>
<textarea id="t1-curs" rows="2"></textarea>
</div>

<div data-q="1. Organització">
<p class="q"><b>1. Com està organitzat el qualificador?</b></p>
<div class="opts">
<label><input type="checkbox" name="t1-org" value="Per tasques"> Per tasques</label>
<label><input type="checkbox" name="t1-org" value="Per temes o UT"> Per temes o UT</label>
<label><input type="checkbox" name="t1-org" value="Per CE o RA"> Per CE o RA</label>
<label><input type="checkbox" name="t1-org" value="Mixt"> Mixt</label>
</div>
<textarea id="t1-org-txt" aria-label="Descripció de l'organització" placeholder="Descriviu les categories que té i què hi ha dins de cadascuna."></textarea>
</div>

<div data-q="Criteris de la programació">
<label class="q" for="t1-crit">Els criteris d'avaluació de la vostra programació apareixen al qualificador? On?</label>
<textarea id="t1-crit"></textarea>
</div>

<div data-q="2. Càlcul">
<label class="q" for="t1-calc">2. Com es calcula la nota? Quina agregació usa cada categoria? Hi ha mitjanes, pesos, fórmules?</label>
<textarea id="t1-calc"></textarea>
</div>

<div data-q="3. Progrés">
<label class="q" for="t1-prog">3. Té en compte el progrés? Què passaria amb un alumne que fa 4 · 6 · 8 en les evidències d'una mateixa CE o RA?</label>
<textarea id="t1-prog"></textarea>
</div>

<div data-q="4. Compensació">
<label class="q" for="t1-comp">4. Es poden compensar competències o RA? Un alumne amb una CE o un RA a 3 podria aprovar? Ho permet la vostra programació?</label>
<textarea id="t1-comp"></textarea>
</div>

<div data-q="5. Llegibilitat per a l'alumnat">
<label class="q" for="t1-alum">5. Mirant l'Informe d'usuari: un alumne entén què s'avalua, com es calcula la nota i què ha de millorar?</label>
<textarea id="t1-alum"></textarea>
</div>

<div data-q="6. Una decisió implícita">
<label class="q" for="t1-dec">6. Quina decisió pedagògica hi ha implícita en el vostre qualificador que no hàgeu pres conscientment?</label>
<textarea id="t1-dec"></textarea>
</div>

<div data-q="7. Què canviaríeu primer">
<label class="q" for="t1-canvi">7. Si només poguéreu canviar una cosa, quina seria i per què?</label>
<textarea id="t1-canvi"></textarea>
</div>

<p class="noprint"><button type="button" class="btn primary" data-download>Descarrega les respostes</button> <button type="button" class="btn" data-clear>Esborra-ho tot</button> <span class="saved" aria-live="polite"></span></p>
</form>

> ✋ **Entrega:** pugeu les respostes a la tasca «Treball en línia 1» abans de la Sessió 2. En parlarem a l'obertura.

## Treball en línia 2 · Dissenyar el vostre qualificador

**Objectiu:** tindre un qualificador competencial **coherent i explicable** per a presentar a la sessió de tancament. No cal que siga perfecte ni sofisticat.

### Passos

1. **Dissenyeu la nomenclatura d'IDs en paper**, abans de crear res.
2. Creeu les **categories per competència específica o per resultat d'aprenentatge** (`CE1`… o `RA1`…), seguint la vostra programació.
3. Assigneu el **Número ID** a cada ítem.
4. Decidiu **com avaluareu diversos criteris amb una mateixa activitat** (rúbrica, resultats, ítems manuals o activitats separades), trieu el **model de càlcul** d'almenys una categoria (comenceu per la que més dubtes vos genera) i escriviu la fórmula.
5. Decidiu **què amagueu** a l'alumnat.
6. Redacteu el **paràgraf per a la guia docent** que explica la lògica en llengua natural.

<form data-save="treball-en-linia-2" onsubmit="return false">

<div data-q="Curs i nivell">
<label class="q" for="t2-curs">Curs per al qual dissenyeu el qualificador</label>
<textarea id="t2-curs" rows="2"></textarea>
</div>

<div data-q="1. Categories i IDs">
<label class="q" for="t2-ids">1. Categories i Números ID dels ítems (p. ex. «CE3: CA3_1, CA3_2, CA3_3, CE3_P1, CE3_PFINAL» o «RA4: RA4_A… RA4_H, RA4_T1»)</label>
<textarea id="t2-ids" rows="6"></textarea>
</div>

<div data-q="2. Model de càlcul">
<p class="q"><b>2. Model de càlcul de la categoria que heu triat</b></p>
<div class="opts">
<label><input type="radio" name="t2-model" value="Acumulatiu"> Acumulatiu</label>
<label><input type="radio" name="t2-model" value="Evolutiu"> Evolutiu</label>
<label><input type="radio" name="t2-model" value="Suficiència"> Suficiència</label>
<label><input type="radio" name="t2-model" value="Altre"> Altre</label>
</div>
<textarea id="t2-model-txt" aria-label="Justificació del model" placeholder="Per què este model? Quina concepció de l'avaluació reflecteix?"></textarea>
</div>

<div data-q="3. La decisió en llengua natural">
<label class="q" for="t2-natural">3. La decisió en llengua natural (abans de la fórmula)</label>
<textarea id="t2-natural"></textarea>
</div>

<div data-q="4. Eina de Moodle per a avaluar diversos criteris">
<p class="q"><b>4. Com avaluareu diversos criteris amb una mateixa activitat?</b></p>
<div class="opts">
<label><input type="checkbox" name="t2-eina" value="Rúbrica"> Rúbrica</label>
<label><input type="checkbox" name="t2-eina" value="Resultats"> Resultats</label>
<label><input type="checkbox" name="t2-eina" value="Ítems manuals"> Ítems manuals</label>
<label><input type="checkbox" name="t2-eina" value="Activitats separades"> Activitats separades</label>
</div>
<textarea id="t2-eina-txt" aria-label="Justificació de l'eina" placeholder="Quina activitat? Quins criteris? Com arriba cada criteri al qualificador?"></textarea>
</div>

<div data-q="5. La fórmula">
<label class="q" for="t2-formula">5. La fórmula tal com l'heu escrita a Aules</label>
<textarea id="t2-formula" rows="3" placeholder="=if(...;...;...)"></textarea>
</div>

<div data-q="6. Comprovació">
<label class="q" for="t2-prova">6. Comprovació amb un estudiant de prova: quines notes heu posat i quin resultat ha donat?</label>
<textarea id="t2-prova"></textarea>
</div>

<div data-q="7. Visibilitat">
<label class="q" for="t2-visib">7. Què mostreu i què amagueu a l'alumnat?</label>
<textarea id="t2-visib"></textarea>
</div>

<div data-q="8. Paràgraf per a la guia docent">
<label class="q" for="t2-guia">8. Paràgraf per a la guia docent, sense fórmules</label>
<textarea id="t2-guia" rows="5" placeholder="Exemple: La nota del mòdul és la mitjana ponderada dels cinc resultats d'aprenentatge. Per a aprovar-lo cal superar-los tots, perquè cadascun és una capacitat professional del títol."></textarea>
</div>

<p class="noprint"><button type="button" class="btn primary" data-download>Descarrega les respostes</button> <button type="button" class="btn" data-clear>Esborra-ho tot</button> <span class="saved" aria-live="polite"></span></p>
</form>

### Abans d'entregar, comproveu que…

- la fórmula no dona error a l'**Informe de l'avaluador**;
- sabeu explicar en un paràgraf, sense fórmules, què fa;
- l'**Informe d'usuari** (amb *Canvia rol a… → Estudiant*) mostra les CE o els RA i no les columnes intermèdies.

> ✋ **Entrega i presentació:** pugeu les respostes a la tasca «Treball en línia 2» i prepareu una presentació de 3–4 minuts per a la sessió de tancament.
