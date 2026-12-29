# Limitations

- The content is experimental and synthetic; it does not provide a real calibration service.
- The `example.org` namespace is reserved for examples. It is not a registered persistent identifier or an official namespace.
- The Python implementation checks the documented local rules and is not a general-purpose unit system.
- RDF, OWL-RL, SHACL, Meta-SHACL, and SPARQL checks cover only the synthetic cases listed in the package.
- The engine checks exercise a positive graph, nine isolated negative cases, Meta-SHACL, and the demonstration query. They do not establish general consistency or cover every possible behavior.
- Numeric calculations are Python implementations checked against the documented oracles. They are not inferred by OWL-RL or SHACL.
- Spectral-density conversions require a defined integration quantity and preserve a specified integral. Dimensions alone do not establish equivalence between quantities.
- Converting A/W to V/W requires transimpedance. The uncertainty calculation assumes independent inputs and does not model correlations.
- Haze is represented as a synthetic operational ratio. A real application requires specified geometry, aperture, and convention.
- TRE is defined here as the relative percentage error between two example transmittance values.
- Point, range, tolerance, and bandwidth examples do not represent actual KCDB services or entries.
- The colorimetry demonstration requires identified observer and illuminant inputs; its identifiers are synthetic.
- The SPARQL query selects only nodes with `quantityKind`, `value`, `unit`, and `provenance`. The haze and dispersion fixtures do not contain `ex:value` and are therefore absent from the result table.
- The package does not claim CIE, SIDF, CCPR, BIPM, KCDB, or ISO/IEC 17025 conformance, or metrological traceability.
- Third-party dependencies retain their own licenses and are not included in the archive. Their wheel-file hashes are not asserted by this package.
- Validation results apply only to the exact archive identified by the SHA-256 recorded with the results.
