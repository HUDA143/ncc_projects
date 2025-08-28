from odoo import models, fields, api


class SafetyHarnessInspection(models.Model):
    _name = 'safety.harness.inspection'
    _description = 'Monthly Safety Harness Inspection'
    _rec_name = 'project_name'

    # Header fields
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspector_name = fields.Char(string='Inspector Name', required=True)
    year = fields.Char(string='Year', default=lambda self: str(fields.Date.today().year))



    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    # Inspection lines
    inspection_line_ids = fields.One2many('safety.harness.inspection.line', 'inspection_id', string='Inspection Lines')
    def action_pdf_report(self):
            self.ensure_one()
            return self.env.ref('ohs_procedure.action_report_safety_harness_inspection').report_action(self)




class SafetyHarnessInspectionLine(models.Model):
    _name = 'safety.harness.inspection.line'
    _description = 'Safety Harness Inspection Line'

    inspection_id = fields.Many2one('safety.harness.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='S.No.', default=1)
    harness_no = fields.Char(string='Harness No.')
    location_type = fields.Char(string='Location / Type')

    # Monthly inspection fields
    jan = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='JAN')
    feb = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='FEB')
    mar = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='MAR')
    apr = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='APR')
    may = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='MAY')
    jun = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='JUN')
    july = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='JULY')
    aug = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='AUG')
    sep = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='SEP')
    oct = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='OCT')
    nov = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='NOV')
    dec = fields.Selection([
        ('OK', 'OK'), ('ELM', 'ELM'), ('REP', 'REP'), ('C', 'C')
    ], string='DEC')