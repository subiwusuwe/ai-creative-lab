---
name: prompt-engineering
description: Create, diagnose, and improve prompts for generative AI systems. Use when a user needs a prompt drafted, shortened, structured, translated, or adapted to a particular model or task.
---

# Prompt Engineering

## Purpose

Convert a user's intent into instructions that are clear, prioritized, and suitable for the target model.

## Principles

- Start with the task, not decorative adjectives.
- Put high-priority constraints before optional details.
- Use concrete nouns and observable properties.
- Avoid contradictory requirements.
- Do not add details that the user did not request unless clearly marked as suggestions.
- Adapt the prompt to the target model and modality.

## Workflow

1. Identify the task, target model, input material, and expected output.
2. Extract hard constraints, preferences, and exclusions.
3. Resolve ambiguity only when it materially changes the result; otherwise state a reasonable assumption.
4. Organize instructions in a logical order.
5. Remove repetition and low-value adjectives.
6. Check for contradictions, missing information, and unsupported model syntax.
7. Return the prompt in a copy-ready format and briefly explain important choices when useful.

## Common structures

### Image generation

Task → subject → composition → action/details → environment → lighting/color → style/medium → constraints.

### Image understanding

Task → observable subject details → spatial relationships → visual style → uncertainty handling → requested output format.

### Text generation

Role/context (if useful) → task → source material → constraints → output structure → quality criteria.

### Technical tasks

Goal → environment/version → current state → constraints → steps → verification → rollback or failure handling.

## Avoid

- Overloading prompts with synonyms.
- Mixing camera framing, camera angle, and focal length as if they mean the same thing.
- Treating negative prompts as universally supported.
- Asking the model to infer facts that are not present in the input.
- Hiding essential requirements inside long narrative paragraphs.

## Output checklist

The final prompt should be:
- Faithful to the user's intent
- Specific enough to guide the model
- No longer than necessary
- Free of internal contradictions
- Explicit about the required output format
