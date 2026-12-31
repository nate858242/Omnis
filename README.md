# OMNIS V1.0 — Universal Tracking System

Standalone installable web app for iPhone and desktop. No paid services, credentials or trading features required.

## Deploy
Create a **new** public GitHub repository named OMNIS. Upload the contents of this package including hidden `.github/workflows/collect.yml`. In Settings → Pages select Deploy from a branch → main → / (root) → Save. Open the HTTPS address in Safari and Share → Add to Home Screen. For scheduled collection, enable Actions and run “OMNIS public observation collector” manually once. It is configured hourly at minute 23 UTC. GitHub may delay scheduled jobs, disable inactive schedules, or restrict write permissions. The app reads the public raw main snapshot so it does not rely on Pages rebuilding after bot commits. No private URLs or credentials should be added to the public repository. For local Windows testing run `python -m http.server 8000` from the folder and open localhost:8000.

## Data sources
- Coinbase spot: https://api.coinbase.com/v2/prices/BTC-USD/spot (BTC, ETH, SOL).
- OpenRouter model catalog: https://openrouter.ai/docs/api/api-reference/models/list-all-models-and-their-properties . Zero prompt/completion price is not a guarantee of free service.
- USGS: https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php
- Open-Meteo: https://open-meteo.com/en/docs (weather coordinates are user editable; default approximate Central California).
- GitHub public releases: https://docs.github.com/en/rest/releases/releases (rate limits apply).
- Steam player counts: https://partner.steamgames.com/doc/webapi/ISteamUserStats (Steam only, scheduled collector).
- Public HTTP GET reachability for four existing project sites, scheduled collector; no site functionality verification.

Price and social journals require manually entered observations. Stocks, automated retail prices, private social analytics, wildfire/satellite feeds, push notifications, and cross-device sync are not implemented. ASCENSION link opens your separate artist dashboard. No account secrets stored. Local data is unencrypted; export backup before clearing browser data. Threshold rules fire on crossings while collecting observations, not in background. Maximum 720 points per metric, 300 activity events. Scheduled snapshot retains up to 720 observations per scheduled metric. The app imports these on sync; other public feeds collect while open. External availability, CORS and actual device performance are unverified. JavaScript syntax, Python compilation and 11 core assertions passed. Browser UI test was blocked by the environment (local navigation blocked by administrator); external API integration and iPhone testing remain pending.