# Forecast2027

[Live journal](https://havardsandvik.github.io/Forecast2027/) · [Review protocol](REVIEW.md)

Two independent subscription tasks propose weekly updates. No model API or API secrets are needed. GitHub Actions validates the files. Review sources and merge each pull request to publish via GitHub Pages (main, / (root), default Jekyll build). An outstanding PR pauses that track. Tests differ between tracks, so outcome counts are descriptive. Track IDs refer to the original model families. Each new edition should report its actual engine.

## Claude Code setup

Open https://claude.ai/code/routines and create a cloud task with this repository, public web research and permission to open pull requests. Select Opus 5.6 if available. Use Monday mornings UTC and run once immediately to establish an independent baseline. Stop after the 3 January 2028 closeout. Paste this prompt:

> In HavardSandvik/Forecast2027 follow REVIEW.md for the Opus track only. Use live web research. Create an independent baseline if no Opus edition exists, otherwise review events and revise the forecast. Add only the new dated Opus JSON and open a pull request against main. Never read Astra forecasts or merge. Report the PR link or blocker. Stop after 3 January 2028.

## ChatGPT

Use the equivalent prompt for Astra with the GitHub connection. Both tasks count against their subscription limits. Keep only one schedule per track.

## Maintenance

Run python3 forecast.py to validate or python3 forecast.py --preview for an offline preview.html. The live docs/index.html embeds the original conversation scenario. The root index.html includes docs/index.html. The editions.json feed is rendered from docs/_data/editions by Jekyll at publication. Keep template.html aligned with docs/index.html for offline builds. Do not add .nojekyll.
