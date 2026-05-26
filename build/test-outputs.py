#!/usr/bin/env python3
"""Validate generated UCUM output files for structural correctness and known values."""

import unittest
import xml.etree.ElementTree as ET
import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESSENCE = os.path.join(REPO_ROOT, "ucum-essence.xml")
CS_UNITS = os.path.join(REPO_ROOT, "ucum-cs.units")
CI_UNITS = os.path.join(REPO_ROOT, "ucum-ci.units")
UCUM_XML = os.path.join(REPO_ROOT, "ucum.xml")

ESSENCE_NS = "http://unitsofmeasure.org/ucum-essence"


def tag(local):
    return f"{{{ESSENCE_NS}}}{local}"


class TestEssenceStructure(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.tree = ET.parse(ESSENCE)
        cls.root = cls.tree.getroot()

    def test_root_version(self):
        self.assertEqual(self.root.get("version"), "2.2",
                         "ucum-essence.xml root must declare version 2.2")

    def test_prefix_count(self):
        prefixes = self.root.findall(tag("prefix"))
        self.assertEqual(len(prefixes), 24,
                         f"Expected 24 prefixes, got {len(prefixes)}")

    def test_base_unit_count(self):
        base_units = self.root.findall(tag("base-unit"))
        self.assertEqual(len(base_units), 7,
                         f"Expected 7 base units, got {len(base_units)}")

    def test_unit_count(self):
        units = self.root.findall(tag("unit"))
        self.assertEqual(len(units), 305,
                         f"Expected 305 units, got {len(units)}")

    def test_no_duplicate_unit_codes(self):
        # Only check for duplicates within <unit> elements.
        # Prefix codes intentionally overlap with unit codes (e.g. "m" = milli AND meter).
        # Two liter synonyms (l, L) and two IU synonyms ([iU], [IU]) intentionally share CODEs.
        known_ci_exceptions = {"L", "[IU]"}
        codes = [u.get("Code") for u in self.root.findall(tag("unit"))]
        dups = [c for c in set(codes) if codes.count(c) > 1]
        self.assertEqual(dups, [], f"Duplicate unit Code values in essence: {dups}")

        ci_codes = [u.get("CODE") for u in self.root.findall(tag("unit"))]
        ci_dups = {c for c in ci_codes if ci_codes.count(c) > 1} - known_ci_exceptions
        self.assertEqual(sorted(ci_dups), [],
                         f"Unexpected duplicate unit CODE values in essence: {sorted(ci_dups)}")

    def test_base_units_have_dim(self):
        for bu in self.root.findall(tag("base-unit")):
            self.assertIsNotNone(bu.get("dim"),
                                 f"Base unit {bu.get('Code')} missing dim attribute")

    def test_known_base_units(self):
        base_units = {bu.get("Code"): bu for bu in self.root.findall(tag("base-unit"))}
        self.assertIn("m", base_units, "Meter base unit missing")
        self.assertIn("s", base_units, "Second base unit missing")
        self.assertIn("g", base_units, "Gram base unit missing")
        self.assertIn("K", base_units, "Kelvin base unit missing")
        self.assertIn("C", base_units, "Coulomb base unit missing")
        self.assertIn("cd", base_units, "Candela base unit missing")
        self.assertIn("rad", base_units, "Radian base unit missing")

    def test_base_unit_dimensions(self):
        base_units = {bu.get("Code"): bu for bu in self.root.findall(tag("base-unit"))}
        self.assertEqual(base_units["m"].get("dim"), "L", "Meter dim must be L (length)")
        self.assertEqual(base_units["s"].get("dim"), "T", "Second dim must be T (time)")
        self.assertEqual(base_units["g"].get("dim"), "M", "Gram dim must be M (mass)")
        self.assertEqual(base_units["K"].get("dim"), "C", "Kelvin dim must be C (temperature)")

    def test_known_prefixes(self):
        prefixes = {p.get("Code"): p for p in self.root.findall(tag("prefix"))}
        expected = {
            "Y": "1e24", "Z": "1e21", "E": "1e18", "P": "1e15", "T": "1e12",
            "G": "1e9", "M": "1e6", "k": "1e3", "h": "1e2", "da": "1e1",
            "d": "1e-1", "c": "1e-2", "m": "1e-3", "u": "1e-6", "n": "1e-9",
            "p": "1e-12", "f": "1e-15", "a": "1e-18", "z": "1e-21", "y": "1e-24",
        }
        for code, value in expected.items():
            self.assertIn(code, prefixes, f"Prefix '{code}' missing")
            val_elem = prefixes[code].find(tag("value"))
            self.assertIsNotNone(val_elem, f"Prefix '{code}' missing value element")
            self.assertEqual(val_elem.get("value"), value,
                             f"Prefix '{code}' value mismatch: expected {value}")

    def test_celsius_is_special(self):
        units = {u.get("Code"): u for u in self.root.findall(tag("unit"))}
        self.assertIn("Cel", units, "Celsius unit missing")
        cel = units["Cel"]
        self.assertEqual(cel.get("isSpecial"), "yes", "Celsius must be isSpecial='yes'")
        self.assertEqual(cel.get("isMetric"), "yes", "Celsius must be isMetric='yes'")
        fn = cel.find(f"{tag('value')}/{tag('function')}")
        self.assertIsNotNone(fn, "Celsius value must contain a function element")
        self.assertEqual(fn.get("name"), "Cel", "Celsius function name must be 'Cel'")

    def test_units_have_property(self):
        for unit in self.root.findall(tag("unit")):
            prop = unit.find(tag("property"))
            self.assertIsNotNone(prop,
                                 f"Unit {unit.get('Code')} missing property element")

    def test_known_si_units_present(self):
        units = {u.get("Code") for u in self.root.findall(tag("unit"))}
        for code in ["Hz", "N", "Pa", "J", "W", "mol", "sr", "Bq", "Gy", "Sv",
                     "Cel", "lm", "lx", "Wb", "T", "H", "S"]:
            self.assertIn(code, units, f"SI unit '{code}' missing from essence")

    def test_avogadro_constant(self):
        units = {u.get("Code"): u for u in self.root.findall(tag("unit"))}
        self.assertIn("mol", units, "Mole unit missing")
        mol = units["mol"]
        val = mol.find(tag("value"))
        self.assertIsNotNone(val, "Mole missing value element")
        av = float(val.get("value"))
        self.assertAlmostEqual(av, 6.02214076, places=5,
                               msg=f"Avogadro constant mismatch: {av}")

    def test_pi_constant(self):
        units = {u.get("Code"): u for u in self.root.findall(tag("unit"))}
        self.assertIn("[pi]", units, "Pi unit missing")
        pi_val = float(units["[pi]"].find(tag("value")).get("value"))
        self.assertAlmostEqual(pi_val, 3.14159265358979, places=12,
                               msg=f"Pi value mismatch: {pi_val}")

    def test_inch_value(self):
        units = {u.get("Code"): u for u in self.root.findall(tag("unit"))}
        self.assertIn("[in_i]", units, "International inch missing")
        inch = units["[in_i]"]
        # [in_i] is defined as 254e-2 cm = 2.54 cm exactly
        val = inch.find(tag("value"))
        self.assertIsNotNone(val)
        self.assertIn("cm", val.get("Unit", ""),
                      f"Inch unit reference should be in cm, got {val.get('Unit')}")


class TestCsUnitsFile(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(CS_UNITS, encoding="utf-8") as f:
            cls.lines = f.readlines()
        cls.non_comment = [l.rstrip() for l in cls.lines if not l.startswith("#")]

    def test_first_line_is_case_sensitive(self):
        self.assertEqual(self.non_comment[0], "case sensitive",
                         "First non-comment line must be 'case sensitive'")

    def test_prefix_count(self):
        prefixes = [l for l in self.non_comment if l.startswith("prefix ")]
        self.assertEqual(len(prefixes), 24,
                         f"Expected 24 prefix lines, got {len(prefixes)}")

    def test_base_unit_count(self):
        bases = [l for l in self.non_comment if l.startswith("base ")]
        self.assertEqual(len(bases), 7,
                         f"Expected 7 base lines, got {len(bases)}")

    def test_unit_line_count(self):
        unit_lines = [l for l in self.non_comment
                      if l and not l.startswith("prefix ")
                      and not l.startswith("base ")
                      and not l.startswith("case ")
                      and not l.startswith("dimensions ")]
        self.assertEqual(len(unit_lines), 305,
                         f"Expected 305 unit lines, got {len(unit_lines)}")

    def test_base_units_present(self):
        bases = {l.split()[1] for l in self.non_comment if l.startswith("base ")}
        for code in ["m", "s", "g", "rad", "K", "C", "cd"]:
            self.assertIn(code, bases, f"Base unit '{code}' missing from cs.units")

    def test_key_prefixes_present(self):
        prefixes = {}
        for l in self.non_comment:
            if l.startswith("prefix "):
                parts = l.split()
                prefixes[parts[1]] = parts[2]
        self.assertEqual(prefixes.get("k"), "1e3", "kilo prefix value wrong")
        self.assertEqual(prefixes.get("m"), "1e-3", "milli prefix value wrong")
        self.assertEqual(prefixes.get("u"), "1e-6", "micro prefix value wrong")
        self.assertEqual(prefixes.get("n"), "1e-9", "nano prefix value wrong")
        self.assertEqual(prefixes.get("G"), "1e9", "giga prefix value wrong")
        self.assertEqual(prefixes.get("M"), "1e6", "mega prefix value wrong")

    def test_inch_definition(self):
        inch_lines = [l for l in self.non_comment if l.startswith("[in_i]")]
        self.assertTrue(inch_lines, "International inch not found in cs.units")
        # [in_i] = 254e-2 cm nonmetric
        self.assertIn("254e-2", inch_lines[0],
                      f"Inch conversion value wrong: {inch_lines[0]}")
        self.assertIn("cm", inch_lines[0],
                      f"Inch unit reference should be cm: {inch_lines[0]}")

    def test_percent_present(self):
        pct = [l for l in self.non_comment if l.startswith("% ")]
        self.assertTrue(pct, "Percent unit missing from cs.units")

    def test_celsius_present(self):
        cel = [l for l in self.non_comment if l.startswith("Cel ")]
        self.assertTrue(cel, "Celsius unit missing from cs.units")


class TestCiUnitsFile(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        with open(CI_UNITS, encoding="utf-8") as f:
            cls.lines = f.readlines()
        cls.non_comment = [l.rstrip() for l in cls.lines if not l.startswith("#")]

    def test_first_line_is_case_insensitive(self):
        self.assertEqual(self.non_comment[0], "case insensitive",
                         "First non-comment line must be 'case insensitive'")

    def test_prefix_count(self):
        prefixes = [l for l in self.non_comment if l.startswith("prefix ")]
        self.assertEqual(len(prefixes), 24,
                         f"Expected 24 prefix lines, got {len(prefixes)}")

    def test_base_unit_count(self):
        bases = [l for l in self.non_comment if l.startswith("base ")]
        self.assertEqual(len(bases), 7,
                         f"Expected 7 base lines, got {len(bases)}")

    def test_base_units_uppercase(self):
        bases = {l.split()[1] for l in self.non_comment if l.startswith("base ")}
        for code in ["M", "S", "G", "RAD", "K", "C", "CD"]:
            self.assertIn(code, bases,
                          f"Base unit CODE '{code}' missing from ci.units")

    def test_key_prefix_uppercase(self):
        prefixes = {}
        for l in self.non_comment:
            if l.startswith("prefix "):
                parts = l.split()
                prefixes[parts[1]] = parts[2]
        self.assertIn("K", prefixes, "kilo prefix (K) missing from ci.units")
        self.assertIn("MA", prefixes, "mega prefix (MA) missing from ci.units")
        self.assertIn("GA", prefixes, "giga prefix (GA) missing from ci.units")

    def test_unit_codes_are_uppercase(self):
        # [degR] and [degRe] have CODE="[degR]"/"[degRe]" in ucum-source.xml — known source anomaly.
        known_lowercase_exceptions = {"[degR]", "[degRe]"}
        violations = []
        for l in self.non_comment:
            if not l or l.startswith("#") or l.startswith("case ") \
                    or l.startswith("dimensions ") or l.startswith("prefix ") \
                    or l.startswith("base "):
                continue
            code = l.split("=")[0].strip() if "=" in l else l.split()[0]
            if code != code.upper() and code not in known_lowercase_exceptions:
                violations.append(code)
        self.assertEqual(violations, [],
                         f"Unexpected non-uppercase codes in ci.units: {violations}")


class TestUcumXml(unittest.TestCase):

    def test_well_formed(self):
        try:
            ET.parse(UCUM_XML)
        except ET.ParseError as e:
            self.fail(f"ucum.xml is not well-formed XML: {e}")

    def test_version_present(self):
        tree = ET.parse(UCUM_XML)
        root = tree.getroot()
        version_elem = root.find(".//{*}version")
        if version_elem is None:
            version_elem = root.find(".//version")
        self.assertIsNotNone(version_elem, "ucum.xml missing <version> element")
        self.assertEqual(version_elem.text.strip(), "2.2",
                         f"ucum.xml version should be 2.2, got {version_elem.text!r}")


class TestEssenceConsistencyWithUnitsFiles(unittest.TestCase):
    """Cross-validate that ucum-essence.xml and ucum-cs.units agree on key facts."""

    @classmethod
    def setUpClass(cls):
        tree = ET.parse(ESSENCE)
        cls.root = tree.getroot()
        with open(CS_UNITS, encoding="utf-8") as f:
            cls.cs_lines = [l.rstrip() for l in f if not l.startswith("#")]

    def _cs_unit_codes(self):
        codes = set()
        for l in self.cs_lines:
            if l and not l.startswith("prefix ") and not l.startswith("base ") \
                    and not l.startswith("case ") and not l.startswith("dimensions "):
                code = l.split("=")[0].strip() if "=" in l else l.split()[0]
                if code:
                    codes.add(code)
        return codes

    def test_unit_counts_match(self):
        essence_count = len(self.root.findall(tag("unit")))
        cs_codes = self._cs_unit_codes()
        self.assertEqual(essence_count, len(cs_codes),
                         f"Unit count mismatch: essence={essence_count}, cs.units={len(cs_codes)}")

    def test_prefix_counts_match(self):
        essence_count = len(self.root.findall(tag("prefix")))
        cs_prefixes = [l for l in self.cs_lines if l.startswith("prefix ")]
        self.assertEqual(essence_count, len(cs_prefixes),
                         f"Prefix count mismatch: essence={essence_count}, cs.units={len(cs_prefixes)}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
