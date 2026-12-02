---
name: image-generation
description: Plan, prompt, and iteratively refine AI image-generation tasks. Use when a user wants to create a new image, improve a generation prompt, choose visual composition, or diagnose why an image-generation result misses the brief.
---

# Image Generation

## Purpose

Turn a visual goal into a clear, testable image-generation brief and a model-ready prompt. This skill provides a planning workflow; it does not assume that every model supports the same syntax or controls.

## Workflow

1. **Identify the deliverable**
   - Determine subject, purpose, intended platform, aspect ratio, and whether the user wants a single image or a series.
   - Separate required content from optional stylistic preferences.
2. **Define the visual hierarchy**
   - State the primary subject first.
   - Describe placement, scale, pose/action, and relationship to the environment.
   - Specify foreground, middle ground, and background only when useful.
3. **Describe visual properties**
   - Include lighting, color palette, materials, texture, atmosphere, and level of realism.
   - Use concrete visual language rather than stacks of vague quality adjectives.
4. **Specify composition and camera**
   - Distinguish framing (close-up, medium shot, wide shot) from camera angle and perspective.
   - Mention focal length only when it meaningfully communicates perspective or lens character.
5. **Handle text and layout**
   - For posters or commercial graphics, specify text hierarchy, exact copy, alignment, whitespace, and safe margins.
   - Do not assume image models will render long text perfectly; recommend adding final typography in a design tool when precision matters.
6. **Account for model behavior**
   - Adapt syntax to the target model.
   - Avoid unsupported parameters and contradictory instructions.
   - Keep negative prompts separate where the model supports them.
7. **Iterate deliberately**
   - Change one or two variables per iteration.
   - Compare the result against the original brief.
   - Record what changed and whether it improved the result.

## Prompt structure

A useful general order is:

1. Task and subject
2. Composition and subject placement
3. Action, pose, and important attributes
4. Environment and background
5. Lighting and color
6. Style, medium, and texture
7. Output constraints

## Output format

When appropriate, provide:
- A concise prompt ready to paste into the target model
- Optional negative prompt, only if supported
- A short list of critical constraints
- One or two iteration suggestions

## Quality checklist

- Is the main subject unambiguous?
- Are the composition and viewpoint clear?
- Are style and lighting internally consistent?
- Are exact text requirements separated from visual styling?
- Are model-specific controls valid?
- Have uncertain assumptions been identified rather than invented?
