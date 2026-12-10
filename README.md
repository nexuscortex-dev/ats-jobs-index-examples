# ATS Jobs Index — Weekly Live ATS Sample, 147 GTM Engineer Jobs & B2B Hiring-Intent Examples

[![Weekly Sample Refresh](https://img.shields.io/badge/sample-5%2C000%20live%20rows%20(weekly)-2563EB)](#live-datasets-in-this-repo)
[![GTM Engineer Benchmark](https://img.shields.io/badge/GTM%20Engineer%20CSV-147%20live%20roles-0F766E)](#live-datasets-in-this-repo)
[![License: MIT](https://img.shields.io/badge/license-MIT-10B981)](./LICENSE)

Open datasets and runnable Python examples backed by **[ATS Jobs Index on Apify](https://apify.com/nexuscortex/ats-jobs-index?utm_source=github&utm_medium=ats-jobs-index-examples)** — a daily-refreshed database of **406,288 live job postings from 29,132 companies across 10 public ATS platforms** (Greenhouse, Lever, Ashby, Workday, SmartRecruiters, Recruitee, Workable, Pinpoint, Personio, and Teamtailor).

No login, no browser scraping, and zero PII (public employer career-board postings only).

![We Audited All 147 Live GTM Engineer Jobs Across 29,132 Companies](./assets/gtm-engineer-147-benchmark.png)

## Live datasets in this repo (free, MIT, no signup)

- [`data/gtm-engineer-jobs.csv`](./data/gtm-engineer-jobs.csv) — **All 147 live "GTM Engineer" / "Go-to-Market Engineer" postings** across 128 companies (Dec 10, 2026), including `company_domain`, annualized salary ranges, workplace type, inferred `skills`, 7-day company hiring count, and direct posting `url`.
- [`data/weekly-sample.csv`](./data/weekly-sample.csv) — **5,000-row uniform cross-ATS sample**, refreshed automatically every week via GitHub Actions, including `company_domain`, `salary_annual_min`, `salary_annual_max`, `company_open_jobs`, `company_new_jobs_7d`, `is_agency`, `workplace_type`, `country`, and `url`.
- [`data/stats.json`](./data/stats.json) — Live index counts by ATS, top countries, fastest-hiring companies, and data-quality metrics.

Run the local verification script with zero API keys:

```bash
python3 examples/analyze_sample_csv.py
```

## Key findings from the 406,288-job snapshot (Dec 10, 2026)

### 1. GTM Engineer market audit (147 live roles across 128 companies)
- **86.4% live on just two ATSs**: **Ashby hosts 64.6% (95/147)** — a 6× over-representation vs. Ashby's 10.8% share of the full 406K index — and **Greenhouse hosts 21.8% (32/147)**. Workday has 1 role (0.7%) and SmartRecruiters has 0.
- **US structured base pay (`n=42`)**: p25 **$150,000**, median **$175,000**, p75 **$200,000**, top end **$330,000** (`Netic`). Notable active listings include **Clay** (`$240K–$265K`), **Perplexity** (`$180K–$270K`), **Sierra** (`$150K–$230K`), **Tremendous** (`$190K–$230K`, Remote), and **Modal** (`$200K–$220K`).
- **Core required stack**: **Salesforce (52.4%)**, **SQL (51.0%)**, **Python (43.5%)**, **HubSpot (41.5%)**, **LLM/AI (34.7%)**, **JavaScript (24.5%)**, **TypeScript (18.4%)**, **Snowflake (16.3%)**, **GitHub (12.2%)**, **dbt (7.5%)**.

### 2. Hiring-signal noise & cross-ATS benchmarks (406,288 jobs / 29,132 companies)
- **93.2% of companies in a raw "currently hiring" pull are low-velocity noise**: only **1,968 non-agency companies (6.8%)** posted ≥5 new roles in the last 7 days, and **951 (3.3%)** have ≥10 open roles with ≥25% 7-day hiring velocity (`new_7d / open_jobs`).
- **Staffing agency pollution**: **369 flagged agencies** generate **5,038 postings** (up to **3.5%** of SmartRecruiters volume). Clean `company_domain` is populated on **78.7%** (`319,755 / 406,288`) of all postings after filtering ATS footer and aggregator domains.
- **Startup vs. Enterprise ATS remote gap (US-only control, `n=161,922`)**: **Ashby (24.0%)** and **Lever (21.0%)** offer 3.5–4.4× more US remote roles than **Workday (6.7%)** and **SmartRecruiters (5.5%)**.

![406,288 Live Jobs Across 29,132 Companies on 10 ATS Platforms](./assets/ats-406k-benchmark.png)

## Querying the full 406K+ daily index (Clay, Apollo, Python, or browser)

Full-database queries run on **[ATS Jobs Index](https://apify.com/nexuscortex/ats-jobs-index?utm_source=github&utm_medium=ats-jobs-index-examples)** at **$2.50 / 1,000 jobs** on Apify's Free plan ($5 free monthly credits = ~2,000 jobs; $1.75 / 1,000 on Gold). Filtered-out rows and monitor-skipped rows are not charged.

### Option 1: No-code browser export (CSV / Excel / JSON)
1. Open **[ATS Jobs Index](https://apify.com/nexuscortex/ats-jobs-index?utm_source=github&utm_medium=ats-jobs-index-examples)** and click **Try for free**.
2. On the **Input** tab, replace or clear the prefilled `Keywords` (`software engineer`) and adjust `Maximum results` (prefilled at `25`).
3. Open **Advanced search filters** for B2B controls (`Remove staffing agencies`, `Max per company`, `Min company new jobs (7d)`, `Exclude ATS platforms`, `Posted after`, `Min annualized salary`).
4. Click **Start** and export directly to CSV for Clay, Apollo, or Airtable.

### Option 2: Ready-made public example tasks
- [Find Fast-Growing Companies Hiring (B2B Leads)](https://apify.com/nexuscortex/ats-jobs-index/examples?utm_source=github&utm_medium=ats-jobs-index-examples)
- [Search Remote Software Engineer Jobs](https://apify.com/nexuscortex/ats-jobs-index/examples?utm_source=github&utm_medium=ats-jobs-index-examples)
- [Search High-Salary Remote Tech Jobs ($150K+)](https://apify.com/nexuscortex/ats-jobs-index/examples?utm_source=github&utm_medium=ats-jobs-index-examples)
- [Search AI & LLM Engineer Jobs Across 10 ATSs](https://apify.com/nexuscortex/ats-jobs-index/examples?utm_source=github&utm_medium=ats-jobs-index-examples)
- [Find Visa Sponsorship Software Engineer Jobs](https://apify.com/nexuscortex/ats-jobs-index/examples?utm_source=github&utm_medium=ats-jobs-index-examples)
- [Monitor New ATS Job Postings Daily (Deduplicated)](https://apify.com/nexuscortex/ats-jobs-index/examples?utm_source=github&utm_medium=ats-jobs-index-examples)

### Option 3: Python scripts in this repo

```bash
pip install -r requirements.txt
export APIFY_TOKEN="apify_api_..."

# 1. Export Clay/Apollo-ready fast-growing US companies (1 row/company, agency-free)
python3 examples/b2b_hiring_velocity_leads.py

# 2. Run a deduplicated daily AI/LLM jobs monitor (pay only for newly indexed roles)
python3 examples/daily_deduped_monitor.py
```

## License

Code and sample scripts are MIT-licensed ([LICENSE](./LICENSE)). Job listings originate from public employer career boards; verify posting status at each job's canonical `url`.
