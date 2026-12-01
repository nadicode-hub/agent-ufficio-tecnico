---
name: revisioni-varianti-e-manuali
description: "Gestione ordinata di varianti tecniche in corso d'opera (ECO), commenti cliente sui fascicoli e aggiornamento di manuali O&M ed errata. Traccia cosa cambia tra una revisione e la precedente, verifica quali documenti collegati devono essere aggiornati di conseguenza e archivia sempre le revisioni superate senza mai sovrascriverle. Da usare per ogni variante tecnica, commento cliente o revisione manuale."
license: Proprietary
metadata:
  hermes:
    tags: [Ufficio-tecnico, Revisioni, ECO, Varianti, Manuali-OM]
    related_skills: [pacchetto-documentale-commessa, verifica-ordine-e-specifiche, ricerca-schede-e-manuali]
---

# Revisioni, varianti e manuali O&M

Una variante non propagata su tutti i documenti porta in cantiere un manuale che non corrisponde alla macchina consegnata.

## Registro varianti (ECO) e commenti cliente

Quando arriva un commento cliente sul fascicolo o nasce una variante tecnica in corso d'opera, registra una scheda in `ufficio-tecnico/varianti/<commessa>.md` con:

- **ID variante** (es. `ECO-2026-014`) e data;
- **Origine**: commento cliente (con riferimento transmittal), richiesta officina, sostituzione componente fornitore o adeguamento normativo;
- **Descrizione secca del cambiamento**: da cosa -> a cosa;
- **Documenti impattati**: quali tra disegni dimensionali, P&I, schemi elettrici, fondazioni, TDS, lista strumenti, BOM e manuale O&M cambiano davvero;
- **Impatto su acquisti o produzione**: segnala subito se un componente già ordinato o in lavorazione è toccato (da passare a Operazioni/produzione);
- **Stato e approvazione**: chi ha approvato la variante e in che data.

## Gestione delle revisioni

- **Mai sovrascrivere una revisione emessa**: sposta o lascia la versione precedente in `Archivio_Superati/` (o secondo la convenzione in `ufficio-tecnico/mappa.md`) e pubblica la nuova revisione con numero incrementato.
- **Tabella revisioni sempre compilata**: ogni nuova revisione deve riportare data, autore, verificatore e sintesi chiara delle sole modifiche introdotte rispetto alla revisione precedente.

## Manuali O&M ed Errata

- Se una variante riguarda una sola commessa su misura rispetto alla macchina standard, prepara un foglio **Errata / Addendum di commessa** legato al codice commessa e alla matricola, indicando esattamente quali pagine o paragrafi del manuale standard sostituisce.
- Se invece la variante migliora o corregge il prodotto standard, aggiungila all'elenco `Manuali master da aggiornare` così da portarla nel controllo del venerdì e allineare tutte le forniture future.
