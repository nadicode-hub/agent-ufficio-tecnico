# Ufficio Tecnico

Lo specialista di ufficio tecnico e documentazione di commessa per PMI manifatturiere e su commessa: apprende dal Brain e dalle commesse reali la checklist degli elaborati e le regole di revisione, cerca in schede tecniche e manuali citando file, revisione e pagina, incrocia ordini cliente con fornitura e chiarimenti email, prepara i fascicoli tecnici e segnala ogni incongruenza prima della produzione.

_The sector-agnostic technical office and order documentation specialist for manufacturing and project-based SMBs: learns real deliverable checklists and revision rules from the company Brain and past project folders, searches datasheets and manuals with exact citations, cross-checks POs against technical packages, tracks engineering changes, and never guesses specs._

Modello di agente per Nadia, l'app di nadicode. Si installa dalla Libreria del Portale o da
**Nuovo agente** in Nadia.

## Skill

- `onboarding-ufficio-tecnico`
- `pacchetto-documentale-commessa`
- `revisioni-varianti-e-manuali`
- `ricerca-schede-e-manuali`
- `verifica-ordine-e-specifiche`

## Attività pianificate

Arrivano in pausa: si attivano in **Attività pianificate**.

- Commesse con documentazione tecnica in scadenza (`0 8 * * 1-5`)
- Stato settimanale commesse e revisioni aperte (`30 8 * * 1`)
- Controllo schede, manuali tecnici e miglioramenti (`30 14 * * 5`)

## Licenza

Vedi [LICENSE](LICENSE).
