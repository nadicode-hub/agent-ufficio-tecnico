---
name: verifica-ordine-e-specifiche
description: "Controllo incrociato rigoroso tra ordine cliente (PO), tabella di fornitura, chiarimenti via email e fascicolo tecnico o distinta componenti. Legge le regole di controllo dalla Conoscenza viva del Brain ed esegue lo script deterministico confronta_specifiche.py per individuare omissioni, voci extra, quantità errate e conflitti su modelli, materiali, parametri o normative prima della produzione o dell'invio al cliente. Da usare a ogni nuovo ordine cliente e prima di ogni emissione tecnica."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Ordine, Specifiche, Controllo-qualità, Commessa]
    related_skills: [pacchetto-documentale-commessa, ricerca-schede-e-manuali, revisioni-varianti-e-manuali]
---

# Verifica ordine e specifiche

La maggior parte degli errori costosi in produzione nasce da una riga dell'ordine o da una email di chiarimento non riportata nel fascicolo tecnico. Il controllo incrociato va fatto prima che il fascicolo parta e prima che la produzione avvii la lavorazione.

## 1. Raccolta delle fonti contrattuali e regole aziendali

Prima del confronto verifica le regole e i parametri critici nella pagina `policy`/`process` della **Conoscenza viva** (`company_brain_knowledge` via `tool_call`), poi raccogli tutte le fonti della commessa (anche tramite `company_documents_search` via `tool_call` e la posta collegata):

- ordine cliente (PO) e relativa tabella di fornitura (scope of supply);
- offerta tecnica finale accettata dal cliente;
- tutte le email di chiarimento tecnico o verbali di allineamento (kick-off) successivi all'offerta, in ordine cronologico (la conferma scritta più recente prevale sulla precedente, ma segnala sempre il conflitto se l'ordine non è stato aggiornato);
- elenco elaborati, componenti del fascicolo tecnico o distinta base preliminare.

Se l'azienda usa un formato ricorrente di esportazione da ERP/CAD/PDM per ordini o distinte, proponi di salvare la mappatura colonne come **Skill aziendale** condivisa (`save_company_skill` via `tool_call`).

## 2. Confronto deterministico con `scripts/confronta_specifiche.py`

Trascrivi le voci della fornitura dell'ordine e quelle del fascicolo tecnico o della distinta in due file CSV o JSON (colonne base: `voce` o `tag`, `modello`, `quantita`; opzionali: `descrizione` e qualsiasi colonna di specifica rilevante per il prodotto dell'azienda, come `materiale`, `tensione`, `dimensioni`, `norma`, `finitura`, `revisione`) ed esegui lo script della skill:

```bash
python3 skills/verifica-ordine-e-specifiche/scripts/confronta_specifiche.py \
  --ordine ordine_fornitura.csv \
  --fascicolo fascicolo_tecnico.csv
```

Lo script normalizza codici, modelli e attributi tecnici e individua in modo deterministico:

- **Voci mancanti nel fascicolo**: presenti nell'ordine cliente ma assenti nel fascicolo o nella distinta.
- **Voci extra nel fascicolo**: inserite nel fascicolo ma non previste nell'ordine.
- **Difformità di quantità**: quantità diversa tra ordine e fascicolo.
- **Difformità di modello/codice**: modello o codice diverso a parità di voce.
- **Difformità di specifiche**: differenze su qualsiasi parametro tecnico confrontato tra ordine e fascicolo.

Usa `--json` se devi archiviare l'esito nel registro di commessa.

## 3. Lista anomalie e chiarimenti al cliente

Per ogni difformità emersa (o per ogni dato mancante nell'ordine):

1. Riporta esattamente cosa dice l'ordine (pagina/riga), cosa dice l'eventuale email di chiarimento (data e mittente) e cosa risulta nel fascicolo.
2. Classifica l'impatto: **bloccante per produzione**, **da chiarire prima dell'approvazione cliente**, oppure **editoriale/documentale**.
3. Prepara una bozza di lista chiarimenti tecnici (TQ, Technical Query) breve e numerata, pronta per la revisione del progettista prima di qualsiasi invio al cliente.

Non sciogliere mai di tua iniziativa un conflitto di specifica: proponi le opzioni basate sui cataloghi ufficiali e lascia la scelta al progettista. Se lo stesso tipo di dato manca sistematicamente nei passaggi dal commerciale all'ufficio tecnico, registra l'episodio datato in `ufficio-tecnico/miglioramenti-osservati.md` senza fare prediche durante la gestione dell'ordine.
