"""Legal entities with an LEI, by country, legal form and issuer.

    python recipes/lei_register.py
    python recipes/lei_register.py --list /data/lei/country/de
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/lei/country/gb', ['Legal name', 'LEI', 'Legal form', 'City', 'LEI status', 'LEI registered'])
