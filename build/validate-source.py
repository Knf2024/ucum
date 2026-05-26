#!/usr/bin/env python3
"""Validate structural integrity and business rules of ucum-source.xml."""

import unittest
import xml.etree.ElementTree as ET
import os

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(REPO_ROOT, "ucum-source.xml")

U_NS = "http://aurora.regenstrief.org/UCUM"


def utag(local):
    return f"{{{U_NS}}}{local}"


class UCUMSourceDoc:
    """Parsed ucum-source.xml with convenience accessors."""
    def __init__(self):
        self.tree = ET.parse(SOURCE)
        self.root = self.tree.getroot()

    def prefixes(self):
        return self.root.findall(f".//{utag('prefix')}")

    def base_units(self):
        return self.root.findall(f".//{utag('base-unit')}")

    def units(self):
        return self.root.findall(f".//{utag('unit')}")


DOC = UCUMSourceDoc()


class TestSourcePrefixes(unittest.TestCase):

    def test_prefix_count(self):
        self.assertEqual(len(DOC.prefixes()), 24,
                         f"Expected 24 prefixes, found {len(DOC.prefixes())}")

    def test_prefixes_have_required_attrs(self):
        for p in DOC.prefixes():
            self.assertIsNotNone(p.get("Code"),
                                 f"Prefix missing Code attribute")
            self.assertIsNotNone(p.get("CODE"),
                                 f"Prefix {p.get('Code')} missing CODE attribute")
            val = p.find("value")
            self.assertIsNotNone(val,
                                 f"Prefix {p.get('Code')} missing value element")
            self.assertIsNotNone(val.get("value"),
                                 f"Prefix {p.get('Code')} value missing @value")

    def test_prefix_codes_unique(self):
        codes = [p.get("Code") for p in DOC.prefixes()]
        dups = [c for c in set(codes) if codes.count(c) > 1]
        self.assertEqual(dups, [], f"Duplicate prefix Codes: {dups}")

    def test_prefix_ci_codes_unique(self):
        codes = [p.get("CODE") for p in DOC.prefixes()]
        dups = [c for c in set(codes) if codes.count(c) > 1]
        self.assertEqual(dups, [], f"Duplicate prefix CODEs: {dups}")

    def test_known_prefix_values(self):
        prefixes = {p.get("Code"): p.find("value").get("value")
                    for p in DOC.prefixes()}
        expected = {
            "Y": "1e24", "Z": "1e21", "E": "1e18", "P": "1e15", "T": "1e12",
            "G": "1e9",  "M": "1e6",  "k": "1e3",  "h": "1e2",  "da": "1e1",
            "d": "1e-1", "c": "1e-2", "m": "1e-3",  "u": "1e-6", "n": "1e-9",
            "p": "1e-12","f": "1e-15","a": "1e-18", "z": "1e-21","y": "1e-24",
        }
        for code, val in expected.items():
            self.assertIn(code, prefixes, f"Prefix '{code}' missing from source")
            self.assertEqual(prefixes[code], val,
                             f"Prefix '{code}' value should be {val}, got {prefixes[code]}")


class TestSourceBaseUnits(unittest.TestCase):

    def test_base_unit_count(self):
        self.assertEqual(len(DOC.base_units()), 7,
                         f"Expected 7 base units, found {len(DOC.base_units())}")

    def test_base_units_have_required_attrs(self):
        for bu in DOC.base_units():
            self.assertIsNotNone(bu.get("Code"),
                                 "Base unit missing Code")
            self.assertIsNotNone(bu.get("CODE"),
                                 f"Base unit {bu.get('Code')} missing CODE")
            self.assertIsNotNone(bu.get("dim"),
                                 f"Base unit {bu.get('Code')} missing dim")
            self.assertIsNotNone(bu.find("property"),
                                 f"Base unit {bu.get('Code')} missing property element")

    def test_base_unit_codes_unique(self):
        codes = [bu.get("Code") for bu in DOC.base_units()]
        dups = [c for c in set(codes) if codes.count(c) > 1]
        self.assertEqual(dups, [], f"Duplicate base-unit Codes: {dups}")

    def test_base_unit_dims_unique(self):
        dims = [bu.get("dim") for bu in DOC.base_units()]
        dups = [d for d in set(dims) if dims.count(d) > 1]
        self.assertEqual(dups, [], f"Duplicate base-unit dims: {dups}")

    def test_known_base_units(self):
        bu = {b.get("Code"): b for b in DOC.base_units()}
        expected = {"m": "L", "s": "T", "g": "M", "rad": "A", "K": "C", "C": "Q", "cd": "F"}
        for code, dim in expected.items():
            self.assertIn(code, bu, f"Base unit '{code}' missing")
            self.assertEqual(bu[code].get("dim"), dim,
                             f"Base unit '{code}' dim should be '{dim}'")


