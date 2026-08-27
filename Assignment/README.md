# LankaPaddy Advisor — assignment submission

**Module:** IT 5402 / IT 5422 Semantic Web and Ontological Engineering  
**Student:** Tharushi Rachel  
**Due:** Sunday 30 August 2026, midnight  
**Copy this folder to:** `D:\MSC\SEM 4\Semantic Web and Ontological Engineering\Assignment`

Application ontology + SPARQL + Python demo for a **Sri Lankan paddy (rice) advisory system**. A farmer describes a plot and field symptoms; the knowledge base recommends RRDI varieties, diagnoses pests/diseases and proposes treatments — with explanations, not a black-box score.

This matches the brief from Lecture 10: an **application ontology** in a **local Sri Lankan domain**, covering primitives, defined classes, property characteristics, value partitions, SPARQL competency questions, a short demo, and an optional frontend.

---

## What to upload

| Item | File |
| --- | --- |
| Working ontology (open in Protégé) | `ontology/LankaPaddyAdvisor.ttl` or `ontology/LankaPaddyAdvisor.owl` |
| SPARQL competency questions | `sparql/competency_queries.rq` |
| Short slides | `slides/slides.html` (open in a browser) |
| 3-minute video script | `VIDEO_SCRIPT.md` (read this while screen-recording Protégé + the demo) |
| Silent walkthrough (slides + UI, 2:46) | `demo_video/LankaPaddy-Advisor-demo.mp4` — **re-record with your voice** using the script; the lecturer asked you to explain classes and properties |
| Bonus Python frontend | `app/` — `python app/app.py` then open http://127.0.0.1:5050 |

---

## How to run

### Protégé (required)

1. Install [Protégé 5.x](https://protege.stanford.edu/).
2. File → Open → `ontology/LankaPaddyAdvisor.ttl`.
3. Reasoner → HermiT → Start reasoner. Defined classes (`DryZoneVariety`, `MahaDryZoneVariety`, `BlastAffectedPlot`, `HighRiskDryZonePlot`, `SeverePestInfestation`) are classified.
4. Window → Tabs → SPARQL. Paste a query from `sparql/competency_queries.rq` (add the PREFIX block at the top of that file).

### Python demo (bonus)

```bat
cd Assignment\app
py -m pip install -r requirements.txt
py app.py
```

Open http://127.0.0.1:5050. The app loads the Turtle file, applies OWL-RL (inverses, some types) and answers the same competency questions.

Windows helper: double-click `run_demo.bat`.

---

## Domain and competency questions

**Application:** advise Sri Lankan paddy farmers (and DOA extension officers) on (1) which certified variety to plant in this agro-ecological zone and season, (2) which disorder a set of field symptoms indicates, (3) which treatment to use, (4) which neighbouring plots may be at risk.

| ID | Question the ontology must answer |
| --- | --- |
| CQ1 | Which varieties are recommended for **Dry Zone Maha**? |
| CQ2 | Diamond-leaf lesion **and** neck rot → which disease, which treatments? |
| CQ3 | Which plots lie in **North Central Province**? (transitive `locatedIn`) |
| CQ4 | High-risk dry-zone plots and their farmers |
| CQ5 | Sinhala name and yield of **Bg 352** |
| CQ6 | Plots adjacent to a blast field (symmetric `adjacentTo` — pest spread) |
| CQ7 | Growth stages that **precede** Heading (asymmetric `precedes`) |
| CQ8 | Rainfed varieties for the Intermediate zone |
| CQ9 | Blast-affected plots and treatments |
| CQ10 | Severe pest infestations |
| CQ11 | Pesticide tank-mix warnings (`interactsWith`) |
| CQ12 | Which farmers/plots officer Nimal Jayasuriya covers |

All twelve queries return rows (see `python app/run_queries.py`).

---

## Ontology design (what the video should point at)

### Primitive vs defined classes

**Primitive** (necessary conditions only — you name them): `Farmer`, `PaddyPlot`, `RiceVariety`, `Symptom`, `Disorder`, `Treatment`, `AdministrativeRegion`.

**Defined** (necessary *and* sufficient — the reasoner classifies individuals into them):

| Defined class | Manchester-style equivalent |
| --- | --- |
| `DryZoneVariety` | `RiceVariety and recommendedFor value DryZone` |
| `MahaDryZoneVariety` | `RiceVariety and recommendedFor value DryZone and suitedToSeason value Maha` |
| `BlastAffectedPlot` | `PaddyPlot and hasDisorder value RiceBlast` |
| `HighRiskDryZonePlot` | `PaddyPlot and hasAgroZone value DryZone and hasDisorder some Disorder` |
| `SeverePestInfestation` | `PaddyPlot and hasSeverity value Severe and hasDisorder some Pest` |

Example: `Plot_Nachchaduwa_01` is asserted only as a `PaddyPlot` with blast in the dry zone. HermiT infers it is a `BlastAffectedPlot` and a `HighRiskDryZonePlot`.

### Value partitions (closed `owl:oneOf` + `owl:AllDifferent`)

Agro-ecological zone {Dry, Intermediate, Wet}, season {Maha, Yala}, water regime, soil type, growth stage, severity. These are the “only these values exist” partitions from the OWL lectures (nominals / closed classes).

### Property characteristics (exam checklist)

| Characteristic | Property | Why |
| --- | --- | --- |
| **Functional** | `hasAgroZone`, `nicNumber`, `areaHectares`, `sowingDate` | A plot has one zone; a person has one NIC |
| **Inverse-functional** | `nicNumber` | An NIC identifies at most one person |
| **Transitive** | `locatedIn` | Plot ∈ GN ∈ DS ∈ District ∈ Province ⇒ plot in the province |
| **Symmetric** | `adjacentTo`, `interactsWith` | Shared bund; unsafe tank-mix both ways |
| **Asymmetric + irreflexive** | `precedes` | Seedling precedes tillering, never the reverse |
| **Inverse** | `cultivates` / `cultivatedBy`, `hasSymptom` / `indicates`, `locatedIn` / `contains` |

Disjointness axioms are stated explicitly because OWL has **no unique name assumption**.

### Instances (Sri Lankan)

- Varieties: Bg 300, Bg 352, Bg 360, Bg 94-1, At 362, Bw 267-3, Ld 365 (RRDI names, Sinhala labels, duration, yield).
- Districts: Anuradhapura, Polonnaruwa, Kurunegala, Kalutara, Hambantota with GN/DS chain.
- Disorders: rice blast, BLB, brown spot, sheath blight, BPH, yellow stem borer, leaf folder, paddy bug, N deficiency.
- Farmers: Sunil Perera (Nachchaduwa), Kumari Fernando (Horana), Ranjith Silva (Wirawila / Galamuna).

---

## Why this is an application ontology

It is not a generic “agriculture upper ontology”. It is sized for one application: **advise this farmer, on this plot, this season**. Classes, properties and individuals are exactly those needed for the competency questions. That is what Lecture 10 asked for.
