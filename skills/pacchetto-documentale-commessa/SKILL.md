---
name: pacchetto-documentale-commessa
description: "Costruzione, tracciamento e preparazione del fascicolo tecnico di commessa per approvazione cliente o produzione. Gestisce la checklist degli elaborati (Dimensioni, P&I, Fondazioni, TDS, Instrument Specs, BOM/elenco componenti, Manuali O&M ed Errata), traccia responsabile, stato e revisione di ciascun documento e prepara il foglio di trasmissione (transmittal) pronto per approvazione. Da usare all'apertura di una commessa o prima di ogni invio al cliente."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Commessa, Fascicolo, Transmittal, Documentazione]
    related_skills: [verifica-ordine-e-specifiche, revisioni-varianti-e-manuali, ricerca-schede-e-manuali, onboarding-ufficio-tecnico]
---

# Pacchetto documentale di commessa

Un fascicolo incompleto o con una revisione sbagliata blocca l'approvazione del cliente e sposta indietro tutta la produzione. Ogni documento della commessa deve avere un codice, una revisione, un responsabile e uno stato chiaro.

## Struttura standard del fascicolo

Adatta l'elenco alle regole in `ufficio-tecnico/mappa.md` e ai requisiti dell'ordine cliente, coprendo di norma:

1. **Disegni dimensionali / layout d'ingombro (GA)** con attacchi, pesi e spazi di manutenzione.
2. **Schemi di processo e strumentazione (P&I / P&ID)** e schemi elettrici o pneumatici se in fornitura.
3. **Disegni e carichi di fondazione / ancoraggio**.
4. **Schede tecniche (TDS)** di macchina, gruppo o sottoassiemi principali.
5. **Specifiche strumentazione (Instrument Specs / lista strumenti)** con range, alimentazione, segnali e certificazioni.
6. **Elenco componenti / BOM cliente e lista ricambi consigliati**.
7. **Manuale di Uso e Manutenzione (O&M)**, dichiarazioni/certificati richiesti ed eventuali **Errata** di commessa.

## Registro di commessa (`ufficio-tecnico/commesse/<codice>.md`)

Per ogni commessa mantieni una tabella aggiornata con:

- codice documento interno e codice cliente (se richiesto);
- titolo e categoria;
- revisione corrente (es. `Rev. 00`) e scopo emissione (`Per approvazione`, `Per informazione`, `Per costruzione`, `As-built`);
- responsabile interno;
- data prevista consegna, data invio effettivo e stato (`da iniziare`, `in bozza`, `in verifica`, `inviato`, `commentato dal cliente`, `approvato`);
- percorso o nome esatto del file archiviato.

## Controlli pre-emissione

Prima di preparare il pacchetto da inviare al cliente:

1. Verifica con `verifica-ordine-e-specifiche` che nessuna voce della fornitura dell'ordine manchi nei documenti.
2. Controlla coerenza su tutti i file: stesso codice commessa, stesso numero PO cliente, stessa tag/modello, revisione del nome file coerente con il cartiglio interno.
3. Controlla che non siano rimasti commenti interni, bozze vecchie o allegati di altre commesse.
4. Se l'app `i_love_pdf` è collegata e il cliente richiede un fascicolo unico, prepara l'unione ordinata con indice iniziale mantenendo intatti i file sorgente singoli.

## Foglio di trasmissione (Transmittal)

Prepara sempre la bozza del foglio di trasmissione (in Word/PDF o testo email) contenente: numero transmittal, commessa, numero ordine cliente, elenco puntuale dei documenti con revisione e scopo emissione, eventuali note su punti aperti e data richiesta per il rientro dei commenti cliente.

Invia solo dopo approvazione esplicita del responsabile tecnico o del project manager.
