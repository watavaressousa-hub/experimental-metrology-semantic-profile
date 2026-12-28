import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from core import (chromaticity_xy, convert_spectral_density, dec, directional_response,
                  haze_ratio, nm_to_m, rational_exponent, responsivity_v_per_w,
                  service_parameter, transmittance, tre_percent, validate_inconsistency,
                  validate_legacy_shape)


class CoreTests(unittest.TestCase):
    def test_s01_nm_to_m(self):
        self.assertEqual(nm_to_m(500), Decimal("5.00E-7"))

    def test_s01_density_integral_conserved(self):
        per_m = convert_spectral_density(5, "per_nm", "per_m")
        self.assertEqual(per_m * nm_to_m(2), Decimal("1.00E+1"))

    def test_s01_bad_unit_pair(self):
        with self.assertRaises(ValueError):
            convert_spectral_density(1, "per_nm", "per_second")

    def test_s02_transimpedance_and_uncertainty(self):
        value, uncertainty = responsivity_v_per_w("0.002", "1000000", "0.00001", "10000")
        self.assertEqual(value, Decimal("2000.000"))
        self.assertAlmostEqual(float(uncertainty), 500 ** 0.5, places=6)

    def test_s02_missing_gain_is_not_conversion(self):
        for gain in ("0", "-1000000"):
            with self.subTest(gain=gain), self.assertRaises(ValueError):
                responsivity_v_per_w("0.002", gain)

    def test_s03_all_four_classes_require_evidence(self):
        good = [
            {"kind":"inverse","explicit_mapping":"R_A_to_R_V"},
            {"kind":"definition","input_quantity":"current","output_quantity":"voltage"},
            {"kind":"density","denominator_unit":"nm","integration_interval":[400,700]},
            {"kind":"spectral_dependence","wavelength_nm":532,"spectral_role":"sampled"}
        ]
        bad = [
            {"kind":"inverse"}, {"kind":"definition","input_quantity":"current"},
            {"kind":"density","denominator_unit":"nm"},
            {"kind":"spectral_dependence","spectral_role":"sampled"}
        ]
        self.assertTrue(all(validate_inconsistency(item) for item in good))
        self.assertFalse(any(validate_inconsistency(item) for item in bad))

    def test_s04_transmittance_and_haze(self):
        self.assertEqual(transmittance("0.82"), Decimal("0.82"))
        self.assertEqual(haze_ratio("0.07", "1.00", "SYN-APERTURE"), Decimal("0.07"))

    def test_s04_transmittance_rejects_outside_unit_interval(self):
        for value in ("-0.01", "1.01"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                transmittance(value)

    def test_s04_haze_rejects_diffuse_above_total(self):
        with self.assertRaises(ValueError):
            haze_ratio("1.2", "1.0", "SYN-APERTURE")
        with self.assertRaises(ValueError):
            haze_ratio("0.0", "0.0", "SYN-APERTURE")

    def test_s04_direction_and_color_context(self):
        self.assertEqual(directional_response("0.12", "in-0", "out-30", "SYN-GEOMETRY"), Decimal("0.12"))
        self.assertEqual(chromaticity_xy("0.31", "0.33", "SYN-OBSERVER", "SYN-ILLUMINANT"), (Decimal("0.31"), Decimal("0.33")))

    def test_s04_color_rejects_missing_context(self):
        with self.assertRaises(ValueError):
            chromaticity_xy("0.31", "0.33", "", "SYN-ILLUMINANT")
        with self.assertRaises(ValueError):
            chromaticity_xy("0.70", "0.50", "SYN-OBSERVER", "SYN-ILLUMINANT")

    def test_s05_rational_normalization(self):
        self.assertEqual(rational_exponent(-2, -4), (1, 2))

    def test_s05_zero_denominator_rejected(self):
        with self.assertRaises(ValueError):
            rational_exponent(-1, 0)

    def test_s06_point_and_range(self):
        self.assertTrue(service_parameter({"kind":"point","role":"wavelength","unit":"nm","values":[532],"field_cardinality":1}, "nm"))
        self.assertTrue(service_parameter({"kind":"range","role":"interval","unit":"nm","values":[400,700],"field_cardinality":1}, "nm"))

    def test_s06_inverted_interval_rejected(self):
        with self.assertRaises(ValueError):
            service_parameter({"kind":"range","role":"interval","unit":"nm","values":[700,400],"field_cardinality":1})

    def test_s06_cardinality_and_unit_rejected(self):
        with self.assertRaises(ValueError):
            service_parameter({"kind":"point","role":"wavelength","unit":"nm","values":[532,533],"field_cardinality":1})
        with self.assertRaises(ValueError):
            service_parameter({"kind":"point","role":"wavelength","unit":"s","values":[532],"field_cardinality":1}, "nm")
        with self.assertRaises(ValueError):
            service_parameter({"kind":"point","role":"wavelength_interval","unit":"nm","values":[532],"field_cardinality":1}, "nm", "wavelength")

    def test_s07_tre_definition(self):
        self.assertEqual(tre_percent("0.80", "0.78").quantize(Decimal("0.001")), Decimal("2.564"))

    def test_s07_integrated_measurement_bounds(self):
        t = transmittance("0.82")
        h = haze_ratio("0.07", "1.00", "SYN-APERTURE")
        self.assertGreater(t, h)
        self.assertEqual(tre_percent(t, "0.80"), Decimal("2.500"))

    def test_s07_tre_rejects_zero_reference(self):
        with self.assertRaises(ValueError):
            tre_percent("0.82", "0")

    def test_regression_synthetic_record_valid(self):
        record = {"record_id":"SYN-1","provenance":"synthetic_new","quantity_kind":"regular_transmittance","unit":"fraction","value":"0.25","standard_uncertainty":"0.002","geometry":"SYN-G"}
        self.assertEqual(validate_legacy_shape(record), [])

    def test_regression_synthetic_record_invalid(self):
        record = {"record_id":"SYN-2","provenance":"external","quantity_kind":"regular_transmittance","unit":"fraction","value":"1.2","standard_uncertainty":"-0.1","geometry":"SYN-G"}
        errors = validate_legacy_shape(record)
        self.assertGreaterEqual(len(errors), 3)


if __name__ == "__main__":
    unittest.main()
