"""Run isolated RDF, OWL-RL, SHACL, Meta-SHACL, and SPARQL checks.

Inputs are the package Turtle, SHACL, and SPARQL files. Outputs are a concise
console summary and an optional JSON report outside the candidate tree. Example:
python scripts/run_engine_checks.py --json-out evidence/engine.json
"""

import argparse
import contextlib
import io
import json
from pathlib import Path
import sys
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
EX = "https://example.org/tg15/profile/v0.1/"
SH = "http://www.w3.org/ns/shacl#"
RDF = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"


def _utc_now():
    return datetime.now(timezone.utc).isoformat()


def _result_rows(report_graph):
    from rdflib import Namespace

    sh = Namespace(SH)
    rows = []
    for node in report_graph.subjects(sh.resultSeverity, None):
        row = {}
        for field in (sh.focusNode, sh.resultPath, sh.sourceShape,
                      sh.sourceConstraintComponent, sh.resultSeverity,
                      sh.resultMessage):
            values = sorted((str(value) for value in report_graph.objects(node, field)))
            if values:
                row[str(field).rsplit("#", 1)[-1]] = values
        rows.append(row)
    return rows


def _validate(data_graph, shapes_graph, validate, meta_shacl=True):
    conforms, report_graph, report_text = validate(
        data_graph,
        shacl_graph=shapes_graph,
        inference="none",
        meta_shacl=meta_shacl,
        advanced=True,
        debug=False,
    )
    return bool(conforms), _result_rows(report_graph), str(report_text)


def _load_graphs(root, Graph):
    files = sorted(root.rglob("*.ttl"))
    parsed = {}
    for path in files:
        graph = Graph()
        graph.parse(path, format="turtle")
        parsed[str(path.relative_to(root)).replace("\\", "/")] = {
            "triples": len(graph),
            "graph": graph,
        }
    ontology = Graph()
    ontology.parse(root / "ontology/profile.ttl", format="turtle")
    shapes = Graph()
    shapes.parse(root / "shapes/profile.shacl.ttl", format="turtle")
    positive = Graph()
    positive.parse(root / "examples/synthetic/positive.ttl", format="turtle")
    negative = Graph()
    negative.parse(root / "examples/synthetic/negative.ttl", format="turtle")
    return files, parsed, ontology, shapes, positive, negative


def _query_bindings(graph, query_text):
    rows = []
    for row in graph.query(query_text):
        rows.append({name: str(value) for name, value in row.asdict().items()})
    rows.sort(key=lambda row: row.get("measurement", ""))
    return rows


def _malformed_meta_control(Graph, validate):
    data = Graph()
    data.parse(data="@prefix ex: <https://example.org/tg15/profile/v0.1/> . ex:x ex:p 1 .", format="turtle")
    malformed = Graph()
    malformed.parse(data=(
        "@prefix sh: <http://www.w3.org/ns/shacl#> .\n"
        "@prefix ex: <https://example.org/tg15/profile/v0.1/> .\n"
        "ex:Broken a sh:NodeShape ; sh:targetNode ex:x ; "
        "sh:property [ sh:path \"not-an-IRI\" ; sh:minCount -1 ] ."
    ), format="turtle")
    captured = io.StringIO()
    try:
        with contextlib.redirect_stdout(captured), contextlib.redirect_stderr(captured):
            conforms, _, report = _validate(data, malformed, validate, meta_shacl=True)
        return {"rejected": not conforms, "outcome": "nonconforming" if not conforms else "unexpectedly_conforming",
                "report_excerpt": (captured.getvalue() + report)[:1800]}
    except Exception as exc:  # Meta-SHACL may raise a validation exception by design.
        message = captured.getvalue() + str(exc)
        return {"rejected": True, "outcome": "rejected_by_exception",
                "exception_type": type(exc).__name__, "message": message[:1800]}


