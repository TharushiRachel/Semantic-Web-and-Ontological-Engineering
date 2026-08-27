#!/usr/bin/env python3
"""LankaPaddy Advisor — ontology-backed advisory demo (bonus frontend)."""

from __future__ import annotations

import re
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_from_directory
from rdflib import Graph, Namespace, RDF, RDFS, OWL
from rdflib.namespace import XSD
import owlrl

ROOT = Path(__file__).resolve().parents[1]
TTL = ROOT / "ontology" / "LankaPaddyAdvisor.ttl"
QUERIES = ROOT / "sparql" / "competency_queries.rq"

LP = Namespace("http://www.semanticweb.org/tharushirachel/ontologies/2026/LankaPaddyAdvisor#")

PREFIX = """
PREFIX :     <http://www.semanticweb.org/tharushirachel/ontologies/2026/LankaPaddyAdvisor#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX owl:  <http://www.w3.org/2002/07/owl#>
PREFIX rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX xsd:  <http://www.w3.org/2001/XMLSchema#>
"""

CQ_TITLES = {
    "CQ1": "Dry Zone × Maha varieties (defined class MahaDryZoneVariety)",
    "CQ2": "Diagnose from diamond-leaf lesion AND neck rot",
    "CQ3": "Plots in North Central Province (transitive locatedIn)",
    "CQ4": "High-risk dry-zone plots and their farmers",
    "CQ5": "Sinhala name and yield of Bg 352",
    "CQ6": "Adjacent plots (symmetric adjacentTo) — pest spread",
    "CQ7": "Growth stages that precede Heading (asymmetric precedes)",
    "CQ8": "Rainfed varieties for the Intermediate zone",
    "CQ9": "Blast-affected plots and treatments",
    "CQ10": "Severe pest infestations",
    "CQ11": "Tank-mix interaction warnings (symmetric interactsWith)",
    "CQ12": "Agricultural officer coverage",
}


def load_graph() -> Graph:
    g = Graph()
    g.parse(TTL, format="turtle")
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    g.bind("", LP)
    g.bind("rdfs", RDFS)
    g.bind("owl", OWL)
    g.bind("xsd", XSD)
    return g


def parse_queries(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    out: dict[str, str] = {}
    for m in re.finditer(
        r"# (CQ\d+)\.[\s\S]*?(SELECT[\s\S]*?)(?=\n# CQ\d+\.|\Z)", text
    ):
        out[m.group(1)] = m.group(2).strip()
    return out


GRAPH = load_graph()
QUERY_MAP = parse_queries(QUERIES)

app = Flask(__name__)


def rows_of(query: str) -> tuple[list[str], list[dict]]:
    q = PREFIX + "\n" + query
    result = GRAPH.query(q)
    vars_ = [str(v) for v in result.vars]
    rows = []
    for row in result:
        rows.append({v: ("" if row[v] is None else str(row[v])) for v in vars_})
    return vars_, rows


def local(uri: str) -> str:
    return uri.split("#")[-1] if "#" in uri else uri


@app.route("/slides")
def slides():
    return send_from_directory(ROOT / "slides", "slides.html")


@app.route("/")
def index():
    return render_template(
        "index.html",
        competency=[{"id": k, "title": CQ_TITLES[k]} for k in sorted(QUERY_MAP, key=lambda x: int(x[2:]))],
    )


@app.route("/api/query/<cq_id>")
def api_query(cq_id: str):
    cq_id = cq_id.upper()
    if cq_id not in QUERY_MAP:
        return jsonify({"error": "unknown competency question"}), 404
    vars_, rows = rows_of(QUERY_MAP[cq_id])
    return jsonify({"id": cq_id, "title": CQ_TITLES.get(cq_id, cq_id), "sparql": QUERY_MAP[cq_id], "vars": vars_, "rows": rows})


@app.route("/api/diagnose", methods=["POST"])
def api_diagnose():
    symptoms = request.json.get("symptoms") or []
    if not symptoms:
        return jsonify({"disorders": []})
    values = " ".join(f":{local(s)}" for s in symptoms)
    extra_filter = ""
    if len(symptoms) >= 2:
        extra_filter = f"FILTER NOT EXISTS {{ ?other :hasSymptom {values.split()[0]} . FILTER(?other != ?disorder) }}"
    query = f"""
    SELECT DISTINCT ?disorder ?dlabel ?treatment ?tlabel (COUNT(DISTINCT ?matched) AS ?hits)
    WHERE {{
      ?disorder :hasSymptom ?matched ;
                rdfs:label ?dlabel ;
                :treatedWith ?treatment .
      ?treatment rdfs:label ?tlabel .
      VALUES ?matched {{ {values} }}
      FILTER (lang(?dlabel) = "en" && lang(?tlabel) = "en")
    }}
    GROUP BY ?disorder ?dlabel ?treatment ?tlabel
    ORDER BY DESC(?hits) ?dlabel
    """
    vars_, rows = rows_of(query)
    _ = extra_filter  # kept as documentation of an alternative stricter match
    return jsonify({"vars": vars_, "rows": rows})


@app.route("/api/recommend")
def api_recommend():
    zone = request.args.get("zone", "DryZone")
    season = request.args.get("season", "Maha")
    water = request.args.get("water", "")
    water_pat = f"; :suitedToWater :{local(water)}" if water else ""
    query = f"""
    SELECT ?variety ?label ?sinhala ?days ?yield
    WHERE {{
      ?variety a :RiceVariety ;
               :recommendedFor :{local(zone)} ;
               :suitedToSeason :{local(season)}
               {water_pat} ;
               rdfs:label ?label ;
               :sinhalaName ?sinhala ;
               :durationDays ?days ;
               :yieldPotentialTPerHa ?yield .
      FILTER (lang(?label) = "en")
    }}
    ORDER BY DESC(?yield)
    """
    vars_, rows = rows_of(query)
    return jsonify({"vars": vars_, "rows": rows})


@app.route("/api/symptoms")
def api_symptoms():
    vars_, rows = rows_of(
        """
        SELECT ?s ?label WHERE {
          ?s a :Symptom ; rdfs:label ?label .
          FILTER (lang(?label) = "en")
        } ORDER BY ?label
        """
    )
    return jsonify({"vars": vars_, "rows": rows})


@app.route("/api/stats")
def api_stats():
    def count(q: str) -> int:
        return int(list(GRAPH.query(PREFIX + q))[0][0])

    return jsonify(
        {
            "triples": len(GRAPH),
            "classes": count("SELECT (COUNT(DISTINCT ?c) AS ?n) WHERE { ?c a owl:Class }"),
            "objectProperties": count(
                "SELECT (COUNT(DISTINCT ?p) AS ?n) WHERE { ?p a owl:ObjectProperty }"
            ),
            "datatypeProperties": count(
                "SELECT (COUNT(DISTINCT ?p) AS ?n) WHERE { ?p a owl:DatatypeProperty }"
            ),
            "individuals": count(
                "SELECT (COUNT(DISTINCT ?i) AS ?n) WHERE { ?i a owl:NamedIndividual }"
            ),
        }
    )


if __name__ == "__main__":
    print(f"Loaded {len(GRAPH)} triples from {TTL}")
    app.run(host="0.0.0.0", port=5050, debug=False)
