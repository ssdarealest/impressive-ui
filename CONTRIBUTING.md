# Writing a study

Start with a decision someone can get wrong. “Should sorting a queue notify a teammate?” is a useful starting question. “GitHub has a clean UI” gives a developer little to work with.

## Choose the right home

- [Overall](skills/impressive-ui/references/overall) holds reusable design guidance, comparisons, technical recipes and standards examples.
- [Products](skills/impressive-ui/references/products) holds product-specific studies and their supporting notes. Use a descriptive file name such as `notion-database-views.md`. A second study of the same company should cover a distinct surface.

## Gather evidence

Prefer an implementation at a pinned revision, a dated release, an official design retrospective or a documented interaction. Link directly to the useful page or lines. Identify the version or date when a decision could have changed. For a claim about a live interaction, say how it was checked. A help article alone cannot establish current pixel values.

Lead with a concrete detail that changes an implementation decision. Trace the action, name what changes and what stays put, and explain where that choice would fail. Use the format the evidence needs. A calculation, a short interaction sequence and a comparison of two releases all work. Include a check someone else can reproduce.

Keep observations separate from proposed changes. Use original sample data and artwork. Never publish private material or make unsupported claims about outcomes.

## Connect the study

1. Link the file from [the entry point](skills/impressive-ui/SKILL.md) and [README](README.md). Update [the comparisons](skills/impressive-ui/references/overall/comparisons.md) where the new evidence changes a recommendation.
2. In [the sketches](skills/impressive-ui/assets/examples.html), add an option with a stable value, a `data-ref` path relative to the references directory and a `data-source` URL used in the study. Add the matching article, a short note and the interaction. Keep existing fragment IDs working.
3. Link the study back to the example with `../../assets/examples.html#your-key`. Keep the sample local and label any simulation.
4. Add a behavioral assertion to [the browser checks](tests/browser.py). Test the changed state, a narrow width and a keyboard route. For a supporting note with no sketch, update the exclusions in [the structural check](tests/check.py).
5. Ask an agent to choose a precedent from the task alone. Check that it can name a source, explain its limits and transfer a decision without copying the brand.

## Run locally

Use Python 3.10+ and the skills CLI. The browser suite uses Playwright and Chromium. Set `CHROMIUM_PATH` to use an existing Chromium executable.

```sh
python3 tests/check.py
npx skills add . --list
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/browser.py
```

The structural test checks local paths and the correspondence between sketches, studies and source URLs. It cannot verify the content of a remote source. Open the evidence yourself before sending a change.
