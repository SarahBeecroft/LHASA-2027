"""Read locked evidence values for figure scripts (no hard-coded numbers).

All paths are relative to shared/; nothing here touches the network or
private text. Values are checked against the manuscript by
tools/check_figure_numbers.py.
"""
import csv
import os

SHARED = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
EV = os.path.join(SHARED, "evidence")


def _tsv(*p):
    return list(csv.DictReader(open(os.path.join(EV, *p)), delimiter="\t"))


def summary():
    return {r["metric"]: r["value"] for r in _tsv("derived", "summary.tsv")}


def adjudicated_summary():
    """{(stratum, measure, category): (value, denominator)}"""
    return {(r["stratum"], r["measure"], r["category"]): (r["value"], r["denominator"])
            for r in _tsv("coding-kit", "results", "adjudicated_summary.tsv")}


def binary_agreement():
    return _tsv("coding-kit", "results", "binary_agreement.tsv")


def adjudication():
    return _tsv("coding-kit", "results", "adjudication.tsv")


def adjudicated_labels():
    return _tsv("coding-kit", "results", "adjudicated_labels.tsv")


def ledger():
    return _tsv("self-study", "ledger.tsv")


def ledger_metrics():
    return {(r["metric"], r["phase"]): r["value"] for r in _tsv("self-study", "ledger_metrics.tsv")}
