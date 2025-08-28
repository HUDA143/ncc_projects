from odoo import models, fields, api


class MachineGuardChecklist(models.Model):
    _name = 'machine.guard.checklist'
    _description = 'Machine Guard Checklist'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Checklist Items
    checklist_line_ids = fields.One2many('machine.guard.checklist.line', 'checklist_id', string='Checklist Items')

    # Inspector Information
    inspector_name = fields.Char(string='Name of Inspector')
    inspection_date = fields.Date(string='Date of Inspection')
    inspector_signature = fields.Binary(string='Inspector Signature')

    # Manager Information
    compiled_by = fields.Char(string='Compiled by')
    compiled_date = fields.Date(string='Compiled Date')
    compiler_signature = fields.Binary(string='Compiler Signature')
    manager_name = fields.Char(string='Manager Name')
    date_approved = fields.Date(string='Date Approved')
    manager_signature = fields.Binary(string='Manager Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_machine_guard_checklist').report_action(self)

    # Comments
    comments_ids = fields.One2many('machine.guard.checklist.comment', 'checklist_id', string='Comments')

    # Photos
    photo_ids = fields.One2many('machine.guard.checklist.photo', 'checklist_id', string='Photos')


class MachineGuardChecklistLine(models.Model):
    _name = 'machine.guard.checklist.line'
    _description = 'Machine Guard Checklist Line'

    checklist_id = fields.Many2one('machine.guard.checklist', string='Checklist', ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=10)
    guard_id_no = fields.Char(string='Guard ID No')
    location = fields.Char(string='Location')
    description = fields.Text(string='Description')

    # Quarterly Status
    q1_status = fields.Selection([
        ('ok', 'OK - All in good condition'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='1st Quarter')

    q2_status = fields.Selection([
        ('ok', 'OK - All in good condition'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='2nd Quarter')

    q3_status = fields.Selection([
        ('ok', 'OK - All in good condition'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='3rd Quarter')

    q4_status = fields.Selection([
        ('ok', 'OK - All in good condition'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='4th Quarter')


class MachineGuardChecklistComment(models.Model):
    _name = 'machine.guard.checklist.comment'
    _description = 'Machine Guard Checklist Comment'

    checklist_id = fields.Many2one('machine.guard.checklist', string='Checklist', ondelete='cascade')
    id_no = fields.Char(string='ID No')
    comment = fields.Text(string='Comment')


class MachineGuardChecklistPhoto(models.Model):
    _name = 'machine.guard.checklist.photo'
    _description = 'Machine Guard Checklist Photo'

    checklist_id = fields.Many2one('machine.guard.checklist', string='Checklist', ondelete='cascade')
    ref_no = fields.Char(string='Ref. No')
    photo = fields.Binary(string='Photo')
    photo_name = fields.Char(string='Photo Name')
    description = fields.Text(string='Description')
