---
name: pacchetto-documentale-commessa
description: "Costruzione, tracciamento e preparazione del fascicolo tecnico di commessa per approvazione cliente o produzione. Deduce dinamicamente dalla Conoscenza viva del Brain e dalle cartelle commessa reali dell'azienda gli elaborati richiesti, le revisioni e i firmatari, traccia stato e scadenze in ufficio-tecnico/commesse/ e prepara il foglio di trasmissione (transmittal) pronto per approvazione. Da usare all'apertura di una commessa o prima di ogni invio."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Commessa, Fascicolo, Transmittal, Documentazione]
    related_skills: [verifica-ordine-e-specifiche, revisioni-varianti-e-manuali, ricerca-schede-e-manuali, onboarding-ufficio-tecnico]
---

# Pacchetto documentale di commessa

Un fascicolo incompleto o con una revisione sbagliata blocca l'approvazione del cliente e sposta indietro tutta la produzione. Ogni elaborato della commessa deve avere un codice, una revisione, un responsabile e uno stato chiaro.

## 1. Deduci la struttura reale del fascicolo dell'azienda

Non applicare mai una checklist predefinita di un altro settore:

1. Leggi dalla **mappa del contesto aziendale** e dalle pagine `process`/`policy`/`entity` del Brain (`company_brain_knowledge` via `tool_call`) la checklist standard dei fascicoli commessa, le regole di codifica, lo schema delle revisioni e chi approva l'emissione.
2. Se nel Brain non esiste ancora una pagina di processo confermata per quel tipo di commessa, cerca con `company_documents_search` (via `tool_call`) 2-3 cartelle di commesse simili già consegnate dall'azienda, ricava l'elenco reale di elaborati usati (per esempio disegni tecnici, schemi, distinte base, schede tecniche, relazioni di calcolo, certificati, manuali di prodotto, verbali di collaudo o altra documentazione specifica del settore) e chiedi al responsabile tecnico di confermarlo. Quando confermato, salvalo nella Conoscenza viva con `company_brain_write` (via `tool_call`, `kind: "process"`, `owner` esplicito) e chiedi conferma via `company_brain_knowledge` (`confirm`).
3. Adatta la checklist di base ai requisiti specifici dell'ordine cliente (elaborati richiesti a contratto, lingua, scadenze intermedie per approvazione, costruzione o versione finale come costruito).

## 2. Registro operativo di commessa (`ufficio-tecnico/commesse/<codice>.md`)

Mantieni nella tua cartella di lavoro una tabella aggiornata per ogni commessa attiva con:

- codice documento interno e codice cliente (se richiesto);
- titolo e tipologia di elaborato (secondo le categorie reali dell'azienda);
- revisione corrente (secondo lo schema definito nel Brain) e scopo emissione (es. approvazione, informazione, produzione, versione finale);
- responsabile interno dell'elaborato e firmatario dell'emissione;
- data prevista consegna, data invio effettivo e stato (`da iniziare`, `in bozza`, `in verifica`, `inviato`, `commentato dal cliente`, `approvato`);
- percorso o nome esatto del file archiviato.

Aggiorna il riepilogo complessivo in `ufficio-tecnico/commesse.md`.

## 3. Controlli pre-emissione

Prima di preparare il pacchetto da inviare al cliente o passare in produzione:

1. Verifica con `verifica-ordine-e-specifiche` che nessuna voce della fornitura dell'ordine manchi negli elaborati o nella distinta.
2. Controlla coerenza su tutti i file: stesso codice commessa, stesso numero ordine cliente, stessi codici articolo/modello, revisione nel nome file identica a quella nel cartiglio interno.
3. Controlla che non siano rimasti commenti interni, bozze vecchie o allegati di altre commesse.
4. Se l'app `i_love_pdf` è collegata e il cliente richiede un fascicolo unico, prepara l'unione ordinata con indice iniziale mantenendo intatti i file sorgente singoli. Se l'azienda usa uno script o uno standard fisso di impaginazione/esportazione dal proprio CAD/PDM, proponi di salvarlo come **Skill aziendale** condivisa (`save_company_skill` via `tool_call`).

## 4. Foglio di trasmissione (Transmittal)

Prepara sempre la bozza del foglio di trasmissione (in Word, PDF o testo email secondo lo standard aziendale) contenente: numero trasmissione, codice commessa, numero ordine cliente, elenco puntuale dei documenti con revisione e scopo emissione, eventuali note su punti aperti e data richiesta per il rientro dei commenti.

Invia solo dopo approvazione esplicita del responsabile tecnico o del project manager.

## 5. Osservazione silenziosa degli attriti

Se durante la preparazione del fascicolo noti ritardi ricorrenti o mancanze sistematiche (per esempio dati mancanti in apertura commessa o passaggi di verifica non chiari), risolvi la commessa corrente senza fare prediche e annota l'episodio datato in `ufficio-tecnico/miglioramenti-osservati.md` (distinguendo chiaramente ogni eventuale *riferimento di buona pratica* dalle regole aziendali vigenti).
