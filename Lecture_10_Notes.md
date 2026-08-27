# Lecture 10 — Ontological primitives, OWL, and exam review

**Module:** IT 5402 / IT 5422 Semantic Web and Ontological Engineering  
**Lecturer:** Thushari Silva  
**Session:** last lecture of the semester (recorded 22 August 2026, ~2h 05m)  
**Exam:** first week of September 2026 · 2 hours · open book · 60% of the module · answer all questions · no generative-AI tools  

This note is a study summary of the live session. A timestamped transcript is in `Lecture_10_Transcript.md`.

---

## 1. What this session covered

1. Remaining ontology / OWL concepts (primitives, applications, OWL assumptions and syntax).
2. Assignment wrap-up (what to submit, deadline).
3. Walkthrough of a **past paper** (Batch 15 / December 2023) so you can see question *style*, not the exact paper you will sit.

The lecturer was explicit: **the exam will not copy this past paper**. Use it to learn the level of questions, then study the concepts.

---

## 2. Assignment (due Sunday 30 August 2026, midnight)

Submit:

| Item | What she expects |
| --- | --- |
| Working ontology | Protégé `.owl` (or equivalent) for **one domain** |
| Short video (~3 min) | Demonstrate the ontology: classes, object/datatype properties, instances, axioms, primitive vs defined classes, competency questions it can answer |
| SPARQL | Queries that run over your ontology (Protégé SPARQL tab is enough) |
| Optional slides | Short: domain, concepts, how queries work |
| Optional frontend | Java or Python UI over the knowledge base — **bonus**, not required |

**Minimum that still passes:** Protégé model + a query + the ontology file + a short demo video.

**Preferences she stated:**

- Prefer an **application ontology** (built for a real application) that still encodes domain knowledge — not a huge generic domain ontology.
- Prefer a **Sri Lankan / local** problem (Sinhala/Tamil NLP, government forms, local health, education, agriculture, banking) over a generic US-centric demo.
- You can extend the same idea into next year’s research project instead of starting from scratch.

Deadline was moved in class from Saturday 29th to **Sunday 30 August, midnight**. A class representative should confirm the submission link is up.

---

## 3. Ontological primitives

These are the building blocks of an ontology:

| Primitive | Meaning | Slide example |
| --- | --- | --- |
| **Concepts** | Classes of things, organised in **taxonomies** (subclass hierarchies) | `NamedPizza ⊑ Pizza` |
| **Relations** | \(R: C_1 \times C_2 \times \dots \times C_n\) | `subclass-of`, `connected-to` |
| **Functions** | \(F: C_1 \times \dots \times C_{n-1} \rightarrow C_n\) (exactly one result) | `mother-of: Person → Woman`; `price-of-used-car: Model × Year × km → Price` |
| **Instances** | Individuals / elements of classes | `ExampleMargherita` |
| **Axioms** | Sentences that are always true (constraints, not if–then expert-system rules) | disjointness, restrictions, property characteristics |

**Why this is stronger than a simple rule base:** expert systems often use flat *if this then that* rules. Ontologies store **high semantic expressivity**: functional / transitive / symmetric properties, class restrictions, and a reasoner that *infers* extra facts you did not write by hand.

Pizza example from earlier labs: vegetarian vs cheesy pizzas were classified from **restrictions/axioms**, not from a pile of if–else rules.

**Keyword similarity is not semantics.** “Jaguar” as animal vs car, or “glass” as spectacles vs drinking glass, cannot be disambiguated by TF–IDF / cosine / raw LLM token overlap. Class membership plus relations can.

---

## 4. Applications of ontologies

### 4.1 Knowledge representation

Model a domain (pizza, telecom packages, bank products, degree programmes, …) so a system can recommend and explain, not just look up rows in a database.

### 4.2 Semantic annotation

Use the ontology as **vocabulary + classification/indexing schema** for a collection. That is richer than a bag of words: you can infer meaning, not only match strings.

**Link to ML / LLMs:**

- Supervised models and LLMs mostly **guess** from numbers / next-token probabilities. They do not store explicit domain theory.
- SHAP / LIME / Grad-CAM explain **feature contribution numbers**, not *why* the world works that way.
- House-price example: SHAP may say “age high → price low”. An ontology can store the *reason* (materials degrade, timber depreciates, valuers treat old buildings as land-only, …) and that explanation can be attached to the prediction.
- Ontologies + RAG / smaller domain LMs can raise the quality of that guessing by grounding it in explicit concepts, relations, and inferences.

