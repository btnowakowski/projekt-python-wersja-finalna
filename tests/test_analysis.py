"""Testy logiki analitycznej (czysta logika, bez Flask)."""

from source.repositories.salary_repository import SalaryRepository
from source.services.analysis_service import AnalysisService


def test_load_data_not_empty():
    df = SalaryRepository.load()
    assert len(df) > 0
    assert {'rok', 'sektor', 'wojewodztwo', 'wynagrodzenie'}.issubset(df.columns)


def test_summary_statistics_keys():
    df = SalaryRepository.load()
    stats = AnalysisService.summary_statistics(df)
    for key in ('mean', 'median', 'std', 'min', 'max', 'count'):
        assert key in stats
    assert stats['min'] <= stats['mean'] <= stats['max']


def test_yearly_growth_excludes_first_year():
    df = SalaryRepository.load()
    yearly = AnalysisService.by_year(df)
    growth = AnalysisService.yearly_growth(df)
    assert len(growth) == len(yearly) - 1
