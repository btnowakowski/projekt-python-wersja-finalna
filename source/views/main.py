"""Widoki publiczne i raport (warstwa prezentacji)."""

from flask import Blueprint, jsonify, render_template
from flask_login import login_required

from ..services.report_service import ReportService

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    return render_template('index.html')


@main_bp.route('/healthz')
def healthz():
    """Endpoint dla orkiestratorów (Docker, k8s) – nie wymaga uwierzytelnienia."""
    return jsonify(status='ok'), 200


@main_bp.route('/report')
@login_required
def report():
    # Wykresy są renderowane po stronie klienta (Chart.js z /api/report);
    # tu dostarczamy tylko dane i statystyki niezbędne do SSR (statystyki + tabele).
    data = ReportService.generate_data_only()
    return render_template('report.html', data=data)