**Knowledge graph vs ontology:** graphs are often faster to assemble; ontologies are harder but give a more intelligent, longer-lived knowledge base. She argued not to always pick the cheap option.

### 4.3 Configuration

The ontology encodes **valid configuration templates** (what may be combined with what).

### 4.4 Semantic search

Ontology as **query vocabulary** and for **query rewriting**. Example cited in class: **Swoogle**, a semantic-web search engine over ~10,000 ontologies (UMBC / US academic project — the ASR heard this as “SUGA”).

She also argued there is real demand for **Sinhala/Tamil** semantic applications (government forms, local authorities), not only English NLP.

---

## 5. Web Ontology Language (OWL)

OWL = **Web Ontology Language** (deliberately “OWL”, not WOL). W3C Recommendation: **OWL (2004)**, **OWL 2 (2009)**. Protégé already serialises your model in OWL; you do not have to write every triple by hand, but you **must be able to read Turtle**.

An OWL ontology is made of **classes**, **properties**, and **individuals** (instances).

### 5.1 Two assumptions you must not forget

These are exam favourites and they explain why Protégé keeps asking you to mark classes disjoint.

**Open World Assumption (OWA)**  
Absence of a fact is **not** a negation.

- No timetable posted ≠ “there are no lectures”.
- Age left blank on a form ≠ “this person has no age”.
- `sitsNextTo(PersonA, PersonB)` does **not** mean PersonA sits next to nobody else.

Closed-world databases and everyday conversation do the opposite. OWL does not.

**No Unique Name Assumption (No UNA)**  
Different labels do **not** automatically mean different things.

- `Benjamin` and `Ambul Dania` might be the same person.
- `Margherita` vs `Magaretha` spelling variants might be the same pizza class.

That is why you **explicitly** assert:

- `owl:disjointWith` / “make siblings disjoint” for classes that must not overlap;
- `owl:differentFrom` / `owl:AllDifferent` for individuals that must not be merged.

If you do not say they are different, the reasoner is allowed to treat them as possibly the same.

### 5.2 OWL flavours (expressivity vs decidability)

OWL is a **semantic fragment of first-order logic (FOL)**.

**OWL 1**

```
OWL Lite  ⊆  OWL DL  ⊆  OWL Full  ⊆  FOL
```

- **OWL Lite:** concept hierarchies and very basic constraints.
- **OWL DL:** description-logic fragment; more constructors, still (in principle) decidable.
- **OWL Full:** OWL DL + RDF(S) flexibility; more freedom, weaker guarantees.
- Rules on top: **SWRL / RIF**.

**OWL 2** profiles (all sit under OWL 2 DL, then OWL 2 Full):

- **OWL 2 EL** — large terminologies, existential restrictions (e.g. SNOMED-style).
- **OWL 2 QL** — query answering over large instance data.
- **OWL 2 RL** — rule-based / RDF-style reasoning.

**Serialisations to know:** Turtle (preferred in this module), RDF/XML, OWL/XML, Manchester syntax. Protégé can export any of them. Exam answers are usually written in **Turtle**.

### 5.3 Classes, restrictions, individuals

Declaring a class (Turtle):

```turtle
:AmericanaPizza rdf:type owl:Class ;
    rdfs:subClassOf :NamedPizza ,
        [ rdf:type owl:Restriction ;
          owl:onProperty :hasTopping ;
          owl:someValuesFrom :MozzarellaTopping ] ,
        [ rdf:type owl:Restriction ;
          owl:onProperty :hasTopping ;
          owl:someValuesFrom :PepperoniTopping ] .
```

`owl:someValuesFrom` is an **existential (some) restriction**: at least one filler of that class.

Individuals — two equivalent patterns:

```turtle
:Matthew a :Person .
:Matthew a owl:NamedIndividual .
```

Both need the class declared (`:Person a owl:Class`). Same pattern for `:Italy a :Country`.

Pizza lab individuals from the recording:

```turtle
:ExampleMargherita rdf:type owl:NamedIndividual ;
    :hasCalorificContentValue 263 .

:QuattroFormaggio rdf:type :AmericanHotPizza , owl:NamedIndividual ;
    :hasCalorificContentValue 723 .

:vegeMasala rdf:type :extremeVegeMasala , owl:NamedIndividual ;
    :hasCalorificContentValue "40"^^xsd:int .
```

### 5.4 Properties

Two variants:

| Kind | Range | Example |
| --- | --- | --- |
| **Object property** | an individual of a class | `:hasPet`, `:hasTopping`, `:diagnosedWith` |
| **Datatype property** | a literal (xsd types) | `:birthYear`, `:hasCalorificContentValue`, `:dateOfDiagnosis` |

