# Cooking reference notes

Write the prefixed title on the first line. Separate the title and each group with one blank line. Give each group a short lowercase label ending in a colon. Use `- property - value` for measurements and lookup entries. Use a direct verb for preparation steps and tips. A group with a single setting may use the value alone.

Keep the note compact. Omit empty groups and recipe sections such as `ingredients`, `method`, and `target result:`. Return plain text without fences, heading markers, bold, tables, or trailing periods.

Use lowercase except for temperature symbols. Use Unicode fractions, concise units, en dashes for ranges, and Celsius first when both temperatures are given. Separate choices with ` | `. Keep quantities, conditions, alternatives, and uncertainties from the source. Do not add conversions or infer missing values.

## Ratios

Lead with proportions. Add measurements, preparation, cooking conditions, or alternatives when supplied. For a scaling chart, give the base ratio once and label the lookup group with both quantities. Check every row against the base ratio when scaling is requested.

```text
ratio: brown rice

proportions:
- brown rice - 1 part
- water - 2 parts | 1¾ parts

preparation:
- wash and soak the rice

cooking:
- time - 30 min
```

## Timings

State shared conditions once. Group times by stage, side, or doneness. Keep removal and final temperatures distinct.

```text
timing: double fried french fries

heat:
- medium-high

first fry (blanching):
- temperature - 165°C | 325°F
- time - 10 min

second fry (crisping):
- temperature - 190°C | 375°F
- time - 4 min

tips:
- use onions to gauge heat
```

## Guides

Use one group per setting or entry. Repeat the same fields in the same order where available.

```text
guide: heat levels

low:
- dial - 1/10–2/10
- temperature - 60–95°C | 140–200°F
- uses - simmering, melting, keeping food warm, warming sauces
```

## Rules

Give the principle or proportions first. Match example labels to the rule's terms.

```text
rule: golden rule of cocktails

proportions:
- spirit - 2 parts
- sweet - 1 part
- tart - 1 part

examples:
- spirit - rum, tequila, vodka, whiskey, gin, cognac
- sweet - honey, simple syrup, agave syrup, triple sec, liqueur, fruit syrups
- tart - lemon, lime, grapefruit
```

Before returning a note, verify its type prefix, group spacing, units, and all supplied values against the source and the user's corrections.
