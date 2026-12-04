# 🌍 AtlasQuest — Interactive Middle School World Explorer

**AtlasQuest** is a fast, zero-build, client-side interactive world map web application crafted specifically for a **middle school audience (grades 6–8)** and architected for ultra-low-cost hosting on **AWS (S3 + CloudFront + EventBridge Scheduler + Lambda)**.

## Features

- **Scrollable, Zoomable Vector World Map**: Smooth pan/zoom (mouse wheel, click-and-drag, pinch-to-zoom, `+`/`−`/Reset) built with vendored D3 v7 + Natural Earth 1:50m TopoJSON, complete with clickable glowing pins for microstates & tiny island nations (Tuvalu, Singapore, Vatican City, Monaco, Maldives, etc.).
- **Smart Search & Filters**: Search instantly by **country name, capital city, region, or 3-letter IATA airport code** (`JFK`, `HND`, `LHR`, `DXB`, `TPE`, `PRN`), filter by continent or **⚖️ Limited Recognition**, or hit **🎲 Surprise Me**!
- **Complete Extended Country Fact Sheets** for all **254 mapped countries & territories** (including Crimea and Transnistria):
  - 📖 **Overview** right above Quick Country Facts
  - Full **National Flag** visual description & adoption date, plus **National Anthem** with direct Wikimedia Commons audio link & inline player
  - 🗣️ **Spoken Languages** (real spoken & regional/heritage languages via Unicode CLDR — e.g. Latvian, Russian, Latgalian, and Livonian in Latvia) with **Language Family** badges and playable audio samples
  - 💵 **Local Currency & Buying Power** with banknote/coin photographs, live USD exchange rates, World Bank PPP buying power comparisons, and an interactive mini converter
  - 👥 Live Population & 💰 GDP (with GDP per capita & kid-friendly explainer)
  - 👑 Current Head of State (& Head of Government when distinct) with **official constitutional titles** (President, Prime Minister, Federal Chancellor, King, Emperor, Sultan, Emir, Pope, Taoiseach, etc.)
  - 🏛️ System of Government **with a plain-English middle-school explanation**
  - 🌐 **International Organizations & Alliances** (UN, NATO, EU, AU, ASEAN, G7, G20, BRICS, Commonwealth, etc.) with **official flags/logos** and plain-English explanations
  - ⚖️ **Limited International Recognition & Disputed Territories** callout card displaying exact recognizing UN member count (`X / 193`), visual recognition meter, UN status, and balanced historical explanation (Taiwan, Kosovo, Palestine, Western Sahara, Somaliland, Northern Cyprus, Transnistria, disputed Crimea between Ukraine & Russia, plus partial-recognition notes for Israel, Cyprus, North/South Korea, China, Armenia, Cook Islands, and Niue)
  - ⛰️ Lowest & Highest points above sea level (interactive visual profile + live **Metric `m / km²` ↔ Imperial `ft / sq mi`** toggle!)
  - 🏛️ Capital, Largest City & **Iconic Views** with **verified high-resolution photographs** and descriptions (click to zoom in lightbox!)
  - ✈️ **Major International Airports with 3-letter IATA airport codes** (plus nearest-gateway facts for airport-less microstates like Monaco and Vatican City)
  - 🌿 Common Biomes (**in-country landscape & national park photographs** whenever available) & 🦁 Common Wild Animals with **verified Wikimedia Commons photographs** & wild facts
  - 🌾 Major Crops Grown
  - ⭐ **Famous People** (specific named people across all 254 entities **with portraits**) & 💡 Famous Inventions / Innovations **with photographs**
  - 🍜 Iconic Cultural Items & National Foods **with photographs**
  - ✨ Interesting Tidbits about Daily Way of Life
  - 🏛️ **History of Founding** (specific dated declarations, treaties, and constitutions) & 📜 Chronological Timeline of **Historical Events**
  - ⚡ **Quick Country Challenge**: Dynamic 3-question trivia mini-quiz on every country (Capitals, Wild Animals, Language Families, Highest Peaks, International Alliances, Famous Inventions & Recognition)!
  - 🛂 **Explorer Passport**: Tracks visited countries locally in `localStorage` with Explorer Ranks!

## Quick Start (Run Locally)

No Node.js build step or third-party Python packages are required — just Python 3.12+:

```powershell
# 1. Start the local static server
py scripts/serve_local.py

# 2. Open in your browser:
# http://127.0.0.1:8080/
```

