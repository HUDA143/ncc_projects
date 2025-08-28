# models/scba_inspection.py

from odoo import models, fields, api


class SCBAInspection(models.Model):
    _name = 'scba.inspection'
    _description = 'Self Contained Breathing Apparatus Inspection'

    operating_area = fields.Char(string="Operating Area")
    department = fields.Char(string="Department")
    project_name = fields.Char(string="Project Name")
    contractor_name = fields.Char(string="Contractor Name")
    project_type = fields.Char(string="Project Type")
    contract_no = fields.Char(string="Contract No.")

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    inspection_line_ids = fields.One2many(
        'scba.inspection.line', 'inspection_id', string="Inspection Lines")

    date_inspection = fields.Date(string="Date of Inspection", default=fields.Date.today)
    inspector_name = fields.Char(string="Name of Inspector")
    comments = fields.Text(string="Comments")

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_scba_inspection_report').report_action(self)


class SCBAInspectionLine(models.Model):
    _name = 'scba.inspection.line'
    _description = 'SCBA Inspection Line'

    inspection_id = fields.Many2one('scba.inspection', string="Inspection")
    id_no = fields.Char(string="ID NO")
    department = fields.Char(string="DEPARTMENT")
    location = fields.Char(string="LOCATION")

    q1_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('s1', 'S1'), ('s2', 'S2'), ('s3', 'S3'), ('s4', 'S4'), ('s5', 'S5'),
        ('s6', 'S6'), ('s7', 'S7'), ('s8', 'S8'), ('s9', 'S9'), ('s10', 'S10'),
        ('s11', 'S11'), ('s12', 'S12'), ('s13', 'S13'), ('s14', 'S14'),
    ], string="1st QUARTER")

    q2_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('s1', 'S1'), ('s2', 'S2'), ('s3', 'S3'), ('s4', 'S4'), ('s5', 'S5'),
        ('s6', 'S6'), ('s7', 'S7'), ('s8', 'S8'), ('s9', 'S9'), ('s10', 'S10'),
        ('s11', 'S11'), ('s12', 'S12'), ('s13', 'S13'), ('s14', 'S14'),
    ], string="2nd QUARTER")

    q3_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('s1', 'S1'), ('s2', 'S2'), ('s3', 'S3'), ('s4', 'S4'), ('s5', 'S5'),
        ('s6', 'S6'), ('s7', 'S7'), ('s8', 'S8'), ('s9', 'S9'), ('s10', 'S10'),
        ('s11', 'S11'), ('s12', 'S12'), ('s13', 'S13'), ('s14', 'S14'),
    ], string="3rd QUARTER")

    q4_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('s1', 'S1'), ('s2', 'S2'), ('s3', 'S3'), ('s4', 'S4'), ('s5', 'S5'),
        ('s6', 'S6'), ('s7', 'S7'), ('s8', 'S8'), ('s9', 'S9'), ('s10', 'S10'),
        ('s11', 'S11'), ('s12', 'S12'), ('s13', 'S13'), ('s14', 'S14'),
    ], string="4th QUARTER")

    comments_log = fields.Text(string="COMMENTS LOG")