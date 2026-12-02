"""French active companies from the Sirene register, by NAF code, department and town.

    python recipes/france_sirene.py
    python recipes/france_sirene.py --list /data/france-companies/department/69-rhone
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from specstream_lists import recipe  # noqa: E402

recipe('/data/france-companies/industry/70-22z-business-and-other-management-consultancy-activities', ['SIREN', 'Name', 'Legal form', 'Main activity', 'Registered', 'Commune'])
