# UK Companies House, France SIRENE and BODACC, and the global LEI register in Python

Python recipes for four official company registers, read by [SpecStream](https://specstream.ai/data/uk-companies?src=gh-registers-kit), the live web data engine, and cut into ready lists by industry, place and date. Each row carries the register's own identifier (company number, SIREN or LEI) and its source.

| Dataset | Rows on December 2, 2026 | Page |
|---|---|---|
| UK live companies, Companies House snapshot of 1 November 2026 | 5,596,581 | [/data/uk-companies](https://specstream.ai/data/uk-companies) |
| France active companies, Sirene stock of 1 November 2026 | 6,856,512 | [/data/france-companies](https://specstream.ai/data/france-companies) |
| France BODACC notices (creations, sales, proceedings, filings), 12 months to November 19, 2026 | 2,609,056 | [/data/france-business-notices](https://specstream.ai/data/france-business-notices) |
| Legal entities with an LEI, GLEIF golden copy of November 11, 2026 | 3,490,409 | [/data/lei](https://specstream.ai/data/lei) |

Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/uk-companies-france-sirene-python
cd uk-companies-france-sirene-python

python recipes/uk_companies.py           # no key, no install
python recipes/france_sirene.py
python recipes/bodacc_notices.py
python recipes/lei_register.py
```

Without a key, each prints the 10 newest rows. Narrow any dataset by place, size, type or date:

```bash
python find_lists.py "live companies wales"
#    165,390  $ 1,733.90  /data/uk-companies/region/wales
python find_lists.py "bodacc creations"
#    229,250  $ 2,372.50  /data/france-business-notices/creations
#    204,794  $ 2,127.94  /data/france-business-notices/creations/type/immatriculation-d-une-personne-morale-b-c-d-suite-a-creation-d-un-etab

python recipes/uk_companies.py --list /data/uk-companies/region/wales
python recipes/france_sirene.py --list /data/france-companies/department/69-rhone
python recipes/bodacc_notices.py --list /data/france-business-notices/account-filings/region/occitanie
python recipes/lei_register.py --list /data/lei/country/de
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/uk_companies.py --rows --since 2026-10-01 --max-cents 0      # prices them, charges nothing
python recipes/uk_companies.py --rows --since 2026-10-01 --max-cents 500 --csv rows.csv
```

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/uk-companies-france-sirene-python && SPECSTREAM_API_KEY=... python recipes/bodacc_notices.py --list /data/france-business-notices/creations --rows --new-only --max-cents 500 --csv weekly.csv
```

Each run takes only the notices your key has not had: every new French company, sale or proceeding once, for KYB, sales or credit teams.

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/uk-companies/industry/62020-information-technology-consultancy-activities")                    # rows, columns, period, last update
sample("/data/uk-companies/industry/62020-information-technology-consultancy-activities")                      # the 10 newest rows, free
rows("/data/uk-companies/industry/62020-information-technology-consultancy-activities", max_cents=0)           # prices the rows waiting, charges nothing
rows("/data/uk-companies/industry/62020-information-technology-consultancy-activities", max_cents=500, new_only=True)   # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file also has `web_search()` and `extract()` for the live web.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* UK companies: [specstream.ai/data/uk-companies](https://specstream.ai/data/uk-companies)
* France companies: [specstream.ai/data/france-companies](https://specstream.ai/data/france-companies)
* BODACC notices: [specstream.ai/data/france-business-notices](https://specstream.ai/data/france-business-notices)
* LEI register: [specstream.ai/data/lei](https://specstream.ai/data/lei)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Free tools and open datasets

* Free tools: [Dataset finder](https://specstream.ai/tools/dataset-finder), [VC investor finder](https://specstream.ai/tools/vc-investor-finder), [Global manufacturer finder](https://specstream.ai/tools/global-manufacturer-finder)
* Open datasets with a DOI on Zenodo: [UK new companies incorporated in 2026](https://zenodo.org/records/24810777), [Venture capital, private equity and hedge fund firms (SEC Form ADV)](https://zenodo.org/records/24814044)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
