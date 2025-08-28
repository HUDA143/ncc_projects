from odoo import models, fields, api


class PneumaticEquipmentInspection(models.Model):
    _name = 'pneumatic.equipment.inspection'
    _description = 'Pneumatic Equipment Quarterly Inspection'
    _rec_name = 'equipment_id'

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    equipment_id = fields.Char(string='Equipment ID', required=True)
    location = fields.Char(string='Location', required=True)

    # Quarterly inspection results
    q1_result = fields.Selection([
        ('ok', 'OK'),
        ('dev1', 'DEV 1 - Equipment ID cannot be read'),
        ('dev2', 'DEV 2 - Connections loose and poor condition'),
        ('dev3', 'DEV 3 - Lugging in poor condition'),
        ('dev4', 'DEV 4 - Air strainer dirty'),
        ('dev5', 'DEV 5 - Trigger faulty'),
        ('dev6', 'DEV 6 - Regulator missing or damaged'),
        ('dev7', 'DEV 7 - Governor not in working order'),
        ('dev8', 'DEV 8 - Max working pressure exceeded'),
        ('dev9', 'DEV 9 - Tool not lubricated'),
        ('dev10', 'DEV 10 - Hoses damaged'),
        ('dev11', 'DEV 11 - Guard'),
        ('dev12', 'DEV 12 - Other'),
        ('elm', 'ELM - Equipment lost or missing'),
        ('rep', 'REP - Equipment being repaired'),
        ('c', 'C - Comments')
    ], string='1st Quarter', default='ok')

    q2_result = fields.Selection([
        ('ok', 'OK'),
        ('dev1', 'DEV 1 - Equipment ID cannot be read'),
        ('dev2', 'DEV 2 - Connections loose and poor condition'),
        ('dev3', 'DEV 3 - Lugging in poor condition'),
        ('dev4', 'DEV 4 - Air strainer dirty'),
        ('dev5', 'DEV 5 - Trigger faulty'),
        ('dev6', 'DEV 6 - Regulator missing or damaged'),
        ('dev7', 'DEV 7 - Governor not in working order'),
        ('dev8', 'DEV 8 - Max working pressure exceeded'),
        ('dev9', 'DEV 9 - Tool not lubricated'),
        ('dev10', 'DEV 10 - Hoses damaged'),
        ('dev11', 'DEV 11 - Guard'),
        ('dev12', 'DEV 12 - Other'),
        ('elm', 'ELM - Equipment lost or missing'),
        ('rep', 'REP - Equipment being repaired'),
        ('c', 'C - Comments')
    ], string='2nd Quarter', default='ok')

    q3_result = fields.Selection([
        ('ok', 'OK'),
        ('dev1', 'DEV 1 - Equipment ID cannot be read'),
        ('dev2', 'DEV 2 - Connections loose and poor condition'),
        ('dev3', 'DEV 3 - Lugging in poor condition'),
        ('dev4', 'DEV 4 - Air strainer dirty'),
        ('dev5', 'DEV 5 - Trigger faulty'),
        ('dev6', 'DEV 6 - Regulator missing or damaged'),
        ('dev7', 'DEV 7 - Governor not in working order'),
        ('dev8', 'DEV 8 - Max working pressure exceeded'),
        ('dev9', 'DEV 9 - Tool not lubricated'),
        ('dev10', 'DEV 10 - Hoses damaged'),
        ('dev11', 'DEV 11 - Guard'),
        ('dev12', 'DEV 12 - Other'),
        ('elm', 'ELM - Equipment lost or missing'),
        ('rep', 'REP - Equipment being repaired'),
        ('c', 'C - Comments')
    ], string='3rd Quarter', default='ok')

    q4_result = fields.Selection([
        ('ok', 'OK'),
        ('dev1', 'DEV 1 - Equipment ID cannot be read'),
        ('dev2', 'DEV 2 - Connections loose and poor condition'),
        ('dev3', 'DEV 3 - Lugging in poor condition'),
        ('dev4', 'DEV 4 - Air strainer dirty'),
        ('dev5', 'DEV 5 - Trigger faulty'),
        ('dev6', 'DEV 6 - Regulator missing or damaged'),
        ('dev7', 'DEV 7 - Governor not in working order'),
        ('dev8', 'DEV 8 - Max working pressure exceeded'),
        ('dev9', 'DEV 9 - Tool not lubricated'),
        ('dev10', 'DEV 10 - Hoses damaged'),
        ('dev11', 'DEV 11 - Guard'),
        ('dev12', 'DEV 12 - Other'),
        ('elm', 'ELM - Equipment lost or missing'),
        ('rep', 'REP - Equipment being repaired'),
        ('c', 'C - Comments')
    ], string='4th Quarter', default='ok')

    # Inspector details
    inspector_name = fields.Char(string='Name of Inspector')
    inspection_date = fields.Date(string='Date of Inspection', default=fields.Date.context_today)
    inspector_signature = fields.Binary(string='Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    # Comments
    comments_ids = fields.One2many('pneumatic.equipment.comments', 'inspection_id', string='Comments')

    year = fields.Integer(string='Year', default=lambda self: fields.Date.context_today(self).year)

    _sql_constraints = [
        ('unique_equipment_year', 'unique(equipment_id, year)', 'Equipment can only have one inspection per year!')
    ]

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_pneumatic_equipment_inspection').report_action(self)

class PneumaticEquipmentComments(models.Model):
    _name = 'pneumatic.equipment.comments'
    _description = 'Pneumatic Equipment Inspection Comments'

    inspection_id = fields.Many2one('pneumatic.equipment.inspection', string='Inspection', ondelete='cascade')
    equipment_id = fields.Char(string='Equipment ID')
    comment = fields.Text(string='Comment')
