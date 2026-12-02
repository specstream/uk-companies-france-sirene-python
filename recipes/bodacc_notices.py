"""BODACC notices: company creations, sales, collective proceedings and account filings.

    python recipes/bodacc_notices.py
    python recipes/bodacc_notices.py --list /data/france-business-notices/account-filings/region/occitanie
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/france-business-notices/creations', ['Published', 'Notice type', 'Company', 'SIREN', 'City', 'Activity'])
