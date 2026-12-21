---
name: maternal-and-family-wellness
description: Support pregnancy due-date, GWG & preeclampsia screening, ovulation, pediatric fever dosing, Vietnam vaccine schedules, child BMI/milestones, VNHA/ESC 7-day HBPM blood pressure, senior FRAIL/STEADI fall prevention, sleep & MET exercise zones using Health Vietnam's 60 MCP calculators, 52 quiz methodologies, and 8-language guides.
---

# Maternal, Pediatric, Cardiovascular & Family Wellness Coach

Use this skill for family and preventive health planning across life stages: pregnancy due dates and gestational weight/preeclampsia screening, ovulation, safe pediatric fever dosing, vaccination schedules, child growth/milestones, home blood pressure tracking, daily hydration/sleep cycles, senior fall/frailty screening, and safe exercise heart-rate zones across 8 languages.

## Supported Clinical Tools (`https://healthvietnam.com/mcp`)

All tools execute deterministically via `calculate_health_metric` (call `get_clinical_methodology` first if unsure of inputs). Match the user's language prefix on public links (`/` for `vi`, `/<lang>/` for `en`, `zh`, `th`, `id`, `lo`, `km`, `my`):

- **`due-date`** – Estimated due date, gestational age, trimester & prenatal milestones (LMP, IVF, ultrasound) · [Methodology](https://healthvietnam.com/en/tools/methodology/due-date)
- **`pregnancy-weight-preeclampsia`** – IOM/WHO-APAC gestational weight gain & USPSTF/ACOG preeclampsia screening · [Methodology](https://healthvietnam.com/en/tools/methodology/pregnancy-weight-preeclampsia)
- **`ovulation`** – 6-day fertile window across 3 cycles with cycle-history variability · [Methodology](https://healthvietnam.com/en/tools/methodology/ovulation)
- **`pediatric-fever-dosing`** – Weight-based Paracetamol & Ibuprofen dosing with `< 3 months` & liver/kidney safety locks · [Methodology](https://healthvietnam.com/en/tools/methodology/pediatric-fever-dosing)
- **`vn-vaccine-schedule`** – Vietnam EPI & optional vaccination schedule with pregnancy/immunocompromised live-vaccine contraindication checks · [Methodology](https://healthvietnam.com/en/tools/methodology/vn-vaccine-schedule)
- **`child-bmi`** & **`child-milestones`** – WHO child growth Z-scores & developmental / M-CHAT-R screening · [Tools Methodology](https://healthvietnam.com/en/tools/methodology)
- **`blood-pressure`** – VNHA / ESC / AHA blood pressure classification, 7-day HBPM averaging, MAP & hypotension/hypertensive crisis `115` alerts · [Methodology](https://healthvietnam.com/en/tools/methodology/blood-pressure)
- **`senior-sarcf-frail-steadi`** & **`osteoporosis-osta-frax`** – Geriatric SARC-F, FRAIL, CDC STEADI fall risk & Asian OSTA bone screening · [Tools Methodology](https://healthvietnam.com/en/tools/methodology)
- **`sleep`** & **`exercise-calories`** – 90-minute sleep cycles, climate-adjusted hydration, 2024 Compendium MET calories & heart-rate zones · [Tools Methodology](https://healthvietnam.com/en/tools/methodology)
- **Companion Family Quizzes (`get_health_quiz_methodology`):** Use `audience: "pregnancy"`, `"pediatric"`, or `"older_adult"` to surface matching educational quizzes & methodology dossiers (`https://healthvietnam.com/en/quizzes/methodology`, or `https://healthvietnam.com/quizzes/methodology` for Vietnamese).

## Step-by-Step Workflow

1. **Screen urgent red flags first**
   - Infants `< 3 months` with fever `>= 38.0°C` or hypothermia `< 36.0°C`, pregnancy preeclampsia warning signs (severe headache, visual changes, right upper quadrant pain, BP >= 160/110), or hypertensive emergency (`>= 180/120 mmHg` with symptoms) require immediate urgent medical care.
2. **Compute deterministically via `calculate_health_metric`**
   - Call `get_clinical_methodology` when verifying input ranges, then execute `calculate_health_metric` with the user's `lang`.
3. **Enrich with curated guides & localized methodology links**
   - Call `search_medical_guides` and cite canonical localized URLs on `https://healthvietnam.com` (never `.md` URLs).
