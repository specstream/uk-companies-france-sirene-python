"""UK live companies from Companies House, by SIC code, region and town.

    python recipes/uk_companies.py
    python recipes/uk_companies.py --list /data/uk-companies/region/wales
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/uk-companies/industry/62020-information-technology-consultancy-activities', ['Company name', 'Company number', 'Incorporated', 'Town', 'Postcode', 'SIC codes'])
