# models/hearing_conservation_survey.py

from odoo import models, fields, api
from datetime import datetime


class HearingConservationSurvey(models.Model):
    _name = 'hearing.conservation.survey'
    _description = 'Hearing Conservation Survey'
    _order = 'survey_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area', required=True)
    department = fields.Char(string='Department', required=True)
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Selection([
        ('construction', 'Construction'),
        ('maintenance', 'Maintenance'),
        ('operation', 'Operation'),
        ('inspection', 'Inspection')
    ], string='Project Type', required=True)
    contract_no = fields.Char(string='Contract No.')

    # Survey Details
    survey_date = fields.Date(string='Survey Date', default=fields.Date.today, required=True)
    shift = fields.Selection([
        ('day', 'Day Shift'),
        ('night', 'Night Shift'),
        ('rotating', 'Rotating Shift')
    ], string='Shift', required=True)
    instruments_used = fields.Text(string='Instruments in Use')
    weather_conditions = fields.Text(string='Weather Conditions')

    # Survey Lines
    survey_line_ids = fields.One2many(
        'hearing.conservation.survey.line',
        'survey_id',
        string='Survey Lines'
    )

    # Signatures and Approvals
    inspector_name = fields.Char(string='Inspector Name')
    inspector_signature = fields.Binary(string='Inspector Signature')
    site_manager_name = fields.Char(string='Site Manager Name')
    site_manager_signature = fields.Binary(string='Site Manager Signature')
    project_manager_name = fields.Char(string='Project Manager Name')
    project_manager_signature = fields.Binary(string='Project Manager Signature')
    section_date = fields.Date(string='Section Date')
    approved_by = fields.Char(string='Approved By')
    approved_signature = fields.Binary(string='Approved Signature')

    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    # Preparation Details
    date_prepared = fields.Date(string='Date Prepared', default=fields.Date.today)
    prepared_reference = fields.Char(string='Prepared Reference')
    verified_number = fields.Char(string='Verified Number')
    revision_date = fields.Date(string='Revision Date')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_hearing_conservation_survey_report').report_action(self)


class HearingConservationSurveyLine(models.Model):
    _name = 'hearing.conservation.survey.line'
    _description = 'Hearing Conservation Survey Line'


    survey_id = fields.Many2one('hearing.conservation.survey', string='Survey', ondelete='cascade')


    # Observation Details
    observation_activity = fields.Char(string='Observation/Activity/Area/Zone', required=True)
    noise_level_detected = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No')
    ], string='Noise Level Detected')
    actual_level_dba = fields.Float(string='Actual Level (dBA)')
    eight_hour_dba = fields.Float(string='8h-Day (dBA)')

    # Equipment and Source Information
    equipment_type = fields.Char(string='Equipment Type')
    noise_source = fields.Text(string='Noise Source Description')

    # Hierarchy of Controls
    hierarchy_control = fields.Selection([
        ('elimination', 'Elimination'),
        ('substitution', 'Substitution'),
        ('engineering', 'Engineering Controls'),
        ('administrative', 'Administrative Controls'),
        ('ppe', 'Personal Protective Equipment')
    ], string='Hierarchy of Controls')

    # Comments and Actions
    comments = fields.Text(string='Comments on Observation')
    action_taken = fields.Text(string='Action Taken to Rectify')
    completion_date = fields.Date(string='Completion Date')
    next_level_contact = fields.Char(string='Next Level Contact (If Required)')

    # Noise Level Scale (Hours permitted at different dBA levels)
    hours_90_dba = fields.Float(string='Hours at 90 dBA', default=8.0)
    hours_95_dba = fields.Float(string='Hours at 95 dBA', default=4.0)
    hours_100_dba = fields.Float(string='Hours at 100 dBA', default=2.0)
    hours_105_dba = fields.Float(string='Hours at 105 dBA', default=1.0)
    hours_110_dba = fields.Float(string='Hours at 110 dBA', default=0.5)
    hours_115_dba = fields.Float(string='Hours at 115 dBA', default=0.25)
    hours_120_dba = fields.Float(string='Hours at 120 dBA', default=0.125)
    hours_125_dba = fields.Float(string='Hours at 125 dBA', default=0.125)
    hours_130_dba = fields.Float(string='Hours at 130 dBA', default=0.125)
    hours_140_dba = fields.Float(string='Hours at 140 dBA', default=0.125)

    status = fields.Selection([
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('verified', 'Verified')
    ], default='pending', string='Status')

