from odoo import models, fields, api
from datetime import datetime, date
from dateutil.relativedelta import relativedelta

class JobObservationReport(models.AbstractModel):
    _name = 'report.ohs_procedure.job_observation_report_template'
    _description = 'Job Observation Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Prepare data for the report."""
        docs = self.env['job.observation'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'job.observation',
            'docs': docs,
        }
class CabinInspectionReport(models.AbstractModel):
    _name = 'report.ohs_procedure.portable_cabin_inspection_report_template'
    _description = 'Portable cabin Inspection Report'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Prepare data for the report."""
        docs = self.env['cabin.inspection'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'cabin.inspection',
            'docs': docs,
        }

class StackingInspectionReport(models.AbstractModel):
    _name = 'report.ohs_procedure.report_stacking_inspection'
    _description = 'QUARTERLY STACKING AND STORAGE INSPECTION'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Prepare data for the report."""
        docs = self.env['stacking.inspection'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'stacking.inspection',
            'docs': docs,
        }

class ManualHandlingAssessmentReport(models.AbstractModel):
    _name = 'report.ohs_procedure.report_stacking_inspection'
    _description = 'QUARTERLY STACKING AND STORAGE INSPECTION'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Prepare data for the report."""
        docs = self.env['manual.handling.assessment'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'manual.handling.assessment',
            'docs': docs,
        }


class ErgonomicsChecklistReport(models.AbstractModel):
    _name = 'report.ohs_procedure.report_ergonomics_checklist'
    _description = 'GENERAL ERGONOMICS CHECKLIST'

    @api.model
    def _get_report_values(self, docids, data=None):
        """Prepare data for the report."""
        docs = self.env['ergonomics.checklist'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'ergonomics.checklist',
            'docs': docs,
        }


