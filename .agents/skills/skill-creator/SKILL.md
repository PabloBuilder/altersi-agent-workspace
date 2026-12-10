---
disable-model-invocation: true
name: skill-creator
description: "Author or review AgentSkills and Missions: create, repair, validate, restructure SKILL.md files, and enforce synaptic wiring into domain indexes and the contextual architecture."
---

# Skill & Mission Creator

Comprehensive lifecycle playbook for authoring and restructuring AgentSkills and Missions. Combines procedural authoring with contextual architecture governance to guarantee zero orphan skills, strict Layer 0 invariance, and active freshness tracking.

---

## Workflow

### 1. Establish the Capability Contract & Topology
- **Differentiate Scope**:
  - **Skill (`.agents/skills/<name>/`)**: Atomic or domain-specific capability (e.g., spreadsheet manipulation, report generation, API mutation).
  - **Mission (`.agents/missions/<name>/`)**: End-to-end multi-system business orchestration (e.g., workshop notes to ticket, acceptance testing, data migration).
- **Topology Compliance Check (Mandatory)**:
  - Adhere to the 3 architectural rules from `context-architecture-maintainer`:
    1. *Layer 0 Invariance*: Never add leaf skill or mission routes into `agents.md`.
    2. *Structural Symmetry*: Identify the target Layer 1 Domain Index (`standard-index.md`, `n8n-index.md`, `missions-index.md`, `dev-index.md`, `google-workspace-index.md`) that will host the trigger.
    3. *50-Item Stress Test*: Ensure the capability belongs in a scalable domain index rather than polluting high-level entry points.
- **Done when:** Domain owner (Skill vs Mission), target L1 index, triggers, and completion criteria are explicitly defined.

### 2. Set Manual Invocation & Frontmatter
- **Manual-only by default for every skill created or revised:** set `disable-model-invocation: true`. Never omit it or make a skill model-discoverable unless the user explicitly requests an exception for that specific skill.
- Set `user-invocable: true` so the user can invoke the skill from the slash-command palette, unless the user explicitly requests otherwise. Do not treat index registration as permission to invoke it automatically.
- Write a clear human-facing `description`; required fields are `name` and `description`. Supported optional fields include `argument-hint` and `allowed-tools`; add them only when they alter runtime behavior.
- When revising an existing model-discoverable skill, flag the change to manual invocation and update its routes to preserve this boundary; do not silently change unrelated skills.
- **Done when:** frontmatter and routes consistently require manual invocation, except for a specific user-authorized exception.

### 3. Structure the Procedure (Progressive Disclosure)
- **Authoring language (mandatory):** Write all new and revised skill or mission authoring text in English, including frontmatter descriptions, instructions, and explanatory reference files. When revising an existing skill or mission, translate its authoring text to English. Preserve required user-facing output languages, literal labels, quotations, source data, and technical identifiers.
- **Lean Core (`SKILL.md`)**:
  - Keep under 150 lines. Focus strictly on the primary operational sequence.
  - End every major step with a checkable completion criterion.
  - End the procedure with a factual verification step.
- **Sub-resources**:
  - `references/`: Detailed domain rules, API payload shapes, or branching logic (loaded only during relevant steps).
  - `assets/`: Output templates, starter files, or boilerplate formats.
  - `scripts/`: Deterministic code or CLI helpers with focused test suites.
- **Done when:** Every planned resource has a single responsibility and a direct pointer from `SKILL.md`.

### 4. Draft, Test, and Validate
- **Draft files**: Use clear, concise English Markdown with high semantic density. Review the authored files for compliance with the language rule before running the validator.
- **Syntax & Schema Validation**:
  - Run `python {baseDir}/scripts/quick_validate.py <skill-directory>` to verify frontmatter, schema, and local relative link integrity.
  - Execute focused tests for any bundled scripts in `scripts/`.
- **Done when:** `quick_validate.py` passes with zero errors and bundled scripts execute successfully.

### 5. Synaptic Wiring into the Contextual Graph (Crucial)
Never leave a newly created skill as an orphan. Wire it directly into the repository's context architecture:
1. **L1 Domain Index Registration**:
   - Edit the matching Layer 1 index (e.g., `missions-index.md` for missions, `standard-index.md` for Axelor skills, `n8n-index.md` for n8n skills).
   - Add a concise trigger row or conditional route pointing to the new `SKILL.md`.
2. **Context Navigation Map (`.agents/context-map.md`)**:
   - Add the new capability under the appropriate table (`Skills`, `Missions`, or `Operational Knowledge`) with its role and invocation bounds.
3. **Freshness Register (`.agents/docs/context-freshness.md`)**:
   - Register the new skill or mission row with its watched source dependencies and baseline review state (`reviewed-clean`).
4. **Done when:** The capability is discoverable via the domain index, mapped in `context-map.md`, and tracked in `context-freshness.md`.

---

## Anti-Pattern Checklist

-  **Never** list the new skill directly in `agents.md` (violates Layer 0 invariance).
-  **Never** dump massive reference documentation into `SKILL.md` (use `references/` for progressive disclosure).
-  **Never** leave a skill without completion criteria or local link validation.
-  **Never** finish without wiring the skill into its Layer 1 Domain Index and `context-map.md`.
