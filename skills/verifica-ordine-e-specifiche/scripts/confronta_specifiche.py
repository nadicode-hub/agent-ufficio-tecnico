#!/usr/bin/env python3
"""Confronto deterministico tra fornitura ordine cliente (PO) e fascicolo tecnico/BOM.

Supporta file CSV o JSON. Colonne riconosciute:
  - chiave riga: voce | tag | item | pos | posizione | codice (obbligatoria)
  - quantita: quantita | quantità | qty | quantity | qta (opzionale, default 1 se assente)
  - modello: modello | model | part_number | codice_modello | tipo (opzionale)
  - descrizione: descrizione | description | nome (opzionale)
  - qualsiasi altra colonna presente in entrambi i file viene confrontata come specifica tecnica
    (es. materiale, tensione, frequenza, pressione, norma, grado_ip, revisione).

Codici di uscita:
  0 = nessuna difformita rilevata
  2 = rilevate omissioni, voci extra o difformita di quantita/modello/specifiche
  1 = errore di input o lettura file
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any


KEY_ALIASES = ("voce", "tag", "item", "pos", "posizione", "codice", "id")
QTY_ALIASES = ("quantita", "quantità", "qty", "quantity", "qta", "q.ta")
MODEL_ALIASES = ("modello", "model", "part_number", "codice_modello", "tipo", "pn")
DESC_ALIASES = ("descrizione", "description", "nome", "titolo")
IGNORED_SPEC_FIELDS = {"note", "notes", "stato", "status", "responsabile", "owner", "file", "percorso"}


def norm_key(raw: Any) -> str:
    return " ".join(str(raw or "").strip().upper().split())


def norm_val(raw: Any) -> str:
    return " ".join(str(raw or "").strip().upper().split())


def parse_qty(raw: Any, source: str, row_idx: int) -> Decimal:
    text = str(raw if raw is not None else "").strip()
    if not text:
        return Decimal("1")
    if "," in text and "." in text:
        if text.rfind(",") > text.rfind("."):
            text = text.replace(".", "").replace(",", ".")
        else:
            text = text.replace(",", "")
    elif "," in text:
        text = text.replace(",", ".")
    try:
        value = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"{source}: riga {row_idx} ha quantita non numerica '{raw}'") from exc
    if value < 0:
        raise ValueError(f"{source}: riga {row_idx} ha quantita negativa ({value})")
    return value


def fmt_dec(value: Decimal) -> str:
    text = format(value.normalize(), "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def load_rows(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"File non trovato: {path}")
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            for key in ("voci", "righe", "items", "lines", "rows"):
                if isinstance(data.get(key), list):
                    data = data[key]
                    break
        if not isinstance(data, list):
            raise ValueError(f"{path}: il JSON deve contenere una lista di voci")
        return [dict(item) for item in data]
    if suffix == ".csv":
        raw_text = path.read_text(encoding="utf-8-sig")
        sample = raw_text[:4096]
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
        except csv.Error:
            dialect = csv.excel
        reader = csv.DictReader(raw_text.splitlines(), dialect=dialect)
        return [dict(row) for row in reader if any(str(v or "").strip() for v in row.values())]
    raise ValueError(f"{path}: formato non supportato (usa .csv o .json)")


def pick_alias(lowered: dict[str, Any], aliases: tuple[str, ...]) -> tuple[str | None, Any]:
    for alias in aliases:
        if alias in lowered:
            return alias, lowered[alias]
    return None, None


def index_rows(rows: list[dict[str, Any]], source: str) -> tuple[dict[str, dict[str, Any]], list[str]]:
    indexed: dict[str, dict[str, Any]] = {}
    duplicates: list[str] = []
    reserved = set(KEY_ALIASES) | set(QTY_ALIASES) | set(MODEL_ALIASES) | set(DESC_ALIASES) | IGNORED_SPEC_FIELDS

    for idx, row in enumerate(rows, start=1):
        lowered = {str(k).strip().lower(): v for k, v in row.items() if k is not None}
        _, key_raw = pick_alias(lowered, KEY_ALIASES)
        key = norm_key(key_raw)
        if not key:
            raise ValueError(f"{source}: riga {idx} priva di identificativo voce/tag")
        _, qty_raw = pick_alias(lowered, QTY_ALIASES)
        qty = parse_qty(qty_raw, source, idx)
        _, model_raw = pick_alias(lowered, MODEL_ALIASES)
        model = str(model_raw or "").strip()
        _, desc_raw = pick_alias(lowered, DESC_ALIASES)
        desc = str(desc_raw or "").strip()

        specs: dict[str, str] = {}
        for col, val in lowered.items():
            if col in reserved:
                continue
            if col == "specifiche" and isinstance(val, dict):
                for sk, sv in val.items():
                    sk_norm = str(sk).strip().lower()
                    sv_str = str(sv if sv is not None else "").strip()
                    if sk_norm and sv_str:
                        specs[sk_norm] = sv_str
            else:
                val_str = str(val if val is not None else "").strip()
                if val_str:
                    specs[col] = val_str

        if key in indexed:
            duplicates.append(key)
        indexed[key] = {
            "voce": key,
            "descrizione": desc,
            "modello": model,
            "quantita": qty,
            "specifiche": specs,
        }
    return indexed, sorted(set(duplicates))


def compare_specs(
    po_map: dict[str, dict[str, Any]],
    dossier_map: dict[str, dict[str, Any]],
    po_dups: list[str],
    dossier_dups: list[str],
) -> dict[str, Any]:
    mancanti: list[dict[str, Any]] = []
    extra: list[dict[str, Any]] = []
    difformita_quantita: list[dict[str, Any]] = []
    difformita_modello: list[dict[str, Any]] = []
    difformita_specifiche: list[dict[str, Any]] = []
    conformi: list[dict[str, Any]] = []

    for key in sorted(set(po_map) | set(dossier_map)):
        po = po_map.get(key)
        doc = dossier_map.get(key)
        if po is not None and doc is None:
            mancanti.append(
                {
                    "voce": key,
                    "descrizione": po["descrizione"],
                    "modello_ordine": po["modello"],
                    "quantita_ordine": fmt_dec(po["quantita"]),
                }
            )
            continue
        if po is None and doc is not None:
            extra.append(
                {
                    "voce": key,
                    "descrizione": doc["descrizione"],
                    "modello_fascicolo": doc["modello"],
                    "quantita_fascicolo": fmt_dec(doc["quantita"]),
                }
            )
            continue

        assert po is not None and doc is not None
        has_issue = False
        desc = po["descrizione"] or doc["descrizione"]

        if po["quantita"] != doc["quantita"]:
            has_issue = True
            difformita_quantita.append(
                {
                    "voce": key,
                    "descrizione": desc,
                    "quantita_ordine": fmt_dec(po["quantita"]),
                    "quantita_fascicolo": fmt_dec(doc["quantita"]),
                }
            )

        if po["modello"] and doc["modello"] and norm_val(po["modello"]) != norm_val(doc["modello"]):
            has_issue = True
            difformita_modello.append(
                {
                    "voce": key,
                    "descrizione": desc,
                    "modello_ordine": po["modello"],
                    "modello_fascicolo": doc["modello"],
                }
            )
        elif po["modello"] and not doc["modello"]:
            has_issue = True
            difformita_modello.append(
                {
                    "voce": key,
                    "descrizione": desc,
                    "modello_ordine": po["modello"],
                    "modello_fascicolo": "(mancante)",
                }
            )

        spec_keys = sorted(set(po["specifiche"]) | set(doc["specifiche"]))
        for sk in spec_keys:
            pv = po["specifiche"].get(sk, "")
            dv = doc["specifiche"].get(sk, "")
            if pv and not dv:
                has_issue = True
                difformita_specifiche.append(
                    {
                        "voce": key,
                        "descrizione": desc,
                        "parametro": sk,
                        "valore_ordine": pv,
                        "valore_fascicolo": "(mancante)",
                    }
                )
            elif pv and dv and norm_val(pv) != norm_val(dv):
                has_issue = True
                difformita_specifiche.append(
                    {
                        "voce": key,
                        "descrizione": desc,
                        "parametro": sk,
                        "valore_ordine": pv,
                        "valore_fascicolo": dv,
                    }
                )

        if not has_issue:
            conformi.append(
                {
                    "voce": key,
                    "descrizione": desc,
                    "modello": po["modello"] or doc["modello"],
                    "quantita": fmt_dec(po["quantita"]),
                }
            )

    ha_anomalie = bool(
        mancanti
        or extra
        or difformita_quantita
        or difformita_modello
        or difformita_specifiche
        or po_dups
        or dossier_dups
    )
    return {
        "esito": "difforme" if ha_anomalie else "conforme",
        "riepilogo": {
            "voci_ordine": len(po_map),
            "voci_fascicolo": len(dossier_map),
            "conformi": len(conformi),
            "mancanti_nel_fascicolo": len(mancanti),
            "extra_nel_fascicolo": len(extra),
            "difformita_quantita": len(difformita_quantita),
            "difformita_modello": len(difformita_modello),
            "difformita_specifiche": len(difformita_specifiche),
            "duplicati_ordine": len(po_dups),
            "duplicati_fascicolo": len(dossier_dups),
        },
        "duplicati_ordine": po_dups,
        "duplicati_fascicolo": dossier_dups,
        "mancanti_nel_fascicolo": mancanti,
        "extra_nel_fascicolo": extra,
        "difformita_quantita": difformita_quantita,
        "difformita_modello": difformita_modello,
        "difformita_specifiche": difformita_specifiche,
        "conformi": conformi,
    }


def render_text(result: dict[str, Any]) -> str:
    s = result["riepilogo"]
    lines = [
        f"ESITO: {result['esito'].upper()}",
        (
            f"Voci ordine: {s['voci_ordine']} | Voci fascicolo: {s['voci_fascicolo']} | "
            f"Conformi: {s['conformi']} | Mancanti: {s['mancanti_nel_fascicolo']} | "
            f"Extra: {s['extra_nel_fascicolo']} | Diff. quantita: {s['difformita_quantita']} | "
            f"Diff. modello: {s['difformita_modello']} | Diff. specifiche: {s['difformita_specifiche']}"
        ),
    ]

    if result["duplicati_ordine"]:
        lines.append(f"ATTENZIONE: voci duplicate nell'ordine: {', '.join(result['duplicati_ordine'])}")
    if result["duplicati_fascicolo"]:
        lines.append(f"ATTENZIONE: voci duplicate nel fascicolo: {', '.join(result['duplicati_fascicolo'])}")

    if result["mancanti_nel_fascicolo"]:
        lines.append("\n## MANCANTI NEL FASCICOLO")
        for item in result["mancanti_nel_fascicolo"]:
            lines.append(
                f"- {item['voce']} ({item['descrizione']}): modello={item['modello_ordine']}, "
                f"qta={item['quantita_ordine']}"
            )

    if result["extra_nel_fascicolo"]:
        lines.append("\n## EXTRA NEL FASCICOLO (NON IN ORDINE)")
        for item in result["extra_nel_fascicolo"]:
            lines.append(
                f"- {item['voce']} ({item['descrizione']}): modello={item['modello_fascicolo']}, "
                f"qta={item['quantita_fascicolo']}"
            )

    if result["difformita_quantita"]:
        lines.append("\n## DIFFORMITA QUANTITA")
        for item in result["difformita_quantita"]:
            lines.append(
                f"- {item['voce']} ({item['descrizione']}): ordine={item['quantita_ordine']} "
                f"vs fascicolo={item['quantita_fascicolo']}"
            )

    if result["difformita_modello"]:
        lines.append("\n## DIFFORMITA MODELLO / CODICE")
        for item in result["difformita_modello"]:
            lines.append(
                f"- {item['voce']} ({item['descrizione']}): ordine={item['modello_ordine']} "
                f"vs fascicolo={item['modello_fascicolo']}"
            )

    if result["difformita_specifiche"]:
        lines.append("\n## DIFFORMITA SPECIFICHE TECNICHE")
        for item in result["difformita_specifiche"]:
            lines.append(
                f"- {item['voce']} [{item['parametro']}]: ordine='{item['valore_ordine']}' "
                f"vs fascicolo='{item['valore_fascicolo']}'"
            )

    if result["conformi"]:
        lines.append("\n## CONFORMI")
        for item in result["conformi"]:
            lines.append(
                f"- {item['voce']} ({item['descrizione']}): modello={item['modello']}, qta={item['quantita']}"
            )

    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Confronta la tabella di fornitura dell'ordine cliente con il fascicolo tecnico."
    )
    parser.add_argument("--ordine", required=True, type=Path, help="File CSV o JSON dell'ordine cliente")
    parser.add_argument(
        "--fascicolo", required=True, type=Path, help="File CSV o JSON del fascicolo tecnico o BOM"
    )
    parser.add_argument("--json", action="store_true", help="Stampa il risultato in formato JSON")
    args = parser.parse_args(argv)

    try:
        po_map, po_dups = index_rows(load_rows(args.ordine), str(args.ordine))
        dossier_map, dossier_dups = index_rows(load_rows(args.fascicolo), str(args.fascicolo))
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Errore: {exc}", file=sys.stderr)
        return 1

    result = compare_specs(po_map, dossier_map, po_dups, dossier_dups)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_text(result))

    return 0 if result["esito"] == "conforme" else 2


if __name__ == "__main__":
    raise SystemExit(main())