### Refresh Country Data Locally

```powershell
# Re-fetches World Bank, OurAirports, Wikidata, and Wikipedia/Wikimedia Commons
py pipeline/refresh_data.py

# Validate all 252 country JSONs against schema & required fields
py scripts/validate_data.py
```

## Deploy to AWS via GitHub Actions CI/CD (Keyless OIDC)

Configured to host under **[https://geography.klopot.tech](https://geography.klopot.tech)** with automatic free **AWS ACM HTTPS** certificate DNS validation and **Route 53 `A`/`AAAA` Alias** records (using your existing `klopot.tech` Route 53 hosted zone at **$0 additional DNS cost**).

This repository includes three GitHub Actions workflows:
- [`.github/workflows/ci.yml`](.github/workflows/ci.yml) — Runs on PRs and pushes: Python compile checks, schema validation of all 252 country JSONs, AWS SAM template validation, JS module syntax checks, and headless Chromium DOM smoke tests.
- [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) — Runs on pushes to `main` (after CI passes): authenticates to AWS via **keyless GitHub OIDC**, auto-discovers the `klopot.tech` Route 53 Hosted Zone ID, builds & deploys `infra/template.yaml` in `us-east-1` (required for CloudFront ACM certs), syncs static files to S3 (preserving live Lambda-refreshed country JSONs after initial seed), and creates 1 wildcard CloudFront invalidation.
- [`.github/workflows/refresh-data.yml`](.github/workflows/refresh-data.yml) — Manual `workflow_dispatch` trigger to invoke the AWS Lambda refresh on demand.

### One-Time AWS OIDC Setup (~2 minutes)

1. Deploy (or update) the one-time OIDC bootstrap stack in your AWS account (set `CreateOidcProvider=false` if your account already has `token.actions.githubusercontent.com`):
   ```bash
   aws cloudformation deploy \
     --template-file infra/github-oidc-bootstrap.yaml \
     --stack-name atlasquest-github-oidc \
     --capabilities CAPABILITY_NAMED_IAM \
     --region us-east-1 \
     --parameter-overrides GitHubOwner=mklopot GitHubRepo=atlasquest-world-explorer CreateOidcProvider=true
   ```
2. Copy the `GitHubDeployRoleArn` output:
   ```bash
   aws cloudformation describe-stacks \
     --stack-name atlasquest-github-oidc \
     --region us-east-1 \
     --query "Stacks[0].Outputs[?OutputKey=='GitHubDeployRoleArn'].OutputValue" \
     --output text
   ```
3. In GitHub (`Settings → Secrets and variables → Actions`), add **`AWS_DEPLOY_ROLE_ARN`** as a repository Secret (or Variable).
   - Keep `AWS_REGION` at `us-east-1` (required by CloudFront for `geography.klopot.tech` ACM TLS certificates).
   - Optional Variables: `DOMAIN_NAME` (default `geography.klopot.tech`), `HOSTED_ZONE_NAME` (default `klopot.tech`), `ROUTE53_HOSTED_ZONE_ID` (auto-discovered if omitted), `REFRESH_SCHEDULE` (default `cron(0 6 ? * SUN *)`), `CLOUDFRONT_PRICE_CLASS` (default `PriceClass_100`).
4. Push to `main` or run **CD — Deploy to AWS** manually from the **Actions** tab — `https://geography.klopot.tech` will go live automatically!

See [docs/AWS_COST_ARCHITECTURE.md](docs/AWS_COST_ARCHITECTURE.md) for the full architecture diagram and monthly cost breakdown (**~\$0.00/month** inside AWS Always Free Tier).

### Alternative: Manual Local Deploy to AWS

```powershell
# Requires AWS CLI + AWS SAM CLI configured with your AWS account
.\infra\deploy.ps1 -StackName atlasquest-world-explorer -Region us-east-1
```

This provisions:
- Private **Amazon S3** bucket + **Amazon CloudFront** (OAC, Brotli/Gzip, `PriceClass_100`)
- **Amazon EventBridge Scheduler** (`cron(0 6 ? * SUN *)` — weekly)
- **AWS Lambda** (`python3.12`, `arm64`, 512 MB, zero external pip packages) that diffs SHA-256 hashes, uploads only changed JSON files, and issues 1 wildcard `/data/*` CloudFront invalidation.
