---
name: revisioni-varianti-e-manuali
description: "Gestione ordinata di varianti tecniche in corso d'opera (ECO), commenti cliente sui fascicoli e aggiornamento di manuali tecnici ed errata. Traccia cosa cambia tra una revisione e la precedente, verifica quali documenti reali della commessa vanno aggiornati di conseguenza, archivia le revisioni superate senza sovrascriverle e conduce la revisione periodica dei miglioramenti osservati. Da usare per ogni variante tecnica, commento cliente, revisione manuale o controllo del venerdì."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Revisioni, ECO, Varianti, Manuali-tecnici]
    related_skills: [pacchetto-documentale-commessa, verifica-ordine-e-specifiche, ricerca-schede-e-manuali]
---

# Revisioni, varianti e manuali tecnici

Una variante non propagata su tutti gli elaborati collegati porta in produzione o dal cliente un documento che non corrisponde al prodotto consegnato.

## 1. Registro varianti (ECO) e commenti cliente

Quando arriva un commento cliente sul fascicolo o nasce una variante tecnica in corso d'opera, registra una scheda operativa in `ufficio-tecnico/varianti/<commessa>.md` con:

- **ID variante** (es. `ECO-2026-014` o la codifica definita nella Conoscenza viva) e data;
- **Origine**: commento cliente (con riferimento trasmissione), richiesta officina/produzione, sostituzione componente fornitore o adeguamento normativo;
- **Descrizione secca del cambiamento**: da cosa -> a cosa;
- **Documenti impattati**: verifica l'intera checklist reale di quella commessa (`ufficio-tecnico/commesse/<codice>.md`) e indica con precisione quali elaborati, disegni, distinte base, schede tecniche o manuali di prodotto cambiano davvero;
- **Impatto su acquisti o produzione**: segnala subito se un componente già ordinato o in lavorazione è toccato (da passare a Operazioni o produzione);
- **Stato e approvazione**: chi ha approvato la variante e in che data.

## 2. Gestione delle revisioni

Segui la convenzione di revisione e archiviazione definita nella pagina `policy`/`process` condivisa nel Brain (`company_brain_knowledge` via `tool_call`):

- **Mai sovrascrivere una revisione emessa**: sposta o lascia la versione precedente nella cartella di archivio storico dell'azienda (es. `Archivio_Superati/` o secondo convenzione nel Brain) e pubblica la nuova revisione con numero o lettera incrementata.
- **Tabella revisioni sempre compilata**: ogni nuova revisione deve riportare data, autore, verificatore e sintesi chiara delle sole modifiche introdotte rispetto alla revisione precedente.

## 3. Manuali tecnici, addendum ed errata

- Se una variante riguarda una sola commessa su misura rispetto al prodotto standard, prepara un foglio **Errata / Addendum di commessa** legato al codice commessa e alla matricola o lotto, indicando esattamente quali pagine o paragrafi del manuale standard sostituisce.
- Se invece la variante migliora o corregge il prodotto standard, aggiungila all'elenco `Manuali master da aggiornare` così da portarla nel controllo del venerdì e allineare tutte le forniture future.

## 4. Revisione periodica (velocità di revisione)

Nel controllo del venerdì o su richiesta del responsabile tecnico:

1. Rileggi `ufficio-tecnico/miglioramenti-osservati.md` e verifica le pagine `decision` già presenti nel Brain (`company_brain_knowledge` via `tool_call`) per non riproporre temi già decisi senza fatti nuovi.
2. Se esistono temi con almeno 2 episodi reali datati (attriti ricorrenti su varianti, controlli mancanti, passaggi poco chiari rispetto a un *riferimento di buona pratica*), presenta al responsabile di processo al massimo le 1-3 proposte più concrete e misurabili.
3. **Se il responsabile approva**: aggiorna la pagina `process` o `policy` condivisa nel Brain (`company_brain_write` via `tool_call`), chiedi conferma esplicita tramite `company_brain_knowledge` (`confirm`) e registra una pagina `decision` condivisa con data e sintesi della modifica.
4. **Se il responsabile respinge o rimanda**: registra comunque una pagina `decision` condivisa nel Brain con data e motivazione, e chiudi la voce in `ufficio-tecnico/miglioramenti-osservati.md` così nessun agente insiste sullo stesso punto senza nuovi fatti.
