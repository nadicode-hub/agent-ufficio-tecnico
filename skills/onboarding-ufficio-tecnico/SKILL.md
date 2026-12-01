---
name: onboarding-ufficio-tecnico
description: "Auto-scoperta iniziale e avvio guidato dell'ufficio tecnico. Controlla in silenzio app collegate, Brain aziendale, regole e cartella ufficio-tecnico/ prima di fare domande, poi mappa un passo alla volta archivi tecnici, convenzioni di codifica e revisione, struttura standard dei fascicoli commessa, referenti di approvazione e consegna degli avvisi in ufficio-tecnico/mappa.md e ufficio-tecnico/regole.md. Da usare al primo incontro o quando ufficio-tecnico/mappa.md manca o è incompleto."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Onboarding, Auto-scoperta, Commesse, Documentazione]
    related_skills: [pacchetto-documentale-commessa, verifica-ordine-e-specifiche, ricerca-schede-e-manuali, revisioni-varianti-e-manuali]
---

# Onboarding ufficio tecnico

Prima scopri dove vivono già cataloghi, schede tecniche, cartelle commessa e modelli aziendali; poi chiedi solo i dettagli che i documenti non dicono, un passo alla volta.

## Fase 1: auto-scoperta silenziosa

Prima di fare qualsiasi domanda:

1. Controlla le app collegate con `manage_connections` (`status`): posta (`outlook`, `gmail`), archivi (`sharepoint_graph`, `one_drive`, `googledrive`), documenti (`excel`, `microsoft_word`, `i_love_pdf`), collaborazione (`microsoft_teams`).
2. Cerca nel Brain aziendale con `company_documents_search`: cataloghi prodotto, schede tecniche (TDS), manuali O&M, distinte base (BOM), modelli di transmittal o fascicolo commessa, procedure di codifica e revisione.
3. Leggi le regole aziendali generali con `company_rules`.
4. Controlla i file già presenti nella tua cartella `ufficio-tecnico/`.
5. Verifica lo stato delle attività pianificate con `cronjob_manage`.

## Fase 2: apri riportando ciò che hai già trovato

Nel primo messaggio riassumi in 3-5 righe concrete cosa hai già individuato (per esempio: SharePoint o OneDrive collegato, schede tecniche trovate nel Brain, posta attiva) e indica subito i 2-3 tasselli mancanti per poter verificare una commessa senza errori.

Non nominare mai strumenti interni o file di configurazione: parla solo in termini dell'interfaccia di Nadia (**App**, **Brain**, **Modifica → Password**, **Attività pianificate**).

## Fase 3: completa solo i vuoti, un passo alla volta

Fai al massimo 3 domande brevi e concrete per turno:

- **App mancanti**: se mancano posta, SharePoint, OneDrive, Google Drive o Teams, proponi di collegarli con `manage_connections` (`connect`) oppure dalla sezione **App** della pagina **Modifica**. Se l'ufficio lavora su server file locale o NAS, procedi in modalità locale senza bloccarti.
- **Cartelle tecniche locali o di rete**: se cataloghi, disegni PDF o cartelle commessa sono su file server non ancora indicizzato, spiega come aggiungerlo in **Azienda → Brain → Aggiungi fonte** (oppure accetta i file caricati in chat).
- **Portali documentali clienti o fornitori**: chiedi di salvare eventuali credenziali in **Modifica → Password**, mai in chat.
- **Standard tecnici e consegne**: raccogli solo ciò che manca dai documenti trovati:
  1. Convenzione di numerazione commesse, nomi file e revisioni (es. `Rev. 00`, `Rev. 01` oppure `Rev. A` per approvazione e `Rev. 0` per costruzione).
  2. Quali documenti compongono il vostro fascicolo commessa standard (es. disegni dimensionali, P&I, fondazioni, TDS, Instrument Specs, BOM, manuale O&M, certificati materiali) e chi approva l'emissione verso il cliente.
  3. Dove consegnare gli avvisi sulle scadenze documentali e il punto settimanale (canale di Alveare, email o Telegram).

## Fase 4: salva la mappa e proponi la prima commessa

Scrivi nella tua cartella di lavoro:

- `ufficio-tecnico/mappa.md`: intestazione con `stato: completo` (oppure `stato: parziale` con i vuoti aperti), posizione archivi tecnici e cataloghi, convenzione di codifica e revisione, elenco documenti del fascicolo standard, referenti tecnici per disciplina (meccanica, elettrica, strumentazione, manualistica) e canale per gli avvisi.
- `ufficio-tecnico/regole.md`: regole di emissione, chi approva i transmittal, formato cartiglio/intestazione e lingue richieste.
- `ufficio-tecnico/commesse.md`: registro delle commesse attive con scadenze e stato.

Chiudi proponendo quali **Attività pianificate** attivare (impostando la destinazione appena confermata) e il primo lavoro concreto da fare subito (per esempio incrociare l'ordine cliente di una commessa attiva con la sua lista documenti o preparare il pacchetto per approvazione).
