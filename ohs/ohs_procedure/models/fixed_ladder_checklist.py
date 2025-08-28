# models/fixed_ladder_checklist.py

from odoo import models, fields, api


class FixedLadderChecklist(models.Model):
    _name = 'fixed.ladder.checklist'
    _description = 'Fixed Ladder Checklist'

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    inspection_date = fields.Date(string='Inspection Date')
    inspector_name = fields.Char(string='Name of Inspector')
    inspector_signature = fields.Binary(string='Signature')

    spot_check_audit = fields.Char(string='Spot-Check/Audit')

    checklist_line_ids = fields.One2many(
        'fixed.ladder.checklist.line',
        'checklist_id',
        string='Checklist Lines'
    )

    deviation_ids = fields.One2many(
        'fixed.ladder.deviation',
        'checklist_id',
        string='Deviations'
    )

    notes = fields.Text(string='Notes')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def print_report(self):
        return self.env.ref('ohs_procedure.action_report_fixed_ladder_checklist').report_action(self)

class FixedLadderChecklistLine(models.Model):
    _name = 'fixed.ladder.checklist.line'
    _description = 'Fixed Ladder Checklist Line'

    checklist_id = fields.Many2one('fixed.ladder.checklist', string='Checklist')
    id_no = fields.Char(string='ID NO')
    department = fields.Char(string='Department')
    location = fields.Char(string='Location')
    q1_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
    ], string='1st Quarter')
    q2_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
    ], string='2nd Quarter')
    q3_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
    ], string='3rd Quarter')
    q4_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
    ], string='4th Quarter')


class FixedLadderDeviation(models.Model):
    _name = 'fixed.ladder.deviation'
    _description = 'Fixed Ladder Deviation'

    checklist_id = fields.Many2one('fixed.ladder.checklist', string='Checklist')
    id_no = fields.Char(string='ID NO')
    action = fields.Text(string='Action')
    action_by = fields.Char(string='Action By')
    date_closed_out = fields.Date(string='Date Closed Out')