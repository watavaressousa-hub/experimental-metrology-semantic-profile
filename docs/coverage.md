# Synthetic coverage for S01 through S07

| Axis | Implementation or fixture | Local checks | Boundary |
|---|---|---|---|
| S01 | nm/m conversion and spectral density per nm/per m in `src/core.py` | 500 nm = 5e-7 m; 5 per nm = 5e9 per m; integral over 2 nm = 10; incompatible unit pair rejected | Requires a defined quantity and integration domain |
| S02 | A/W to V/W relation using transimpedance and independent uncertainty propagation | 0.002 A/W × 1e6 ohm = 2000 V/W; calculated uncertainty = sqrt(500) V/W; missing, zero, or negative gain rejected | Does not convert reading/W without a definition. Fixture uncertainties are independent examples and are not asserted to equal the calculated uncertainty |
| S03 | Four synthetic inconsistency classes | Inverse mapping, definition, density, and spectral dependence, each requiring evidence | Examples do not reproduce external categories or values |
| S04 | Transmittance, operational haze, directional response, and chromaticity coordinates | Range 0 to 1; haze 0.07/1.00; zero total and diffuse greater than total rejected; directions, geometry, observer, and illuminant required; x+y>1 rejected | Real definitions and conditions depend on the measurement method |
| S05 | Normalized rational exponent | -2/-4 normalizes to 1/2; zero denominator rejected; SHACL rejects an invalid denominator | Does not change an official property or datatype |
| S06 | Point, range, tolerance, and bandwidth | Point 532 nm, range 400 to 700 nm, and tolerance/bandwidth examples; incompatible cardinality, unit, and role rejected | Does not represent a KCDB catalogue |
| S07 | Turtle profile, OWL-RL, pySHACL, Meta-SHACL, SPARQL constraints, query, and TRE calculation | Four Turtle files parsed; positive graph conforms; nine isolated negative cases rejected; malformed SHACL control rejected; query returns seven records unchanged before and after OWL-RL; TRE 0.80/0.78 = 2.564% and 0.82/0.80 = 2.500% | Synthetic demonstration; does not prove general scientific, institutional, or normative conformance |

The Python tests check local calculation functions and rules. The engine suite evaluates each negative case in a fresh graph and runs SHACL with `meta_shacl=True`. The SPARQL demonstration returns only synthetic measurements with `quantityKind`, `value`, `unit`, and `provenance`; haze and dispersion are excluded because those fixtures do not provide `value`. A validation report should identify the exact archive SHA-256 it covers.
