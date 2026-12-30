# Forecast2027

Open docs/index.html directly. Rebuild with Python 3.10+ using `python3 forecast.py`. Edit template.html for layout. Each history file is an independent dated snapshot.

1. Push all files including .github to main. Under Settings > Pages choose Deploy from a branch, main, /docs. Expected address https://havardsandvik.github.io/Forecast2027/
2. Under Settings > Actions > General allow GitHub Actions to create pull requests. Add OPENAI_API_KEY and ANTHROPIC_API_KEY as repository Actions secrets. Never put them into files. Each configured API incurs model and web search usage. Missing providers are skipped.
3. Run Actions > Weekly forecast > Run workflow to initialise Opus. The first Opus edition uses its actual generation date. Review the JSON, verify linked sources and merge the PR to publish. Close or merge before the next run. The Monday 07:17 UTC job catches up from the last merged edition through the first week of January 2028. Failures can be retried manually. Check Actions if no PR appears. Disable the workflow when finished.

Astra starts with the conversation scenario, condensed for display. The tests are editorial additions. Each model uses its own tests, so outcomes are descriptive, not comparable accuracy scores. Once a month starts its story and projected levels freeze. Later assessments appear under weekly reviews. Each run sends only the provider's latest own edition and shared instructions. Web search is required. Model assessments and URLs need human verification. The first edition of a late entrant cannot be scored retrospectively.
