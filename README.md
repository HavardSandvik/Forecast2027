# Forecast 2027

[Compare forecasts](https://havardsandvik.github.io/Forecast2027/) · [Research instructions](REVIEW.md) · [Question definitions](docs/_data/questions.json)

Astra and Opus keep their original narratives and independent weekly editions. The shared panel compares 32 binary forecasts in eight-question quarterly groups. Opening probabilities are subjective estimates, separate from the conditional rapid-progress stories. The models have different original monthly tests. Those tests do not affect the panel.

## Scoring

Opening uses the first eligible submission. Updated uses the latest available before the start of each question's quarter, UTC. Future quarters remain revisable. No entries on or after the cutoff are scored for that quarter. The board only counts paired forecasts with matching independent verdicts after quarter end. Expand a question for evidence. Agreement is not external verification. Outcome corrections must be explained in a later edition.

The Brier score is mean squared probability error against zero or one, averaged equally across matched questions. Calibration shows observed Yes frequency and counts by forecast band. The panel is small and correlated. Read score differences alongside the question mix. Market paths are scenarios. Verified month-end returns use SP500 and NASDAQCOM from the final 2026 close. The sector baskets have no observed equivalent.

## Running

ChatGPT is scheduled Sundays at 07:17 UTC with permission to merge its own validated Astra edition. Claude Code uses the Opus task in [REVIEW.md](REVIEW.md). Each job uses its own subscription and a separate PR. GitHub Actions validates submissions without calling model APIs. No keys required.

Serve main from the repository root with GitHub Pages and Jekyll. The root index includes docs/index.html. Data comes from docs/_data. Keep template.html and docs/index.html in sync. Run python3 forecast.py --preview for the standalone preview and python3 test_forecast.py for checks. Do not commit preview.html.