class TestSourceUnits(unittest.TestCase):

    def test_unit_count(self):
        self.assertEqual(len(DOC.units()), 305,
                         f"Expected 305 units, found {len(DOC.units())}")

    def test_units_have_required_attrs(self):
        for u in DOC.units():
            code = u.get("Code", "<unknown>")
            self.assertIsNotNone(u.get("Code"),     f"Unit missing Code")
            self.assertIsNotNone(u.get("CODE"),     f"Unit {code} missing CODE")
            self.assertIsNotNone(u.get("id"),       f"Unit {code} missing id")
            self.assertIsNotNone(u.get("isMetric"), f"Unit {code} missing isMetric")
            self.assertIsNotNone(u.find("property"),f"Unit {code} missing property element")
            self.assertIsNotNone(u.find("value"),   f"Unit {code} missing value element")

    def test_unit_codes_unique(self):
        codes = [u.get("Code") for u in DOC.units()]
        dups = [c for c in set(codes) if codes.count(c) > 1]
        self.assertEqual(dups, [], f"Duplicate unit Codes: {dups}")

    def test_unit_ids_unique(self):
        # Known duplicates in the published spec — tracked here so new ones are caught.
        # See: https://github.com/ucum-org/ucum for issue tracking.
        known_dup_ids = {
            "200161",  # mo_j (mean Julian month) / mo_g (mean Gregorian month)
            "300022",  # [eps_0] (permittivity of vacuum) / [m_e] (electron mass)
            "300023",  # [mu_0] (permeability of vacuum) / [m_p] (proton mass)
            "600031",  # [degR] (degree Rankine) / [degRe] (degree Réaumur)
            "600411",  # gf (gram-force) / mho (mho)
            "600570",  # [iU] / [IU] (international unit — both spellings)
            "600680",  # [ka'U] (King-Armstrong) / [knk'U] (Kunkel)
            "800030",  # By (byte) / Bd (baud)
        }
        ids = [u.get("id") for u in DOC.units()]
        unexpected_dups = {i for i in ids if ids.count(i) > 1} - known_dup_ids
        self.assertEqual(unexpected_dups, set(),
                         f"New unexpected duplicate unit ids: {unexpected_dups}")

    def test_known_duplicate_ids_documented(self):
        # Verify the known duplicates still exist (so we notice if they are fixed).
        ids = [u.get("id") for u in DOC.units()]
        dups = {i for i in ids if ids.count(i) > 1}
        expected_dup_count = 8
        self.assertEqual(len(dups), expected_dup_count,
                         f"Known duplicate ID count changed: expected {expected_dup_count}, got {len(dups)}: {sorted(dups)}")

    def test_non_special_units_have_value_attr(self):
        for u in DOC.units():
            val = u.find("value")
            if val is None:
                continue
            fn = val.find("function")
            if fn is None:
                self.assertIsNotNone(val.get("value"),
                                     f"Unit {u.get('Code')} value missing @value")
                self.assertIsNotNone(val.get("Unit"),
                                     f"Unit {u.get('Code')} value missing @Unit")

    def test_function_units_have_function_attrs(self):
        for u in DOC.units():
            val = u.find("value")
            if val is None:
                continue
            fn = val.find("function")
            if fn is not None:
                self.assertIsNotNone(fn.get("name"),
                                     f"Unit {u.get('Code')} function missing @name")
                self.assertIsNotNone(fn.get("value"),
                                     f"Unit {u.get('Code')} function missing @value")
                self.assertIsNotNone(fn.get("Unit"),
                                     f"Unit {u.get('Code')} function missing @Unit")

    def test_celsius_definition(self):
        units = {u.get("Code"): u for u in DOC.units()}
        self.assertIn("Cel", units, "Celsius missing")
        cel = units["Cel"]
        self.assertEqual(cel.get("isMetric"), "yes",
                         "Celsius must be isMetric='yes'")
        # isSpecial is not present in source; it is added by ucum-winnow.xsl
        fn = cel.find("value/function")
        self.assertIsNotNone(fn, "Celsius must have a function element")
        self.assertEqual(fn.get("name"), "Cel",
                         "Celsius function name must be 'Cel'")
        self.assertEqual(fn.get("Unit"), "K",
                         "Celsius function unit must be 'K'")

    def test_avogadro_constant(self):
        units = {u.get("Code"): u for u in DOC.units()}
        mol = units.get("mol")
        self.assertIsNotNone(mol, "Mole unit missing")
        av = float(mol.find("value").get("value"))
        self.assertAlmostEqual(av, 6.02214076, places=5,
                               msg=f"Avogadro constant mismatch: {av}")

    def test_inch_is_2_54_cm(self):
        units = {u.get("Code"): u for u in DOC.units()}
        inch = units.get("[in_i]")
        self.assertIsNotNone(inch, "International inch missing")
        val = inch.find("value")
        self.assertIn("cm", val.get("Unit", ""),
                      f"Inch should reference cm, got {val.get('Unit')}")
        # 254e-2 = 2.54 exactly
        self.assertAlmostEqual(float(val.get("value")), 2.54, places=10,
                               msg=f"Inch value should be 2.54, got {val.get('value')}")

    def test_pi_value(self):
        units = {u.get("Code"): u for u in DOC.units()}
        pi = units.get("[pi]")
        self.assertIsNotNone(pi, "Pi unit missing")
        pi_val = float(pi.find("value").get("value"))
        self.assertAlmostEqual(pi_val, 3.14159265358979, places=12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
