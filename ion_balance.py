"""Summarize measured ionic charges for long-format freshwater chemistry records."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
import sys

# Formula mass (g/mol), signed valence. Concentrations must be mg/L of the named ion.
IONS = {
    "Ca": ("40.078", 2), "Mg": ("24.305", 2), "Na": ("22.990", 1), "K": ("39.098", 1),
    "Cl": ("35.45", -1), "SO4": ("96.056", -2), "HCO3": ("61.016", -1),
    "CO3": ("60.008", -2), "NO3": ("62.004", -1),
}
FIELDS = ["sample", "ion", "mg_l"]
OUTPUT = ["sample", "measured_species", "cations_meq_l", "anions_meq_l", "balance_percent", "status"]


def summarize(stream):
    reader = csv.DictReader(stream, strict=True)
    if reader.fieldnames != FIELDS:
        raise ValueError("Expected header sample,ion,mg_l")
    samples = {}
    for row in reader:
        try:
            if None in row or None in row.values():
                raise ValueError("Expected three fields")
            sample, ion, raw = (row[k].strip() for k in FIELDS)
            if not sample or ion not in IONS:
                raise ValueError("Missing sample name or unsupported ion")
            value = Decimal(raw)
            if not value.is_finite() or value < 0:
                raise ValueError("Expected a finite, nonnegative concentration")
            species = samples.setdefault(sample, {})
            if ion in species:
                raise ValueError("Duplicate sample and ion")
            mass, charge = IONS[ion]
            species[ion] = value * charge / Decimal(mass)
        except (InvalidOperation, ValueError) as exc:
            raise ValueError(f"Line {reader.line_num}: {exc}") from exc

    for sample, species in samples.items():
        positive = [v for k, v in species.items() if IONS[k][1] > 0]
        negative = [-v for k, v in species.items() if IONS[k][1] < 0]
        cations, anions = sum(positive, Decimal(0)), sum(negative, Decimal(0))
        percent = ""
        if not positive or not negative:
            status = "missing_charge_group"
        elif not cations + anions:
            status = "zero_total"
        else:
            status = "measured_ions_only"
            percent = f"{100 * (cations - anions) / (cations + anions):.4f}"
        yield [sample, len(species), f"{cations:.6f}" if positive else "",
               f"{anions:.6f}" if negative else "", percent, status]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Input CSV in UTF-8. Output is written to stdout.")
    args = parser.parse_args()
    try:
        with open(args.csv_file, newline="", encoding="utf-8-sig") as stream:
            rows = list(summarize(stream))
    except (OSError, ArithmeticError, csv.Error, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(OUTPUT)
    writer.writerows(rows)


if __name__ == "__main__":
    main()
