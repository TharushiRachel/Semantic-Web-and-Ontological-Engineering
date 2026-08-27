#!/usr/bin/env python3
"""Parse the ontology, expand OWL-RL, run every competency question."""

import re
import sys
from pathlib import Path

from rdflib import Graph, Namespace
import owlrl

ROOT = Path(__file__).resolve().parents[1]
TTL = ROOT / "ontology" / "LankaPaddyAdvisor.ttl"
QFILE = ROOT / "sparql" / "competency_queries.rq"
OWL_OUT = ROOT / "ontology" / "LankaPaddyAdvisor.owl"

LP = Namespace("http://www.semanticweb.org/tharushirachel/ontologies/2026/LankaPaddyAdvisor#")
PREFIX = """
PREFIX :     <http://www.semanticweb.org/tharushirachel/ontologies/2026/LankaPaddyAdvisor#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl:  <http://www.w3.org/2002/07/owl#>
PREFIX rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX xsd:  <http://www.w3.org/2001/XMLSchema#>
"""


def parse_queries(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(
        r"# (CQ\d+)\.[\s\S]*?(SELECT[\s\S]*?)(?=\n# CQ\d+\.|\Z)", text
    ):
        out[m.group(1)] = m.group(2).strip()
    return out


def main() -> int:
    g = Graph()
    g.parse(TTL, format="turtle")
    raw = len(g)
    print(f"Parsed Turtle: {raw} triples")
    g.serialize(OWL_OUT, format="xml")
    print(f"Wrote RDF/XML {OWL_OUT} ({OWL_OUT.stat().st_size} bytes)")

    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    print(f"After OWL-RL: {len(g)} triples")

    queries = parse_queries(QFILE)
    print(f"Competency questions: {list(queries)}")
    failed = 0
    for cid, body in queries.items():
        try:
            rows = list(g.query(PREFIX + body))
        except Exception as exc:
            print(f"FAIL {cid}: {exc}")
            failed += 1
            continue
        print(f"{cid}: {len(rows)} row(s)")
        for row in rows[:8]:
            print("   ", [str(x) if x is not None else "" for x in row])
        if len(rows) == 0:
            print(f"WARN {cid} returned 0 rows")
    return failed


if __name__ == "__main__":
    sys.exit(main())
