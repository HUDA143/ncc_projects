# models/hydraulic_jack_inspection.py
from odoo import models, fields, api


class HydraulicJackInspection(models.Model):
    _name = 'hydraulic.jack.inspection'
    _description = 'Hydraulic Jack Inspection'
    _order = 'inspection_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)
    inspection_year = fields.Integer(string='Inspection Year', default=lambda self: fields.Date.today().year)

    # Inspection Lines
    inspection_line_ids = fields.One2many('hydraulic.jack.inspection.line', 'inspection_id',
                                          string='Jack Inspection Lines')

    # Comments Log
    comments_log_ids = fields.One2many('hydraulic.jack.comments.log', 'inspection_id', string='Comments Log')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_hydraulic_jack_inspection_report').report_action(self)


class HydraulicJackInspectionLine(models.Model):
    _name = 'hydraulic.jack.inspection.line'
    _description = 'Hydraulic Jack Inspection Line'
    _order = 'sequence'

    inspection_id = fields.Many2one('hydraulic.jack.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=1)
    id_no = fields.Char(string='ID NO')
    department = fields.Char(string='Department')
    location = fields.Char(string='Location')

    # Quarterly Inspections
    first_quarter = fields.Char(string='1st Quarter')
    second_quarter = fields.Char(string='2nd Quarter')
    third_quarter = fields.Char(string='3rd Quarter')
    fourth_quarter = fields.Char(string='4th Quarter')

    # Inspector Information for each quarter
    q1_date = fields.Date(string='Q1 Date')
    q1_inspector = fields.Char(string='Q1 Inspector')
    q1_comments = fields.Text(string='Q1 Comments')

    q2_date = fields.Date(string='Q2 Date')
    q2_inspector = fields.Char(string='Q2 Inspector')
    q2_comments = fields.Text(string='Q2 Comments')

    q3_date = fields.Date(string='Q3 Date')
    q3_inspector = fields.Char(string='Q3 Inspector')
    q3_comments = fields.Text(string='Q3 Comments')

    q4_date = fields.Date(string='Q4 Date')
    q4_inspector = fields.Char(string='Q4 Inspector')
    q4_comments = fields.Text(string='Q4 Comments')


class HydraulicJackCommentsLog(models.Model):
    _name = 'hydraulic.jack.comments.log'
    _description = 'Hydraulic Jack Comments Log'
    _order = 'sequence'

    inspection_id = fields.Many2one('hydraulic.jack.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=1)
    id_no = fields.Char(string='ID NO')
    comments = fields.Text(string='Comments')

