# Taller en línia: el qualificador avançat d'Aules al CEEDCV

> **Versió CEEDCV** (branca `claude/ceedcv`). Adaptació del taller *Qualificador avançat en les EOI* per al professorat del **Centre Específic d'Educació a Distància de la Comunitat Valenciana**. Els exemples són de tres ensenyaments del centre:
>
> - **Batxillerat** · *Informàtica I* (competències específiques i criteris d'avaluació).
> - **FP · CFGS Administració i Finances** · mòdul *Gestió de la documentació jurídica i empresarial* (resultats d'aprenentatge i criteris d'avaluació).
> - **ESPA** · *Àmbit cientificotecnològic*, mòdul IV (competències específiques i criteris del nivell II).

**Durada proposada:** 12 hores · **Format:** taller en línia (sessions síncrones de 2 hores per Teams + treball autònom a Aules)
**Plataforma:** Aules de la GVA, sabor *Educació a Distància*
**Públic:** professorat del CEEDCV que ja sap crear activitats qualificables, categories i agregacions al qualificador (nivell del *Qualificador bàsic*).

> ⚠ **Pendent de concretar:** dates, modalitat de reconeixement de la formació i distribució exacta d'hores. La portada i l'itinerari gràfic de la versió EOI (`captures/00-*.png`) no s'usen en esta versió: cal un disseny nou amb la identitat del CEEDCV.

## Objectius d'aprenentatge

En acabar el taller, les persones participants sabran:

1. **Analitzar críticament** un qualificador real i detectar-hi problemes pedagògics: organització per unitats o per tasques, mitjanes que penalitzen el progrés, compensació entre competències o resultats d'aprenentatge, notes que l'alumnat no sap interpretar.
2. **Organitzar el qualificador pels referents d'avaluació** de cada ensenyament: **competències específiques i criteris** (ESO, ESPA i Batxillerat) o **resultats d'aprenentatge i criteris** (FP).
3. **Triar i justificar un model de càlcul** (acumulatiu, evolutiu o de suficiència) i traduir-lo a una **fórmula** d'Aules amb una **nomenclatura d'IDs** coherent (`CE1`, `CA1_3`, `RA4_E`…).
4. **Avaluar diversos criteris amb una mateixa activitat** amb les eines de Moodle (rúbrica, resultats, ítems manuals, competències) i usar condicions: ponderar CE o RA, exigir mínims per RA, registrar el progrés i el lliurament.
5. **Llegir el qualificador com a docent**: reconéixer patrons d'alarma, especialment l'**abandó**, molt present en l'alumnat adult a distància.
6. **Decidir què es mostra i què s'amaga** a l'alumnat i documentar la lògica del càlcul a la programació i a la guia de la matèria o mòdul.

## Estructura del taller (12 h)

| Setmana | Moment | Durada | Contingut |
|---|---|---|---|
| 1 | **Sessió síncrona 1** · Repensar el qualificador | 2 h | Diagnòstic, conflicte cognitiu (la mitjana), marc d'avaluació per competències i per RA, anàlisi d'un qualificador mal dissenyat |
| 1 | Treball en línia 1 | ≈ 3 h | Analitzar el qualificador propi amb la plantilla d'anàlisi |
| 2 | **Sessió síncrona 2** · Automatització, anàlisi i fórmules | 2 h | Models de càlcul, IDs, qualificació per criteris, condicions, patrons, ocultació, casos pràctics |
| 2 | Treball en línia 2 | ≈ 3 h | Exercicis de fórmules i disseny del qualificador propi |
| 3 | **Sessió de tancament** | 2 h | Presentació dels qualificadors dissenyats *(pendent de desenvolupar)* |

## Els tres ensenyaments d'exemple

| Ensenyament | Referents d'avaluació | Al qualificador | Fitxa normativa |
|---|---|---|---|
| Batxillerat · Informàtica I | 4 competències específiques · 13 criteris | Categories `CE1`–`CE4`, ítems `CA1_1`… | [`normativa/informatica-1-batxillerat.md`](normativa/informatica-1-batxillerat.md) |
| FP · AFI · GDJE (0647) | 5 resultats d'aprenentatge · criteris a)–k) | Categories `RA1`–`RA5`, ítems `RA4_E`… | [`normativa/afi-gestio-documentacio-juridica.md`](normativa/afi-gestio-documentacio-juridica.md) |
| ESPA · ACT mòdul IV | 11 competències específiques · criteris del nivell II | Categories `CE1`–`CE11`, ítems `CA2_3`… | [`normativa/espa-act-nivell-2.md`](normativa/espa-act-nivell-2.md) |

## Contingut d'aquest repositori

| Fitxer | Per a què serveix |
|---|---|
| [`guio-formador.md`](guio-formador.md) | Pla minut a minut de les dues sessions, preparació, blocs, problemes habituals i annex de fórmules |
| [`text-formador.md`](text-formador.md) | Text per a dir, diapositiva per diapositiva, de les dues sessions |
| [`text-formador.html`](text-formador.html) | El mateix text en format web navegable |
| [`exercicis.md`](exercicis.md) | Activitats de les sessions, treball en línia i exercicis de fórmules amb solucions |
| [`casos-practics.md`](casos-practics.md) | Cinc casos pràctics del Bloc D amb alumnat d'Informàtica I, AFI i ESPA |
| [`fitxa-resum.md`](fitxa-resum.md) | Fitxa d'una pàgina per a repartir en acabar |
| [`normativa/`](normativa/) | Competències, resultats d'aprenentatge i criteris literals dels tres ensenyaments, amb la font |
| [`captures.md`](captures.md) | Llista de captures d'Aules: fetes i pendents |
| [`bibliografia.md`](bibliografia.md) | Dossier bibliogràfic sobre formació a distància (CEFIRE, 23/09/2025) |
| [`aula/`](aula/index.html) | **Materials HTML per a l'alumnat del taller**: portada, Sessió 1, Sessió 2, guia de fórmules, quadern de pràctiques, casos pràctics, treball en línia i fitxa resum |
| [`moodle/`](moodle/) | **ZIP per a importar el material de l'alumnat com a recurs Llibre de Moodle** (`llibre-qualificador-avancat-ceedcv.zip`, 39 capítols) i els HTML que el formen |
| `eines/genera-llibre-moodle.py` | Genera el ZIP del llibre a partir de `aula/src/*.md` |
| `eines/comprova-llibre-moodle.py` | Comprova el ZIP amb les regles de l'importador de Moodle |
| `eines/md2html.py` | Regenera `text-formador.html` a partir de `text-formador.md` |
| `eines/genera-aula.py` | Regenera `aula/*.html` a partir de `aula/src/*.md` (cal `pip install markdown`) |
| `eines/prova-formules/` | Executa les fórmules amb el motor de càlcul de Moodle (`formules.json` genèriques, `formules-ceedcv.json` d'esta versió) |

## Importar el material com a Llibre de Moodle

1. Al curs, **Afig una activitat o un recurs → Llibre**. Poseu-li un nom (p. ex. «El qualificador avançat d'Aules al CEEDCV») i deseu.
2. Dins del llibre, al menú d'**Administració del llibre**, trieu **Importa capítol**.
3. **Tipus:** «Cada fitxer HTML representa un capítol». Pugeu `moodle/llibre-qualificador-avancat-ceedcv.zip` i premeu **Importa**.

El llibre queda amb 9 capítols i 30 subcapítols (els noms de fitxer acaben en `_sub`). L'importador converteix els enllaços entre capítols i incorpora la imatge. Les pàgines no porten JavaScript ni fulls d'estil: usen l'aspecte del tema de Moodle. El **treball en línia** apareix com a llista de preguntes, perquè les plantilles interactives de `aula/` no funcionen dins d'un llibre: l'alumnat les respon en un document i les pugen a una tasca.

Per a regenerar-lo després de canviar `aula/src/`:

```bash
python3 eines/genera-llibre-moodle.py && python3 eines/comprova-llibre-moodle.py
```

> ⚠ El ZIP s'ha comprovat amb les regles de l'importador de Moodle 4.5 (títols, ordre, subcapítols, enllaços, imatges), però **no s'ha provat important-lo a l'Aules del CEEDCV**. Reviseu el llibre després d'importar-lo.

## Abans de començar: coses que cal fer i verificar

1. **Prepareu un curs de proves** a Aules EaD amb un qualificador «per unitats» per a la Sessió 1 i un altre organitzat per CE o RA per a la Sessió 2 (vegeu `guio-formador.md`, secció 2).
2. **Fórmules.** Totes les fórmules del material s'han executat amb el motor de Moodle 3.9, 4.1 i 4.5. Proveu-ne almenys una a la vostra instància d'Aules (`if(…;…;…)`, separador `;`).
3. **Normativa.** Cotejeu els textos de `normativa/` amb les fonts oficials abans d'usar-los en una programació: la matèria d'Informàtica I és la del Decret 103/2026 (DOGV de 02.07.2026), que substituïx PXSI a partir del curs 2026-2027; i el text del mòdul d'AFI prové d'una programació que reproduïx el RD 1584/2011.
4. **Pesos i mínims.** Els percentatges de les CE i els RA, i la regla de «cada RA ha d'arribar a 5», són **exemples didàctics**: el que val és el que fixe la programació del departament.
5. Feu les captures pendents de `captures.md`.

## Pròxims passos possibles

- Desenvolupar el guió de la **sessió de tancament**.
- Dissenyar la **portada** del taller amb la identitat del CEEDCV.
- Preparar un **curs plantilla** per ensenyament (Batxillerat, FP, ESPA) amb el qualificador muntat per a restaurar.
