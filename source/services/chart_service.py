"""Generowanie wykresów (matplotlib + seaborn) - osobna warstwa prezentacyjna."""

import io
import base64

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

from .analysis_service import AnalysisService


class ChartService:
    """Renderuje wykresy do PNG zakodowanego w base64."""

    @staticmethod
    def _fig_to_base64(fig) -> str:
        buf = io.BytesIO()
        fig.savefig(buf, format='png', bbox_inches='tight', dpi=120)
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close(fig)
        return img_base64

    @classmethod
    def salary_trend(cls, df) -> str:
        yearly = AnalysisService.by_year(df)
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(yearly['rok'], yearly['wynagrodzenie'], marker='o', linewidth=2, color='#2196F3')
        ax.fill_between(yearly['rok'], yearly['wynagrodzenie'], alpha=0.15, color='#2196F3')
        ax.set_title('Średnie wynagrodzenie brutto w Polsce (trend roczny)', fontsize=14)
        ax.set_xlabel('Rok')
        ax.set_ylabel('Wynagrodzenie brutto [PLN]')
        ax.grid(True, alpha=0.3)
        sns.despine()
        return cls._fig_to_base64(fig)

    @classmethod
    def salary_by_sector(cls, df) -> str:
        by_sector = AnalysisService.by_sector(df)
        fig, ax = plt.subplots(figsize=(10, 6))
        colors = sns.color_palette('viridis', len(by_sector))
        ax.barh(by_sector['sektor'], by_sector['wynagrodzenie'], color=colors)
        ax.set_title('Średnie wynagrodzenie brutto wg sektora gospodarki', fontsize=14)
        ax.set_xlabel('Wynagrodzenie brutto [PLN]')
        ax.grid(True, axis='x', alpha=0.3)
        sns.despine()
        return cls._fig_to_base64(fig)

    @classmethod
    def salary_by_voivodeship(cls, df) -> str:
        by_voiv = AnalysisService.by_voivodeship(df)
        fig, ax = plt.subplots(figsize=(10, 8))
        colors = sns.color_palette('coolwarm', len(by_voiv))
        ax.barh(by_voiv['wojewodztwo'], by_voiv['wynagrodzenie'], color=colors)
        ax.set_title('Średnie wynagrodzenie brutto wg województwa', fontsize=14)
        ax.set_xlabel('Wynagrodzenie brutto [PLN]')
        ax.grid(True, axis='x', alpha=0.3)
        sns.despine()
        return cls._fig_to_base64(fig)

    @classmethod
    def salary_growth(cls, df) -> str:
        yearly = AnalysisService.yearly_growth(df)
        fig, ax = plt.subplots(figsize=(10, 5))
        colors = ['#4CAF50' if v >= 0 else '#F44336' for v in yearly['wzrost_pct']]
        ax.bar(yearly['rok'], yearly['wzrost_pct'], color=colors)
        ax.set_title('Dynamika wzrostu wynagrodzeń rok do roku [%]', fontsize=14)
        ax.set_xlabel('Rok')
        ax.set_ylabel('Zmiana [%]')
        ax.axhline(y=0, color='black', linewidth=0.5)
        ax.grid(True, axis='y', alpha=0.3)
        sns.despine()
        return cls._fig_to_base64(fig)
