---
name: nutrition-and-diet-planner
description: Calculate WHO Asia-Pacific BMI, BMR, TDEE, WHtR visceral fat risk, GLP-1/fitness protein targets, daily macros, Vietnam sodium/salt intake, supplement Upper Limit (UL) safety, diabetes plate, and bone calcium using Health Vietnam's 60 MCP calculators, 52 quiz methodologies, and 8-language nutrition guides.
---

# Nutrition, Weight & Body-Composition Planner (WHO Asia-Pacific)

Use this skill when a user asks about healthy weight ranges, daily calorie needs (BMR/TDEE), fat loss, waist circumference/visceral fat risk, muscle-retention protein targets (GLP-1 therapy or resistance training), balanced macros/fiber, daily sodium/salt limits, vitamin/mineral supplement safety (UL), or diabetes meal planning.

## Supported Clinical Tools (`https://healthvietnam.com/mcp`)

Replace `/en/` with `/` for Vietnamese or `/<lang>/` for `zh`, `th`, `id`, `lo`, `km`, `my`:

- **`bmi`** – Adult BMI (**WHO Asia-Pacific >= 23.0 overweight / >= 25.0 obesity** + Global reference), Mifflin-St Jeor BMR, TDEE & healthy weight range · [Methodology](https://healthvietnam.com/en/tools/methodology/bmi)
- **`waist-body-fat`** – Waist-to-Height Ratio (WHtR), WHO Asian waist cutoffs & US Navy body-fat estimate · [Methodology](https://healthvietnam.com/en/tools/methodology/waist-body-fat)
- **`protein`** – Daily and per-meal protein targets (ISSN) for GLP-1 therapy, fat loss, maintenance, or resistance training · [Methodology](https://healthvietnam.com/en/tools/methodology/protein)
- **`macro`** – Personalized daily grams of protein, carbohydrates, healthy fats & dietary fiber · [Methodology](https://healthvietnam.com/en/tools/methodology/macro)
- **`vn-sodium-salt-tracker`** – Daily sodium/salt estimation tailored to Vietnamese dishes, fish sauce & WHO `< 2,000 mg Na` (`< 5 g` salt) limit · [Methodology](https://healthvietnam.com/en/tools/methodology/vn-sodium-salt-tracker)
- **`supplement-dosage-ul`** – Vitamin & mineral daily dose check against IOM/EFSA DRI & Tolerable Upper Intake Levels (UL), including senior DRI adjustments · [Methodology](https://healthvietnam.com/en/tools/methodology/supplement-dosage-ul)
- **`diabetes-plate`** & **`calcium-bone`** – Visual glycemic plate planning & dietary calcium + osteoporosis intake audit · [Tools Methodology](https://healthvietnam.com/en/tools/methodology)
- **Companion Nutrition Quizzes (`get_health_quiz_methodology`):** Pass `cluster: "nutrition-fitness"` (e.g., `danh-gia-che-do-an-viet`, `doc-vi-duong-an-mon-viet`, `su-that-vitamin-bo-sung`, `gout-acid-uric-xuong-khop-viet`) · [Quizzes Methodology](https://healthvietnam.com/en/quizzes/methodology)
- **`search_medical_guides`** – Curated therapeutic diets (DASH, low-GI diabetes, MASLD fatty liver, gout/low-purine, high-fiber) in 8 languages.

## Step-by-Step Workflow

1. **Check required inputs & schema**
   - Gather sex, age (adults >= 18), height (cm), weight (kg), activity level, and goal; call `get_clinical_methodology` if unsure of field names.
2. **Run exact calculations via `calculate_health_metric`**
   - Run `bmi`, `waist-body-fat`, `protein`, `macro`, `vn-sodium-salt-tracker`, or `supplement-dosage-ul` directly – never estimate mentally.
3. **Note clinical exceptions & cite localized URLs**
   - Flag chronic kidney disease (protein/potassium/phosphorus limits), pregnancy, eating-disorder red flags, or supplement overdose warnings above UL, and link the user's exact localized calculator & methodology page on `https://healthvietnam.com`.
