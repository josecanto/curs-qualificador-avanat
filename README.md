# Taller en línia: el qualificador avançat d'Aules a les EOI

![Portada del taller](captures/00-portada-taller.png)

**Durada:** 12 hores · **Format:** taller en línia (sessions síncrones de 2 hores per Teams + treball autònom a Aules)
**Dates:** del 15 al 26 d'abril (curs 2025-2026) · **Organitza:** CEFIRE de Llengües i Internacionalització
**Plataforma:** Aules de la GVA, sabor *Educació a Distància*
**Públic:** professorat d'EOI a distància que ja ha fet el mòdul **6 · Qualificador bàsic** (sap crear activitats, configurar-ne la qualificació, crear categories i triar l'agregació).

Aquest taller és el **mòdul 11** de l'itinerari formatiu per al professorat d'EOI a distància.

![Itinerari formatiu per al professorat d'EOI a distància](captures/00-itinerari-formatiu.png)

## Objectius d'aprenentatge

En acabar el taller, les persones participants sabran:

1. **Analitzar críticament** un qualificador real i detectar-hi els problemes pedagògics (organització per unitats, mitjanes, compensació de competències, poca llegibilitat per a l'alumnat).
2. **Organitzar el qualificador per competències** (CTO, CTE, PCTO, PCTE, Mediació) en lloc de per tasques o unitats.
3. **Triar i justificar un model de càlcul** (acumulatiu, evolutiu o de suficiència) i traduir-lo a una **fórmula** d'Aules amb una **nomenclatura d'IDs** coherent.
4. **Usar ítems manuals i condicions avançades**: descompondre rúbriques, registrar el progrés, compensació amb llindar i requisits mínims.
5. **Llegir el qualificador com a docent**: reconéixer patrons d'alarma (estabilitat sense millora, descens i abandó, descompensació) i decidir-ne la intervenció.
6. **Decidir què es mostra i què s'amaga** a l'alumnat (ocultació estratègica) i documentar la lògica del càlcul a la guia docent.

## Estructura del taller (12 h)

| Setmana | Moment | Durada | Contingut |
|---|---|---|---|
| 1 | **Sessió síncrona 1** · Repensar el qualificador | 2 h | Diagnòstic, conflicte cognitiu (la mitjana), marc competencial, anàlisi d'un qualificador mal dissenyat |
| 1 | Treball en línia 1 | ≈ 3 h | Analitzar el qualificador propi amb la plantilla d'anàlisi |
| 2 | **Sessió síncrona 2** · Automatització, anàlisi i fórmules | 2 h | Models de càlcul, IDs, ítems manuals, condicions, patrons, ocultació, casos pràctics |
| 2 | Treball en línia 2 | ≈ 3 h | Exercicis de fórmules i disseny del qualificador competencial propi |
| 3 | **Sessió de tancament** | 2 h | Presentació dels qualificadors dissenyats *(pendent de desenvolupar)* |

> ⚠ La distribució d'hores del treball en línia i la data de cada sessió no apareixen als materials originals: **cal confirmar-les** amb la fitxa oficial del CEFIRE.

## Contingut d'aquest repositori

| Fitxer | Per a què serveix |
|---|---|
| [`guio-formador.md`](guio-formador.md) | Pla minut a minut de les dues sessions, preparació, blocs i problemes habituals |
| [`text-formador.md`](text-formador.md) | Text per a dir, diapositiva per diapositiva, de les dues sessions |
| [`text-formador.html`](text-formador.html) | El mateix text en format web navegable (índex lateral, mode «només text parlat», llistes de comprovació) |
| [`exercicis.md`](exercicis.md) | Activitats de les sessions, treball en línia i exercicis de fórmules amb solucions |
| [`casos-practics.md`](casos-practics.md) | Els cinc casos pràctics elaborats del Bloc D (anàlisi longitudinal i fórmules) |
| [`captures.md`](captures.md) | Llista de captures d'Aules: fetes i pendents, amb ruta i què destacar |
| [`fitxa-resum.md`](fitxa-resum.md) | Fitxa d'una pàgina per a repartir en acabar (fórmules, IDs, patrons) |
| [`bibliografia.md`](bibliografia.md) | Dossier bibliogràfic «Formació a distància del professorat d'idiomes» (CEFIRE, 23/09/2025) |
| `captures/` | Imatges del taller (noms fixats a `captures.md`) |
| [`aula/`](aula/index.html) | **Materials HTML per a l'alumnat**: portada, Sessió 1, Sessió 2, guia de fórmules, quadern de pràctiques, casos pràctics, treball en línia (plantilles per a omplir) i fitxa resum. Cada pàgina és autònoma i es pot pujar a Aules |
| `eines/md2html.py` | Regenera `text-formador.html` a partir de `text-formador.md` |
| `eines/genera-aula.py` | Regenera `aula/*.html` a partir de `aula/src/*.md` (cal `pip install markdown`) |
| `eines/prova-formules/` | Executa les fórmules de l'Annex A amb el motor de càlcul de Moodle i valors de prova |

## Abans de començar: coses que cal fer i verificar

1. **Prepara un curs de proves** a Aules EaD amb el qualificador «mal dissenyat» de la Sessió 1 i una còpia de seguretat per a restaurar-lo (vegeu `guio-formador.md`, secció 2).
2. **Fórmules per a Aules.** Els guions escriuen les fórmules com en un full de càlcul (`IF`, `AND`, `ISBLANK`, comes), i això no funciona tal qual al qualificador de Moodle. L'**Annex A de `guio-formador.md`** dona cada fórmula en sintaxi d'Aules (separador `;`, coma decimal), amb `if(…;…;…)` i `and(…)` per a les condicions. Totes s'han executat amb el motor real de Moodle 3.9, 4.1 i 4.5 (`eines/prova-formules/`). Proveu-ne almenys una a la vostra instància d'Aules.
3. **Fes les captures pendents** seguint `captures.md` i marca-les amb ✅.
4. Contrasta els noms de menús amb la terminologia d'Aules EaD fixada al curs bàsic: *Configuració del butlletí d'avaluació*, *Informe de l'avaluador*, *Informe d'usuari*, *Afig*, *Mode d'edició*.

## Pròxims passos possibles

- Desenvolupar el guió de la **sessió de tancament** (presentació i coavaluació dels qualificadors).
- Convertir el guió en **diapositives** amb les captures incrustades.
- Preparar la **plantilla d'anàlisi** del treball en línia 1 com a qüestionari o tasca d'Aules.
- Fer un **curs plantilla** a Aules amb el qualificador competencial complet per a restaurar.
