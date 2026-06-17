"""Orkiestracja raportu - łączy repozytorium danych, analizę i wykresy."""

from functools import lru_cache

from ..repositories.salary_repository import SalaryRepository
from .analysis_service import AnalysisService
from .chart_service import ChartService


class ReportService:
    """Buduje pełny raport (dane + wykresy). Wyniki są cache'owane (LRU)."""

    @staticmethod
    @lru_cache(maxsize=1)
    def generate_full_report() -> dict:
        df = SalaryRepository.load()

        return {
            'statistics': AnalysisService.summary_statistics(df),
            'charts': {
                'trend': ChartService.salary_trend(df),
                'sector': ChartService.salary_by_sector(df),
                'voivodeship': ChartService.salary_by_voivodeship(df),
                'growth': ChartService.salary_growth(df),
            },
            'sector_data': AnalysisService.by_sector(df).to_dict('records'),
            'voivodeship_data': AnalysisService.by_voivodeship(df).to_dict('records'),
            'yearly_data': AnalysisService.by_year(df).to_dict('records'),
        }

    @staticmethod
    @lru_cache(maxsize=1)
    def generate_data_only() -> dict:
        """Wersja bez wykresów - dla API JSON."""
        df = SalaryRepository.load()
        return {
            'statistics': AnalysisService.summary_statistics(df),
            'sector_data': AnalysisService.by_sector(df).to_dict('records'),
            'voivodeship_data': AnalysisService.by_voivodeship(df).to_dict('records'),
            'yearly_data': AnalysisService.by_year(df).to_dict('records'),
            'growth_data': AnalysisService.yearly_growth(df).to_dict('records'),
        }

    @classmethod
    def clear_cache(cls):
        cls.generate_full_report.cache_clear()
        cls.generate_data_only.cache_clear()
        SalaryRepository.clear_cache()
