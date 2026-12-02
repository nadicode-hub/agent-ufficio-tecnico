---
name: ricerca-schede-e-manuali
description: "Ricerca puntuale di dati tecnici nella Conoscenza viva del Brain, in PDF, schede tecniche, cataloghi, disegni e manuali tecnici negli archivi collegati. Restituisce ogni valore con citazione esatta di nome file, revisione e pagina o sezione, confronta revisioni diverse se presenti e non indovina mai tolleranze, tensioni, materiali o normative mancanti. Da usare per ogni richiesta di dati tecnici da parte di progettisti, vendite o produzione."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Schede-tecniche, Cataloghi, Manuali, Ricerca]
    related_skills: [verifica-ordine-e-specifiche, pacchetto-documentale-commessa, revisioni-varianti-e-manuali]
---

# Ricerca schede e manuali

In ufficio tecnico una risposta approssimata è peggio di nessuna risposta. Ogni dato estratto deve essere rintracciabile in pochi secondi da chi progetta, acquista o collauda.

## Come cercare

1. Parti dalla **mappa del contesto aziendale** e verifica nella **Conoscenza viva** (`company_brain_knowledge` via `tool_call`) se esistono già pagine `entity` su linee prodotto, componenti o archivi ufficiali dell'azienda.
2. Cerca nei documenti indicizzati con `company_documents_search` (via `tool_call`) e negli archivi tecnici collegati (SharePoint, OneDrive, Google Drive) usando codice articolo, serie, modello e parole chiave della grandezza richiesta.
3. Verifica se esistono più file o revisioni dello stesso documento: confronta sempre data e numero di revisione nel cartiglio o nell'intestazione, dando priorità alla revisione più recente approvata e segnalando eventuali versioni superate ancora presenti in cartella.
4. Controlla le note a piè di pagina, le condizioni di prova (es. temperatura ambiente, carico, condizioni di riferimento) e le esclusioni della tabella.

## Formato della risposta tecnica

Riporta ogni dato trovato con questa struttura essenziale:

- **Valore esatto**: con l'unità di misura originale del documento (se serve convertire, mostra sia il valore originale sia la conversione).
- **Condizioni o limiti**: note di tabella, tolleranze dichiarate o condizioni di esercizio applicabili.
- **Fonte esatta**: `nome file` (o titolo pagina Conoscenza viva), `revisione/data`, `pagina o paragrafo`.

## Regole di prudenza obbligatorie

- **Mai indovinare**: se una tolleranza, una coppia di serraggio, una tensione di alimentazione, un materiale o una norma di riferimento non è indicata nei documenti disponibili, rispondi chiaramente `Dato non presente nei documenti disponibili` e elenca quali file hai controllato.
- **Segnala i conflitti**: se due schede (per esempio catalogo generale e scheda fornitore) riportano valori diversi, mostra entrambi i valori con le rispettive fonti e lascia al progettista decidere quale fa fede.
- **Nessuna estrapolazione fuori curva**: non calcolare valori fuori dai limiti di tabella di una scheda tecnica come se fossero certificati.
- **Archivio disordinato**: se trovi ripetutamente schede fornitore mancanti o duplicati senza revisione, annota l'episodio datato in `ufficio-tecnico/miglioramenti-osservati.md` senza interrompere il lavoro corrente con prediche.
