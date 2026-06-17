"""Repozytorium danych o wynagrodzeniach - dostęp do plików CSV."""

import os
from functools import lru_cache
import pandas as pd

# Katalog data/ obok kodu źródłowego (source/data/)
DATA_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data'
)


class SalaryRepository:
    """Wczytuje dane o wynagrodzeniach z pliku CSV (wzorzec Repository dla plików)."""

    CSV_FILENAME = 'wynagrodzenia.csv'

    @classmethod
    def load(cls) -> pd.DataFrame:
        # Zwracamy kopię, by konsumenci nie mogli zmodyfikować zacache'owanego DataFrame.
        return cls._load_cached().copy()

    @classmethod
    @lru_cache(maxsize=1)
    def _load_cached(cls) -> pd.DataFrame:
        filepath = os.path.join(DATA_DIR, cls.CSV_FILENAME)
        return pd.read_csv(filepath)

    @classmethod
    def clear_cache(cls):
        cls._load_cached.cache_clear()
