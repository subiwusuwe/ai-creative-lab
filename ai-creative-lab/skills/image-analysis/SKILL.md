---
name: image-analysis
description: Inspect a supplied image and produce a grounded visual description, structured breakdown, or image-generation prompt. Use when a user asks to analyze, describe, compare, or reverse-prompt a reference image.
---

# Image Analysis

## Purpose

Describe what is visibly present in an image and, when requested, translate those observations into a generation prompt.

## Evidence rules

- Describe visible evidence, not imagined backstory.
- Do not identify a real person or guess their name.
- Do not infer sensitive personal attributes.
- Use cautious language when age, material, location, or other details are uncertain.
- Separate direct observations from interpretation.
- Do not claim to know a camera, lens, lighting setup, or editing process from appearance alone.

## Analysis workflow

1. **Overall scene** — identify the broad scene type and dominant visual impression.
2. **Main subject** — describe visible appearance, pose, action, clothing, and position.
3. **Composition** — note framing, angle, perspective, subject placement, balance, and negative space.
4. **Environment** — describe visible foreground, background, objects, and spatial relationships.
5. **Lighting** — describe direction, softness, contrast, highlights, and shadows when observable.
6. **Color and texture** — identify dominant colors, material appearance, and surface qualities.
7. **Style** — describe the visible medium or aesthetic without asserting an unknown production method.
8. **Uncertainty** — mark ambiguous details rather than filling gaps with guesses.

## Reverse-prompt workflow

When the user asks for a prompt:
- Preserve the most distinctive visual features.
- Prioritize subject and composition before decorative style.
- Include only details that materially affect the image.
- Do not add text, logos, objects, or people that are not present unless requested.
- Adapt the final wording to the target image model if known.

## Suggested output

### Visual breakdown
- Subject:
- Composition:
- Environment:
- Lighting:
- Color:
- Style:
- Notable details:
- Uncertain details:

### Generation prompt
Provide one coherent, copy-ready prompt. Add a negative prompt only if the target model supports it.