```turtle
:hasPet a owl:ObjectProperty ;
    rdfs:domain :Person ;
    rdfs:range  :Pet .

:birthYear a owl:DatatypeProperty ;
    rdfs:domain :Person ;
    rdfs:range  xsd:integer .

:GeorgeOrwell a :Person ;
    :hasPet :cat ;
    :birthYear 1932 .
```

Slide slip she corrected in class: **`:author` should map Person → Book**, not Person → Pet. `:hasPet` is Person → Pet.

Other pizza properties shown: `:hasBase` (Pizza → PizzaBase), `:hasIngredient`, `:isIngredientOf` (`owl:inverseOf :hasIngredient`), `:isToppingOf` (subproperty of `:isIngredientOf`).

**Properties are not functional by default.** One book can have several genres:

```turtle
:literaryGenre a owl:ObjectProperty ;
    rdfs:domain :Book ;
    rdfs:range  :Genre .

:NineteenEightyFour a :Book ;
    :literaryGenre :PoliticalFiction ,
                   :ScienceFiction ,
                   :DystopianFiction .
```

| Characteristic | Test | Examples from class |
| --- | --- | --- |
| **Functional** | at most one value | birth mother, date of birth, patient age |
| **Not functional** | several values allowed | `siblingOf`, `friendsWith`, `literaryGenre` |
| **Inverse functional** | at most one subject per value | typical “has national ID” |
| **Symmetric** | \(R(a,b) \Rightarrow R(b,a)\) | drug–drug interaction; `siblingOf` |
| **Asymmetric** | \(R(a,b) \Rightarrow \neg R(b,a)\) | `birthMother`, `teacherOf` |
| **Transitive** | \(R(a,b) \land R(b,c) \Rightarrow R(a,c)\) | `locatedIn` (Santa Barbara → California → US); organ `partOf` (lung lobe ⊑ lung ⊑ respiratory system) |

`owl:Thing` / `owl:Nothing`, equivalent classes, `owl:differentFrom`, and a blank-node `owl:AllDisjointClasses` block are the OWL shortcuts Protégé writes when you click “make all siblings disjoint”.

---

## 6. Past-paper walkthrough (Dec 2023, 2h, 100 marks, open book)

Structure: **Section A** (MCQ / short) + **Section B** (essay / design). Your paper may use a different mix, but the skills are the same.

She will write **new** questions. Mapping last year’s wording onto this year’s paper is what she called “the carpenter’s job”.

### 6.1 RDF collections vs containers vs reification

This trio is almost certain to reappear with a new sentence.

| If the text says… | Use |
| --- | --- |
| A **closed** list; nothing will be added (“only seven human organs; no new organs will be discovered”) | **RDF collection** (`rdf:List` / `rdf:first`/`rdf:rest`/`rdf:nil`) |
| An **open** grouping; more members may appear (“three school houses; management will add another”) | **RDF container** (`rdf:Bag` / `Seq` / `Alt`) |
| Someone **says / claims / reports** a statement (“The economist *says that* inflation surged…”) | **RDF reification** |

### 6.2 Other Section A themes she discussed

- **Role of OWA** in ontology development (today’s lecture).
- **Which layer** of the Semantic Web stack a term belongs to.
- **What counts as a URI** (`http://example.org/…`, ISBN, `www.index.com/page#`) vs a typed literal (`7126890.09^^xsd:double` is **not** a URI).
- **SPARQL property paths:** `/` is a sequence; `+` is one-or-more (not a typo). Example shape: `foaf:knows/:marriedTo/foaf:knows`.
- **Public SPARQL endpoints cannot** typically **DELETE** triples, and **federated queries** (`SERVICE`) are often blocked. Reading and transforming vocabularies you *are* allowed to query is fine.
- **Table of contents** ≈ a **taxonomy** (hierarchical headings), not a heavyweight ontology or a folksonomy.
- **Semantic expressivity** increases roughly:  
  controlled vocabulary → taxonomy → ontology / OWL  
  (and **RDFS is more expressive than plain RDF** — RDF has triples; RDFS adds class/property hierarchy, domain and range. If a question asks which of RDF vs RDFS has higher semantic expressivity, answer **RDFS**.)
- **`OPTIONAL`** in SPARQL: bind extra patterns *if they exist*; do not drop the whole solution when they don’t. Related keywords: `BOUND`, `FILTER`.
- Region diagram: `SantaBarbaraRegion --locatedIn--> CaliforniaRegion --locatedIn--> USRegion`. `locatedIn` is an **object** property and **transitive**, so the reasoner gets Santa Barbara located in the US. California is **not** a property.

