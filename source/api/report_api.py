"""API JSON z danymi raportu (warstwa interfejsu programistycznego)."""

from flask import Blueprint, jsonify
from flask_login import login_required

from ..services.report_service import ReportService

api_bp = Blueprint('api', __name__, url_prefix='/api')


@api_bp.route('/report', methods=['GET'])
@login_required
def report_data():
    """Zwraca dane raportu w formacie JSON (bez wykresów)."""
    return jsonify(ReportService.generate_data_only())
