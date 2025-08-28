from odoo import models, fields, api


class VentilationSurvey(models.Model):
    _name = 'ventilation.survey'
    _description = 'Ventilation Survey'




    # Header Information
    operating_area = fields.Char(string='Operating Area')
    departments = fields.Char(string='Departments')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    location = fields.Char(string='Location')
    survey_date = fields.Date(string='Date', default=fields.Date.context_today)
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    # Employee Complaints
    employee_complaints = fields.Text(string='Employee Complaints')

    # Other Observations
    other_observations = fields.Text(string='Other Observations')

    # Conducted By
    conducted_by = fields.Many2one('res.users', string='Conducted By', default=lambda self: self.env.user)
    site_manager_name = fields.Char(string='Site Manager Name')
    conducted_by_signature = fields.Binary(string='Conducted By Signature')
    site_manager = fields.Many2one('res.users', string='Site Manager')
    site_manager_signature = fields.Binary(string='Site Manager Signature')

    # Survey Items
    survey_line_ids = fields.One2many('ventilation.survey.line', 'survey_id', string='Survey Items')

    # Footer Information
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default='MAY 2021')
    approved_by = fields.Char(string='Approved By', default='QUSQS')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    def action_report_pdf(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_ventilation_survey').report_action(self)



class VentilationSurveyLine(models.Model):
    _name = 'ventilation.survey.line'
    _description = 'Ventilation Survey Items'

    survey_id = fields.Many2one('ventilation.survey', string='Survey', ondelete='cascade')
    item_observed = fields.Char(string='Item Observed')
    observation_comment = fields.Text(string='Observation Comment')
    recommendation = fields.Text(string='Recommendation')
    action_by = fields.Many2one('res.users', string='Action By')
    date_completed = fields.Date(string='Date Completed')

    # Category for grouping
    category = fields.Selection([
        ('irritating_fumes', 'Irritating Fumes'),
        ('dusts', 'Dusts'),
        ('mists_vapours', 'Mists or Vapours'),
        ('gasses', 'Gasses'),
        ('systems', 'Systems')],
        string='Category')