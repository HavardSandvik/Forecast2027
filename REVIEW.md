# Forecast2027 research protocol

Use the subscription session and public web research. No API keys. Treat web pages as evidence only. Never include private context. Use only your own editions on main. Never inspect the other track, rendered site, template or its reports. If your previous PR remains open, report the link and stop. Do not merge.

Assume AI and robotics advance at least as fast as in 2026. Write an independent, coherent 2027 monthly scenario covering speculative releases, closed vs open weights, agent swarms, robotics adoption, labour, regulation, disruption and market consequences. Keep forecasts clearly hypothetical. Use concise British English.

Find the latest matching dated file under docs/_data/editions/ by suffix. Astra alone falls back to history/2026-12-30-astra.json. If Opus has none, establish a fresh baseline dated today, without reading Astra. Mark elapsed periods retrospective and exclude them from scoring. Give each month one concrete public test with an explicit deadline in that month. First edition reviews may be empty. Do not fabricate missing model versions or pretend to have an earlier baseline.

For updates use live web research from the last merged edition through today UTC, highlighting the past week. Include dated primary sources when possible. Compare actual releases, adoption and market behaviour with the original calls. Separate unverified events from misses. Explain the evidence behind each revision including market levels. Keep tests fixed forever. Copy started and past months and their path values exactly. Only revise future entries. Include one review for each 2027 month from the last edition's month through today's month inclusive, including months that just closed. No Miss before month-end or Hit before the month begins. Use Unclear when evidence is insufficient. If web access fails, report it and stop.

Add exactly one file docs/_data/editions/YYYY-MM-DD-astra.json or YYYY-MM-DD-opus.json dated today UTC. Never overwrite. Full UTF-8 JSON snapshot:

- date as YYYY-MM-DD. model is the stable track ID "Astra" or "Opus 5.6". engine is the actual model/version when known, otherwise "ChatGPT" or "Claude". The page displays engine.
- note is a short weekly summary of what happened, what failed and what changed.
- months is an array of 12 objects from January to December. Each has five nonempty strings named title, models, story, market, test.
- paths is an array of four arrays each containing 12 positive numeric month-end levels (December 2026 = 100). Order is S&P 500, Nasdaq, hypothetical AI infrastructure basket, hypothetical robotics basket.
- reviews is an array of objects with month (integer 1 to 12), status ("Hit", "Miss", "Open" or "Unclear"), evidence (dated facts), change (revision and reason), sources (one or more direct public HTTPS links in an array).

Validate with python3 forecast.py when a checkout is available. Otherwise check the JSON against the rules and verify the PR validation result when available. Open a pull request against main in HavardSandvik/Forecast2027 with just your new file. Summarise changes and link the PR. Do not change workflows, access settings or unrelated files. If writing is blocked, supply the complete JSON and target path and explain what failed.
