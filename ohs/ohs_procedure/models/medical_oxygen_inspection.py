from odoo import models, fields, api


class MedicalOxygenInspection(models.Model):
    _name = 'medical.oxygen.inspection'
    _description = 'Medical Oxygen Inspection'
    _order = 'date_inspection desc'


    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Selection([
        ('new', 'New Installation'),
        ('maintenance', 'Maintenance'),
        ('repair', 'Repair'),
        ('inspection', 'Inspection')
    ], string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection Details
    date_inspection = fields.Date(string='Date of Inspection', default=fields.Date.context_today)
    inspector_name = fields.Char(string='Inspector Name', required=True)
    inspector_signature = fields.Binary(string='Inspector Signature')

    # Equipment Lines
    equipment_line_ids = fields.One2many('medical.oxygen.equipment.line', 'inspection_id', string='Equipment Lines')

    # Comments
    comment_line_ids = fields.One2many('medical.oxygen.comment.line', 'inspection_id', string='Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_medical_oxygen_inspection').report_action(self)


class MedicalOxygenEquipmentLine(models.Model):
    _name = 'medical.oxygen.equipment.line'
    _description = 'Medical Oxygen Equipment Line'

    inspection_id = fields.Many2one('medical.oxygen.inspection', string='Inspection', required=True, ondelete='cascade')
    sequence = fields.Integer(string='S.No.', default=10)
    equipment_name = fields.Char(string='Equipment', required=True)
    oxygen_tank_no = fields.Char(string='Oxygen Tank No.')

    # Monthly Inspections
    jan = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='JAN')

    feb = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='FEB')

    mar = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='MAR')

    apr = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='APR')

    may = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='MAY')

    jun = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='JUN')

    jul = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='JUL')

    aug = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='AUG')

    sep = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='SEP')

    oct = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='OCT')

    nov = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='NOV')

    dec = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('dev1', 'DEV 1'),
        ('dev2', 'DEV 2'),
        ('dev3', 'DEV 3'),
        ('dev4', 'DEV 4'),
        ('dev5', 'DEV 5'),
        ('dev6', 'DEV 6'),
        ('dev7', 'DEV 7')
    ], string='DEC')


class MedicalOxygenCommentLine(models.Model):
    _name = 'medical.oxygen.comment.line'
    _description = 'Medical Oxygen Comment Line'

    inspection_id = fields.Many2one('medical.oxygen.inspection', string='Inspection', required=True, ondelete='cascade')
    date = fields.Date(string='Date', required=True)
    deviation = fields.Text(string='Deviation', required=True)
    action_taken = fields.Text(string='Action Taken', required=True)
    signature = fields.Binary(string='Signature')