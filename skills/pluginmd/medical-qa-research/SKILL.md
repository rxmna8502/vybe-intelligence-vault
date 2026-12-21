---
name: medical-qa-research
description: Answer evidence-based medical, condition, symptom, medication, herb-drug interaction, cancer screening, and preventive care questions in 8 languages (vi, en, zh, th, id, lo, km, my) using Health Vietnam's curated clinical library, 60 MCP calculators, 52 quiz methodologies, and Vietnam Medical Directory with mandatory canonical citations and red-flag safety screening.
---

# Evidence-Based Medical Q&A & Symptom Reference

Use this skill whenever a user asks about a medical condition, symptom, diagnostic test, medication mechanism/safety, herbal supplement interaction, preventive screening, or finding verified medical facilities in Vietnam – especially in Vietnamese, English, Simplified Chinese, Thai, Indonesian, Lao, Khmer, or Burmese.

## Prerequisites

Connect the zero-auth Health Vietnam Remote MCP server (`https://healthvietnam.com/mcp`, 12 read-only tools). See [`mcp/README.md`](../../mcp/README.md) for copy-paste configuration in Claude, Cursor, VS Code, Windsurf, or Antigravity.

## Step-by-Step Workflow

1. **Detect language & screen for medical red flags first**
   - Identify the user's language (`vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, or `my`). Default to `en` for unsupported languages.
   - If the prompt mentions acute emergency signs (chest pain/pressure, FAST stroke signs, severe difficulty breathing, uncontrolled bleeding, anaphylaxis, dengue shock signs, suicidal crisis, neonatal fever/hypothermia, or BP >= 180/120 mmHg with symptoms), **lead immediately with urgent emergency care guidance** (`115` in Vietnam, `911` in US, `1669` in Thailand) before providing educational context.

2. **Retrieve evidence-based guides & standardized hubs**
   - Call `search_medical_guides` with a focused clinical `query`, matching `lang`, and `limit: 6`.
   - Call `search_medical_hubs` for standardized ICD-10 diseases, WHO ATC drugs, vaccines, herbs, nutrients, or procedures.

3. **Match validated calculators, quizzes & methodology dossiers**
   - Call `recommend_clinical_tools` when symptoms, risk questions, or lab values apply to any of the **60 clinical calculators** (including `symptom-checker`, `herb-drug-interaction`, `cancer-screening-navigator`, `afib-stroke-cha2ds2va`, `asthma-copd-control`, `migraine-headache-triage`, `sore-throat-centor`, `prostate-ipss-urology`, `dry-eye-vision-screener`, `oral-gum-caries-risk`, `uv-spf-skin-type`), then compute via `calculate_health_metric` and inspect `get_clinical_methodology`.
   - Call `get_health_quiz_methodology` (with `query`, `cluster`, or `audience`) to surface relevant educational self-checks from the **52 interactive health quizzes**.
   - For Vietnam hospital/clinic or BHYT 5-digit code lookup, call `search_medical_directory`.

4. **Expand clinical context via `get_medical_knowledge_graph`**
   - When the user asks broad follow-ups, call `get_medical_knowledge_graph` using the returned article `slug`, topic `topic`, hub `hub`, or calculator `tool` and the same `lang`.

5. **Structure the response (BLUF + Cited Evidence + Localized Methodology Links)**
   - **Direct Answer (30–60 words):** State the core evidence-based takeaway clearly up front.
   - **Key Clinical Points:** Organize into scannable bullets (Causes / Mechanism, Warning Signs, Evidence-Based Care Options, Questions to Ask Your Doctor).
   - **Canonical Citations & Public Methodology Links:** Cite exact canonical HTML URLs on `https://healthvietnam.com` matching the user's language (`/` for `vi`, `/<lang>/` for `en`, `zh`, `th`, `id`, `lo`, `km`, `my`), including `/tools/methodology/<slug>` and `/quizzes/methodology/<slug>` whenever clinical formulas or scoring thresholds are discussed. Never cite `.md` URLs or fabricate links.
   - **Medical Disclaimer:** Remind the user that educational health information does not replace evaluation, diagnosis, or prescription by a licensed clinician.
