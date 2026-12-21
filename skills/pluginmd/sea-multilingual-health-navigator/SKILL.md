---
name: sea-multilingual-health-navigator
description: Navigate 28 clinical specialties, 60 clinical calculators, 52 interactive
  health quizzes, public methodology centers, and A-Z health directories across 8
  Southeast Asian & international languages (vi, en, zh, th, id, lo, km, my) on Health
  Vietnam.
title: Health Vietnam Southeast Asia Multilingual Health Navigator Skill
category: ai/agents
resource_id: pluginmd-health-vietnam-sea-multilingual-health-navigator
status: active
source_type: github
source_name: Health Vietnam
source_url: https://github.com/healthvietnam/healthvietnam.com/blob/main/skills/sea-multilingual-health-navigator/SKILL.md
code_url: https://github.com/healthvietnam/healthvietnam.com
authors:
- Health Vietnam
year: 2026
stars: 6
tags:
- health
- southeast-asia
- multilingual
- mcp
- skill
content_type: repo
license: CC-BY-4.0
summary: Cross-lingual health navigation across 8 live Southeast Asian/global languages
  plus 7 reference gateways, 60 clinical tools, 52 health quizzes, and Vietnam BHYT
  directory.
---

# Southeast Asia 8-Language Health & Clinical Navigator

Use this skill when a user wants to explore health topics, locate trustworthy native-language medical education across Southeast Asia (**Vietnamese, English, Simplified Chinese, Thai, Indonesian, Lao, Khmer, Burmese**), compare terminology across languages, or discover localized calculators, quizzes, and methodology hubs.

## Step-by-Step Workflow

1. **Map specialties in the target language via `list_health_topics`**
   - Call `list_health_topics` with `lang` set to one of `vi`, `en`, `zh`, `th`, `id`, `lo`, `km`, or `my`.
   - Use the returned specialty names, sub-specialties, live guide counts, and exact localized canonical URLs – never guess localized slugs.

2. **Locate top guides, standardized hubs, calculators & quizzes**
   - Call `search_medical_guides` and `search_medical_hubs` in the user's language.
   - Call `get_clinical_methodology` (all **60 clinical calculators**) and `get_health_quiz_methodology` (all **52 interactive health quizzes**, with optional `query` / `cluster` / `audience` filters) with the user's `lang`.
   - For cross-border families, expats, or bilingual consultations, run calls in both languages and present a clean **bilingual comparison table** with direct canonical links to both language editions on `https://healthvietnam.com`.

3. **Surface exact localized Public Hubs & Methodology Centers**
   - **Vietnamese (`vi`, no prefix):**
     - Tools & Methodology: `https://healthvietnam.com/tools` · `https://healthvietnam.com/tools/methodology`
     - Quizzes & Methodology: `https://healthvietnam.com/quizzes` · `https://healthvietnam.com/quizzes/methodology`
     - A–Z Hubs: `/health-a-z`, `/conditions-a-z`, `/mind-a-z`, `/nutrition-a-z`, `/lifestyle-a-z`, `/recipes-a-z`
   - **Other 7 Active Languages (`en`, `zh`, `th`, `id`, `lo`, `km`, `my`):**
     - Tools & Methodology: `https://healthvietnam.com/<lang>/tools` · `https://healthvietnam.com/<lang>/tools/methodology`
     - Quizzes & Methodology: `https://healthvietnam.com/<lang>/quizzes` · `https://healthvietnam.com/<lang>/quizzes/methodology`
     - A–Z Hubs: `/<lang>/health-a-z`, `/<lang>/conditions-a-z`, `/<lang>/mind-a-z`, `/<lang>/nutrition-a-z`, `/<lang>/lifestyle-a-z`, `/<lang>/recipes-a-z`

4. **Output format**
   - Provide a concise BLUF summary in the user's language and a clean Markdown table of verified canonical `https://healthvietnam.com` links.

---

## Educational Notice, Remote Data Boundary & Attribution

- **Educational reference only:** Not medical advice, diagnosis, or treatment.
- **Remote MCP boundary:** Calls to `https://healthvietnam.com/mcp` transmit query parameters to `healthvietnam.com` (send a descriptive `User-Agent` header; never enter identifiable personal health information / PHI).
- **Attribution:** Adapted from [healthvietnam/healthvietnam.com](https://github.com/healthvietnam/healthvietnam.com) (commit `7334e6a`, 2026-12-21: 60 clinical tools, 52 health quizzes, 12 read-only MCP tools), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