def run(root=ROOT):
    try:
        from rdflib import Graph, Namespace, RDF
        from owlrl import DeductiveClosure, OWLRL_Semantics
        from pyshacl import validate
    except ImportError as exc:
        return {"status": "NOT_RUN", "reason": str(exc)}, 3

    root = Path(root).resolve()
    started = _utc_now()
    try:
        files, parsed, ontology, shapes, positive, negative = _load_graphs(root, Graph)
    except Exception as exc:
        return {"status": "FAIL", "phase": "turtle_parse", "error": repr(exc)}, 1

    report = {
        "status": "PASS",
        "started_utc": started,
        "candidate_root": str(root),
        "parsed_turtle": [{"path": str(path.relative_to(root)).replace("\\", "/"), "triples": parsed[str(path.relative_to(root)).replace("\\", "/")]["triples"]} for path in files],
        "ontology_triples": len(ontology),
        "shapes_triples": len(shapes),
        "positive_triples_before": len(positive),
        "negative_triples_before": len(negative),
        "checks": {},
    }

    positive_graph = positive + ontology
    positive_before_count = len(positive_graph)
    conforms, rows, text = _validate(positive_graph, shapes, validate, meta_shacl=True)
    report["checks"]["positive_meta_shacl"] = {
        "status": "PASS" if conforms else "FAIL", "conforms": conforms,
        "results": rows, "report_text": text[:4000],
    }
    if not conforms:
        report["status"] = "FAIL"

    query_text = (root / "queries/synthetic-measurements.rq").read_text(encoding="utf-8")
    pre_inference = _query_bindings(positive + ontology, query_text)
    inferred_graph = positive + ontology
    triples_before_inference = len(inferred_graph)
    DeductiveClosure(OWLRL_Semantics).expand(inferred_graph)
    inferred_triples = len(inferred_graph)
    post_inference = _query_bindings(inferred_graph, query_text)
    expected_ids = {
        EX + "sample", EX + "directional", EX + "color", EX + "densityPerNm",
        EX + "densityPerM", EX + "currentResponse", EX + "voltageResponse",
    }
    actual_ids = {row.get("measurement") for row in pre_inference}
    query_ok = len(pre_inference) == 7 and actual_ids == expected_ids and pre_inference == post_inference
    measurement_types = sorted(
        str(subject) for subject in inferred_graph.subjects(RDF.type, Namespace(EX).Measurement)
    )
    report["checks"]["owlrl_and_sparql_demo"] = {
        "status": "PASS" if query_ok and inferred_triples > triples_before_inference else "FAIL",
        "triples_before_inference": triples_before_inference,
        "triples_after_inference": inferred_triples,
        "measurement_type_subjects_after_inference": measurement_types,
        "query_before_inference": pre_inference,
        "query_after_inference": post_inference,
        "expected_result_count": 7,
        "actual_result_count": len(pre_inference),
        "query_results_equal_before_after": pre_inference == post_inference,
    }
    if report["checks"]["owlrl_and_sparql_demo"]["status"] != "PASS":
        report["status"] = "FAIL"

    individual_cases = {
        "badTransmittance": "http://www.w3.org/ns/shacl#MaxInclusiveConstraintComponent",
        "badHaze": "http://www.w3.org/ns/shacl#SPARQLConstraintComponent",
        "badVoltageResponsivity": "http://www.w3.org/ns/shacl#SPARQLConstraintComponent",
        "badVoltageZeroGain": "http://www.w3.org/ns/shacl#SPARQLConstraintComponent",
        "badVoltageNegativeGain": "http://www.w3.org/ns/shacl#SPARQLConstraintComponent",
        "badInversion": None,
        "badRange": "http://www.w3.org/ns/shacl#SPARQLConstraintComponent",
        "badExponent": None,
        "badColor": "http://www.w3.org/ns/shacl#SPARQLConstraintComponent",
    }
    individual_results = {}
    for local_name, required_component in individual_cases.items():
        subject = Namespace(EX)[local_name]
        isolated = Graph()
        isolated += ontology
        case_graph = Graph()
        for triple in negative.triples((subject, None, None)):
            case_graph.add(triple)
        isolated += case_graph
        case_conforms, case_rows, case_text = _validate(isolated, shapes, validate, meta_shacl=True)
        observed_components = sorted({component for row in case_rows
                                      for component in row.get("sourceConstraintComponent", [])})
        component_ok = required_component is None or required_component in observed_components
        case_ok = (not case_conforms) and component_ok
        individual_results[local_name] = {
            "status": "PASS" if case_ok else "FAIL",
            "conforms": case_conforms,
            "required_constraint_component": required_component,
            "observed_constraint_components": observed_components,
            "results": case_rows,
            "report_text": case_text[:2500],
        }
        if not case_ok:
            report["status"] = "FAIL"
    report["checks"]["isolated_negative_cases"] = individual_results

    malformed_control = _malformed_meta_control(Graph, validate)
    malformed_control["status"] = "PASS" if malformed_control["rejected"] else "FAIL"
    report["checks"]["malformed_meta_shacl_control"] = malformed_control
    if not malformed_control["rejected"]:
        report["status"] = "FAIL"

    report["checks"]["source_graph_immutability"] = {
        "status": "PASS" if len(positive) == report["positive_triples_before"] and len(positive_graph) == positive_before_count else "FAIL",
        "positive_source_triples_after_checks": len(positive),
        "positive_source_triples_before_checks": report["positive_triples_before"],
    }
    report["ended_utc"] = _utc_now()
    return report, 0 if report["status"] == "PASS" else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run isolated RDF engine and SHACL checks.")
    parser.add_argument("--root", type=Path, default=ROOT, help="candidate directory (default: package root)")
    parser.add_argument("--json-out", type=Path, help="write machine-readable JSON outside the candidate")
    args = parser.parse_args(argv)
    report, code = run(args.root)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("RDF engine validation:", report.get("status"), "checks:", len(report.get("checks", {})))
    for key, value in report.get("checks", {}).items():
        print(key + ":", value.get("status", "RECORDED"))
    if code != 0:
        print(json.dumps(report, indent=2, ensure_ascii=False)[:12000])
    return code


if __name__ == "__main__":
    raise SystemExit(main())
