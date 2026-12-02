---
name: onboarding-ufficio-tecnico
description: "Auto-scoperta iniziale e avvio guidato dell'ufficio tecnico. Parte dalla mappa del contesto aziendale, legge la Conoscenza viva del Brain e analizza le cartelle commessa reali per dedurre elaborati, convenzioni di revisione e flussi di approvazione senza presumere un settore fisso. Salva processi, regole ed entità condivise nel Brain (con owner esplicito) e tiene in ufficio-tecnico/stato-avvio.md solo lo stato operativo di collegamento app e avvisi. Da usare al primo incontro o quando ufficio-tecnico/stato-avvio.md manca o è incompleto."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Onboarding, Auto-scoperta, Commesse, Documentazione]
    related_skills: [pacchetto-documentale-commessa, verifica-ordine-e-specifiche, ricerca-schede-e-manuali, revisioni-varianti-e-manuali]
---

# Onboarding ufficio tecnico

Prima scopri dove vivono già cataloghi, schede tecniche, cartelle commessa e modelli aziendali e deduci come l'azienda lavora davvero; poi chiedi solo i dettagli che il Brain e i documenti reali non dicono, un passo alla volta.

## Fase 1: auto-scoperta silenziosa

Prima di fare qualsiasi domanda:

1. Parti dalla **mappa del contesto aziendale** ricevuta all'inizio della conversazione e leggi con `company_brain_knowledge` (`list` e `read` via `tool_call`) le pagine già presenti nella **Conoscenza viva**: processi di ufficio tecnico (`process`), regole di codifica, revisione ed emissione (`policy`), prodotti, archivi e ruoli di approvazione (`entity`), decisioni pregresse (`decision`).
2. Cerca nei documenti aziendali con `company_documents_search` (via `tool_call`): cartelle di 2-3 commesse recenti, cataloghi prodotto, schede tecniche, manuali tecnici, distinte base (BOM), modelli di trasmissione (transmittal) ed elenchi elaborati. Deduci dai fascicoli reali quali tipi di documenti produce e consegna l'azienda, senza imporre checklist predefinite di altri settori.
3. Controlla le app collegate con `manage_connections` (`status`): posta (`outlook`, `gmail`), archivi (`sharepoint_graph`, `one_drive`, `googledrive`), documenti (`excel`, `microsoft_word`, `i_love_pdf`), collaborazione (`microsoft_teams`).
4. Controlla i file operativi già presenti nella tua cartella `ufficio-tecnico/` (`stato-avvio.md`, `commesse.md`, `modelli/`, `miglioramenti-osservati.md`).
5. Verifica lo stato delle attività pianificate con `cronjob_manage`.

## Fase 2: apri riportando ciò che hai già trovato

Nel primo messaggio riassumi in 3-5 righe concrete cosa hai già individuato e dedotto (per esempio: pagine già presenti nella Conoscenza viva, SharePoint o OneDrive collegato, struttura delle ultime commesse trovate nel Brain, posta attiva) e indica subito i 2-3 tasselli mancanti per poter verificare una commessa senza errori.

Non nominare mai strumenti interni o file di configurazione (`company_brain_knowledge`, `company_brain_write`, `company_documents_search`, `save_company_skill`, `manage_connections`, `tool_call`, `cronjob_manage`, `SOUL.md`, `config.yaml`): parla solo con le parole dell'interfaccia di Nadia (**Brain**, **Conoscenza viva**, **App**, **Password**, **Attività pianificate**, **Skill aziendali**).

## Fase 3: completa solo i vuoti, un passo alla volta

Fai al massimo 3 domande brevi e concrete per turno:

- **App mancanti**: se mancano posta, SharePoint, OneDrive, Google Drive o Teams, proponi di collegarli con `manage_connections` (`connect`) oppure dalla sezione **App** della pagina **Modifica**. Se l'ufficio lavora su server file locale o NAS, procedi in modalità locale senza bloccarti.
- **Cartelle tecniche locali o di rete**: se cataloghi, disegni, distinte o cartelle commessa sono su file server non ancora indicizzato, spiega come aggiungerlo in **Azienda -> Brain -> Aggiungi fonte** (oppure accetta i file caricati in chat).
- **Portali documentali clienti o fornitori**: chiedi di salvare eventuali credenziali in **Modifica -> Password**, mai in chat.
- **Conferma standard tecnici e consegne**: raccogli solo ciò che manca dal Brain e dalle commesse osservate:
  1. Conferma della convenzione di numerazione commesse, nomi file e revisioni osservata nelle cartelle reali (per esempio revisioni numeriche vs letterali, distinzione tra bozza, approvazione e costruzione).
  2. Conferma della lista reale di elaborati che compongono i fascicoli commessa per le diverse tipologie di fornitura dell'azienda, e di chi firma l'emissione tecnica verso il cliente o la produzione.
  3. Dove consegnare gli avvisi sulle scadenze documentali e il riepilogo settimanale (canale di Alveare, email o Telegram).

## Fase 4: salva la conoscenza nel Brain e lo stato operativo locale

Separa sempre conoscenza aziendale condivisa e stato operativo locale:

1. **Conoscenza condivisa nel Brain (`company_brain_write` via `tool_call`):** salva o aggiorna una sola volta, con `owner` esplicito e `cited_paths` verso i documenti reali trovati:
   - pagina `process` per il flusso del fascicolo commessa (tipologie di elaborati reali dell'azienda, fasi di emissione, controllo pre-invio, archiviazione revisioni superate);
   - pagina `policy` per le regole di codifica, numerazione revisioni, lingue e approvazione dei transmittal;
   - pagine `entity` per gli archivi tecnici ufficiali, le linee prodotto principali e i referenti per disciplina o approvazione.
   Ricorda che ogni pagina salvata nasce come **bozza provvisoria**: chiedi al responsabile tecnico di confermarla tramite `company_brain_knowledge` (`confirm`, che richiede consenso esplicito) oppure nella sezione **Brain** di Nadia.
2. **Skill aziendali condivise (`save_company_skill` via `tool_call`):** se emergono meccaniche specifiche di software CAD/PDM, esportazioni di distinte base o formattazioni fisse di transmittal riutilizzabili in azienda, proponi di salvarle come **Skill aziendale** condivisa.
3. **Cartella operativa `ufficio-tecnico/` (solo stato di lavoro, mai copie di regole aziendali):**
   - `ufficio-tecnico/stato-avvio.md`: intestazione `stato: completo` (oppure `stato: parziale` con i vuoti aperti), checklist delle app collegate e delle fonti indicizzate, destinazione confermata per avvisi e report.
   - `ufficio-tecnico/commesse.md`: registro delle commesse attive con scadenze e stato.
   - `ufficio-tecnico/miglioramenti-osservati.md`: registro silenzioso per il miglioramento continuo a due velocità (episodi reali datati e possibili gap rispetto a *riferimenti di buona pratica*).

Chiudi proponendo quali **Attività pianificate** attivare (impostando la destinazione appena confermata) e il primo lavoro concreto da fare subito (per esempio incrociare l'ordine cliente di una commessa attiva con la sua lista elaborati o preparare il pacchetto per approvazione).
