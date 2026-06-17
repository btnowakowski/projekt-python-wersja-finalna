"""Logika analityczna - czyste obliczenia na DataFrame, bez I/O i bez wykresów."""

import pandas as pd


class AnalysisService:
    """Statystyki opisowe i agregacje wynagrodzeń."""

    @staticmethod
    def summary_statistics(df: pd.DataFrame) -> dict:
        return {
            'mean': df['wynagrodzenie'].mean(),
            'median': df['wynagrodzenie'].median(),
            'std': df['wynagrodzenie'].std(),
            'min': df['wynagrodzenie'].min(),
            'max': df['wynagrodzenie'].max(),
            'count': len(df),
        }

    @staticmethod
    def by_year(df: pd.DataFrame) -> pd.DataFrame:
        return df.groupby('rok')['wynagrodzenie'].mean().reset_index()

    @staticmethod
    def by_sector(df: pd.DataFrame) -> pd.DataFrame:
        return (
            df.groupby('sektor')['wynagrodzenie']
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )

    @staticmethod
    def by_voivodeship(df: pd.DataFrame) -> pd.DataFrame:
        return (
            df.groupby('wojewodztwo')['wynagrodzenie']
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )

    @classmethod
    def yearly_growth(cls, df: pd.DataFrame) -> pd.DataFrame:
        yearly = cls.by_year(df).copy()
        yearly.loc[:, 'wzrost_pct'] = yearly['wynagrodzenie'].pct_change() * 100
        return yearly.dropna()
