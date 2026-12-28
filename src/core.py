from decimal import Decimal, InvalidOperation
from math import gcd, isfinite, sqrt


def dec(value):
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("value must be decimal")
    if not result.is_finite():
        raise ValueError("value must be finite")
    return result


def nm_to_m(value):
    return dec(value) * Decimal("1e-9")


def convert_spectral_density(value, source_unit, target_unit):
    value = dec(value)
    if source_unit == target_unit:
        return value
    if (source_unit, target_unit) == ("per_nm", "per_m"):
        return value * Decimal("1e9")
    if (source_unit, target_unit) == ("per_m", "per_nm"):
        return value / Decimal("1e9")
    raise ValueError("unsupported density unit pair")


def responsivity_v_per_w(r_a_per_w, transimpedance_ohm, u_r_a=None, u_gain=None):
    r = dec(r_a_per_w)
    gain = dec(transimpedance_ohm)
    if gain <= 0:
        raise ValueError("transimpedance must be positive")
    result = r * gain
    if u_r_a is None and u_gain is None:
        return result, None
    if u_r_a is None or u_gain is None:
        raise ValueError("both standard uncertainties are required")
    ur = dec(u_r_a)
    ug = dec(u_gain)
    if ur < 0 or ug < 0:
        raise ValueError("standard uncertainties must be non-negative")
    uncertainty = Decimal(str(sqrt(float((gain * ur) ** 2 + (r * ug) ** 2))))
    return result, uncertainty


def validate_inconsistency(case):
    kind = case.get("kind")
    if kind == "inverse":
        return bool(case.get("explicit_mapping"))
    if kind == "definition":
        return bool(case.get("input_quantity") and case.get("output_quantity"))
    if kind == "density":
        return bool(case.get("denominator_unit") and case.get("integration_interval"))
    if kind == "spectral_dependence":
        return case.get("wavelength_nm") is not None and bool(case.get("spectral_role"))
    return False


def transmittance(value):
    value = dec(value)
    if value < 0 or value > 1:
        raise ValueError("fractional transmittance must be in [0, 1]")
    return value


def haze_ratio(diffuse, total, geometry):
    diffuse, total = dec(diffuse), dec(total)
    if not geometry or total <= 0 or diffuse < 0 or diffuse > total:
        raise ValueError("haze requires geometry and 0 <= diffuse <= total, total > 0")
    return diffuse / total


def directional_response(value, incident_direction, viewing_direction, geometry):
    value = dec(value)
    if value < 0 or not incident_direction or not viewing_direction or not geometry:
        raise ValueError("directional response requires non-negative value and geometry")
    return value


def chromaticity_xy(x, y, observer_id, illuminant_id):
    x, y = dec(x), dec(y)
    if not observer_id or not illuminant_id or x < 0 or y < 0 or x + y > 1:
        raise ValueError("chromaticity requires identifiers and x,y >= 0 with x+y <= 1")
    return x, y


def rational_exponent(numerator, denominator):
    numerator, denominator = int(numerator), int(denominator)
    if denominator == 0:
        raise ValueError("exponent denominator must be nonzero")
    if denominator < 0:
        numerator, denominator = -numerator, -denominator
    divisor = gcd(abs(numerator), denominator)
    return numerator // divisor, denominator // divisor


def service_parameter(record, expected_unit=None, expected_role=None):
    kind = record.get("kind")
    role = record.get("role")
    unit = record.get("unit")
    values = record.get("values")
    if kind not in {"point", "range", "tolerance", "bandwidth"}:
        raise ValueError("unsupported parameter kind")
    if not role or not unit or not isinstance(values, list):
        raise ValueError("role, unit, and values are required")
    if expected_role is not None and role != expected_role:
        raise ValueError("parameter role is incompatible with the declared field")
    expected_length = 2 if kind in {"range", "bandwidth"} else 1
    if len(values) != expected_length or record.get("field_cardinality") != 1:
        raise ValueError("parameter value shape or field cardinality is invalid")
    if expected_unit is not None and unit != expected_unit:
        raise ValueError("parameter unit is incompatible with the declared role")
    numbers = [dec(item) for item in values]
    if kind in {"range", "bandwidth"} and numbers[0] > numbers[1]:
        raise ValueError("interval lower bound exceeds upper bound")
    if kind in {"tolerance", "bandwidth"} and any(item < 0 for item in numbers):
        raise ValueError("tolerance and bandwidth must be non-negative")
    return True


def tre_percent(measured, reference):
    measured, reference = dec(measured), dec(reference)
    if reference == 0:
        raise ValueError("reference transmittance must be nonzero")
    return (measured - reference) / reference * Decimal("100")


def validate_legacy_shape(record):
    required = {"record_id", "provenance", "quantity_kind", "unit", "value", "standard_uncertainty", "geometry"}
    errors = []
    missing = required.difference(record)
    if missing:
        errors.append("missing fields: " + ", ".join(sorted(missing)))
    if record.get("provenance") != "synthetic_new":
        errors.append("provenance must be synthetic_new")
    if record.get("quantity_kind") != "regular_transmittance":
        errors.append("unsupported quantity_kind")
    unit = record.get("unit")
    if unit not in {"fraction", "percent"}:
        errors.append("unsupported unit")
    try:
        value = dec(record.get("value"))
    except ValueError:
        value = None
        errors.append("value is not a finite decimal")
    try:
        uncertainty = dec(record.get("standard_uncertainty"))
    except ValueError:
        uncertainty = None
        errors.append("standard_uncertainty is not a finite decimal")
    if uncertainty is not None and uncertainty < 0:
        errors.append("standard_uncertainty must be non-negative")
    upper = Decimal("1") if unit == "fraction" else Decimal("100")
    if value is not None and unit in {"fraction", "percent"} and not Decimal("0") <= value <= upper:
        errors.append("value is outside the declared unit domain")
    if not isinstance(record.get("geometry"), str) or not record.get("geometry", "").strip():
        errors.append("geometry must be a non-empty string")
    return errors
