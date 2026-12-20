# Adding a case study

Choose a real interface with a decision other developers can reuse. Check the primary source. Link a commit for code or the relevant page for a live interface. Label any inference. Use original sample data and art, and avoid publishing private material.

1. Add a file named `case-<short-name>.md` inside the `skills/impressive-ui/references/` folder. Follow [Liner](skills/impressive-ui/references/case-liner.md) for a code study or [GOV.UK](skills/impressive-ui/references/case-errors.md) for a documented pattern.
2. Use the four headings **Observed**, **Adapt**, **Trade-off** and **Verify**. Identify the concrete source detail, transfer it to another domain, describe a situation where it fails and give a reproducible check. Include a narrow layout, keyboard behavior and a relevant failure state.
3. Add a row to [the skill](skills/impressive-ui/SKILL.md) and the [README](README.md). Revise the synthesis if the new study adds or contradicts a principle. Keep the entry point short and link directly to the new file.
4. Add one self-contained experiment to [the examples](skills/impressive-ui/assets/examples.html). Give it a unique fragment, label controls, and cover the central interaction in [the browser test](tests/browser.py). Keep examples offline and avoid dependencies on accounts or credentials.
5. Run the checks below. Review the actual screen, including focus, contrast, long content and reduced motion. Record what you tried in the pull request.

```sh
python3 tests/check.py
npx skills add . --list
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/browser.py
```

For a discovery check, ask an agent to pick a study from a task without naming the source. Then give it a counterexample. A good answer identifies the relevant observation, adapts it to the project and explains when to choose a different approach. Keep product evidence and recommendations separate.
