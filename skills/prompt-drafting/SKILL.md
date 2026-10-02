---
name: prompt-drafting
description: Turn a rough idea into a detailed, ready-to-send assignment for another task or assistant. Use when the user wants a prompt drafted or expanded; draft the assignment without executing the requested project.
license: PolyForm-Noncommercial-1.0.0
---

# Prompt Drafting

Deliver a prompt the user can send directly. Preserve the user's intended destination and whether this is a new task or a follow-up to existing work.

## Understand the desired result

Extract the outcome, audience, inputs, relevant existing work, explicit constraints, and requested depth. Distinguish an analysis of supplied files from building a system to process those files. A rough idea often needs its implied requirements made concrete; expand the assignment enough to catch overlooked decisions without inventing a different project.

Use context the user supplied or deliberately placed in scope. Do not invent a private file path, source, budget, deadline, model capability, or prior decision. Use clear placeholders for genuinely missing inputs. Ask a focused question only when a material choice cannot be inferred.

## Compose the assignment

Write in the voice of a user directing the destination assistant. Connect the requested outcome to:

- available inputs and exact scope;
- work that can proceed directly and actions requiring authority;
- relevant privacy, attribution, or preservation requirements;
- the evidence needed to support conclusions;
- completion criteria and a proportionate stop condition;
- the final deliverable and format that make the result useful.

Give the receiving assistant room for routine judgment. Avoid mandatory manager layers, unsupported tool promises, ritual checklists, and fixed model settings unless the user needs them. For research, require current sources when facts can change. For supplied-content analysis, state whether browsing beyond those files is authorized.

If the prompt contains a draft-only workflow, keep sending, publishing, submission, and account changes as recommendations until the user has authorized them. Distinguish what the analysis adopted internally from changes actually made to external systems.

## Deliver

Put the finished copyable prompt first. Include only brief notes that help the user supply missing inputs or choose the destination. Do not execute the drafted assignment, dispatch it to another task, or create a new task merely because the prompt is ready.

Use [the synthetic example](references/example.md) when an example of scope and acceptance wording would help.
