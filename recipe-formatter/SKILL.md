---
name: recipe-formatter
description: Format or revise recipes and cooking reference notes in Victor's lowercase house style. Use for pasted notes, transcripts, recipe drafts, ingredient or method changes, cooking ratios, timings, guides, and rules of thumb.
---

# Recipe Formatter

Preserve the cook's intent and use lowercase plain text. Start each title with exactly one type prefix followed by a space. Preserve aliases and any category already in the title. Strip Markdown heading markers and bold markup. When revising, reuse or correct the existing prefix without stacking prefixes.

- `recipe:` for a dish, drink, component, or recipe draft, including a recipe that contains its own ratios or timings
- `ratio:` for proportions or scaling
- `timing:` for cooking durations, stages, or doneness
- `guide:` for a collection of settings, uses, or other lookup entries
- `rule:` for a general principle that applies across preparations

For the four reference types, follow [references/reference-notes.md](references/reference-notes.md) and the editing boundaries below. Use the recipe workflow only for recipes.

## Recipe workflow

1. Read [references/format-spec.md](references/format-spec.md) before formatting or revising a recipe.
2. Determine whether the input is a new recipe, an update to an existing formatted recipe, or a merge of recipe fragments.
3. Extract only supported facts: names, aliases, ingredients, amounts, components, actions, timings, temperatures, options, and desired results.
4. Resolve obvious duplicate wording and apply the latest explicit user instruction when an update conflicts with the pasted draft.
5. Organize ingredients into functional groups and organize the method into phases that match how the dish is cooked.
6. Normalize the entire recipe to the house style, not just the changed lines.
7. Always finish the recipe with an expected `target result:` inferred conservatively from the supplied dish, ingredients, and method.
8. Return the complete formatted recipe unless the user explicitly requests an excerpt, diff, or explanation.
9. Run the final check in the format specification before responding.

## Editing Boundaries

- Preserve culinary meaning, cultural names, alternatives, and useful aliases.
- Do not invent quantities, timings, temperatures, equipment settings, or ingredients.
- Infer expected sensory results when necessary, but do not imply an ingredient, technique, garnish, or doneness standard that the recipe does not support.
- Infer sequence only when it follows directly from the supplied procedure or dependencies between named components.
- Correct clear spelling, grammar, duplication, and unit-formatting errors without commentary.
- Ask one focused question only when an unresolved ambiguity would materially change the dish. Otherwise, omit unsupported detail.
- Keep warnings or uncertainty outside the recipe only when the user needs to make a decision.

## Reference Examples

Read [references/canonical-examples.md](references/canonical-examples.md) when the input contains nested components, alternative cooking methods, multilingual title aliases, or an existing recipe whose structure is unclear. Treat the format specification as authoritative when an example contains a minor inconsistency.