### 6.3 Section B skills to practise

**Q1 — SPARQL over an RDF graph** (people, `schema:knows`, birth dates/places):

- `SELECT` + `WHERE` + `FILTER` (e.g. age / year > 20).
- Nested / chained patterns (people who know people born in a given place).
- `FILTER regex(?name, "Dave", "i")` for “Dave anywhere in the name”.
- Aggregates for “birth year of the oldest person” (`MIN` / `ORDER BY` + `LIMIT`).

**Q2 — Design an ontology** (past paper: Ministry of Health, diagnose disease from symptoms). For *your* exam expect a **different domain**, same checklist:

1. Major classes, hierarchy (a **tree / indented list is enough** — do not spend time drawing circles).
2. Object properties, datatype properties, instances, restrictions.
3. One **primitive class** (defined only by name / parent, no necessary-and-sufficient conditions).
4. Functional / transitive / symmetric examples **in that domain**.
5. Define a class in OWL, e.g. heart patients = patients diagnosed with **at least one** heart disease:

```turtle
:HeartPatient a owl:Class ;
    owl:equivalentClass [
        rdf:type owl:Restriction ;
        owl:onProperty :diagnosedWith ;
        owl:someValuesFrom :HeartDisease
        # or owl:minCardinality "1"^^xsd:nonNegativeInteger on :diagnosedWithHeartDisease
    ] .
```

6. **Value partitions:** a covering, usually disjoint, split of a feature space (age group: infant / child / young adult / adult; doctor speciality: paediatrician / gynaecologist / dentist / GP). Purpose: controlled, exhaustive, non-overlapping fillers so the reasoner can classify cleanly.
7. Object property example: `:diagnosedWith`. Datatype: `:dateOfDiagnosis`, `:patientAge`.

Health-domain examples she accepted in class:

- Functional: patient age.
- Symmetric: `interactsWith` between drugs (aspirin ↔ warfarin).
- Transitive: `locatedIn` (ICU located in Colombo Hospital located in Colombo); `partOf` (lung lobe ⊑ lung ⊑ respiratory system).

**Q3 — Short essays**

- Have Semantic Web / ontologies changed traditional web apps? Argue **web of data** vs web of links, easier heterogeneous integration via shared URIs/properties, inference, not only hyperlinks.
- Compare **RDF vs RDFS**; which has higher semantic expressivity? **RDFS**.
- Role of **federated SPARQL**; write a `SERVICE` query over **three** endpoints (e.g. journal papers on Scopus-like + IEEE sources). Papers that appear in both.
- How ontologies improve **AI explainability**: reuse the house-price (or any ML) example — store causal / domain relations the model does not have.

---

## 7. Exam practicalities (her instructions)

- **Open book**, 2 hours, **answer every question**. Time is tight; do not browse the web in the hall.
- **No ChatGPT / generative tools.** She said they can detect that pattern and it can fail the module.
- Spend the full two hours; students who leave early are not the A+ group.
- A+ needs demonstrated **understanding**, not pasted definitions. Students who never answered in class rarely get A+.
- Past papers will not be issued as a take-home pack of model answers before the exam.

---

## 8. Suggested revision list

You should be able to, without notes, do all of the following in a new domain:

1. List ontological primitives and give an example of each.
2. Explain OWA and no-UNA, and say why disjointness / `differentFrom` are required.
3. Distinguish object vs datatype properties; functional / inverse-functional / symmetric / asymmetric / transitive.
4. Write Turtle for a class, a restriction (`some`, `only`, min cardinality), an individual, and a property with domain/range.
5. Choose collection vs container vs reification from a one-sentence scenario.
6. Read a small RDF graph and write SPARQL with property paths, `OPTIONAL`, `FILTER`, `regex`, aggregates, and `SERVICE`.
7. Sketch an application ontology (classes, properties, one primitive class, one defined class, one value partition).
8. Explain how an ontology can support explainable AI better than SHAP/LIME numbers alone.

---

## Source

- Recording: [Lecture 10.mp4](https://drive.google.com/file/d/1gJJaUINkJfsfN1MOB2qtxkG8yQjWs5wn/view?usp=sharing) (22 Aug 2026, 02:04:55, 1080p)
- Timestamped transcript: `Lecture_10_Transcript.md`
- Key slides captured from the recording: `Lecture_10_slides/`
