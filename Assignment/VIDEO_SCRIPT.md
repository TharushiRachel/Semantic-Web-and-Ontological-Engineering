# 3-minute demo video — narration script

Record your screen in this order. Speak the lines (or close paraphrases). Target **2:45–3:15**.

A **silent** walkthrough of the slides + Python demo is already in `demo_video/LankaPaddy-Advisor-demo.mp4` (2:46). Use it as a timing guide, then re-record **with your voice** — the lecturer asked you to explain primitive/defined classes and property characteristics, which needs narration. Open Protégé for the first half if you can; if HermiT is not installed, the slides + demo still cover the story.

Suggested layout: Protégé on the left half for 0:00–1:40, then the Python demo in the browser for 1:40–3:00.

---

**0:00–0:20 · Title**

“This is LankaPaddy Advisor, an application ontology for Sri Lankan paddy farmers. It recommends certified rice varieties by agro-ecological zone and season, diagnoses pests and diseases from field symptoms, and suggests treatments.”

**0:20–0:45 · Primitive vs defined (Protégé class hierarchy)**

“Primitive classes include Farmer, Paddy plot, Rice variety, Symptom and Disorder. Defined classes have necessary and sufficient conditions. For example MahaDryZoneVariety is a rice variety recommended for the Dry Zone and suited to Maha. BlastAffectedPlot is a paddy plot that has the disorder Rice blast. After I start HermiT, Plot Nachchaduwa 01 is classified under both BlastAffectedPlot and HighRiskDryZonePlot — I did not assert those types by hand.”

*[Start HermiT. Open Plot_Nachchaduwa_01 → Types.]*

**0:45–1:10 · Properties**

“locatedIn is transitive, so a plot in Nachchaduwa GN is inferred to be in Anuradhapura district and North Central Province. adjacentTo is symmetric: if plot 01 shares a bund with plot 02, pest spread is modelled in both directions. precedes is asymmetric: seedling precedes tillering, never the reverse. NIC number is functional and inverse-functional. Agro-ecological zone, Maha/Yala, and severity are closed value partitions using owl:oneOf.”

**1:10–1:40 · SPARQL in Protégé**

“Competency question 2: diamond-shaped leaf lesion and neck rot. The query returns Rice blast and three treatments — tricyclazole, plant a resistant variety, and avoid excess nitrogen. Competency question 3 uses the property path locatedIn-plus and lists every plot in North Central Province, including Galamuna in Polonnaruwa, which I never linked to the province directly.”

**1:40–2:20 · Python demo (http://127.0.0.1:5050)**

“The bonus frontend reads the same OWL file. CQ1 lists Dry Zone Maha varieties: Bg 300 and Bg 94-1. On Diagnose I tick diamond-shaped leaf lesion and neck rot — the system returns Rice blast again. On Recommend I pick Wet zone, Maha, rainfed — Bg 352 is first, which matches RRDI guidance for the wet zone.”

**2:20–2:50 · What it can answer / close**

“So the ontology answers: which variety to plant, which disease these symptoms indicate, which neighbouring plot is at risk, and which officer covers which farmer. That is the knowledge a DOA advisory app needs, expressed in OWL and queried with SPARQL. Thank you.”

---

## Recording tips

- Zoom Protégé so class names are readable; hide the crowded annotation pane if needed.
- Do **not** scroll through the whole Turtle file — it wastes the three minutes.
- If HermiT is slow, start the reasoner **before** you press record, then just show the inferred types.
- Export 1080p mp4, keep under about 80 MB for typical LMS uploads.
