from odoo import models, fields, api


class ExplosiveToolInspection(models.Model):
    _name = 'explosive.tool.inspection'
    _description = 'Explosive Power Tool Quarterly Inspection'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')


    inspection_date = fields.Date(string='Inspection Date', required=True, default=fields.Date.today)
    inspector_id = fields.Many2one('res.users', string='Inspector', required=True, default=lambda self: self.env.user)
    signature = fields.Binary(string='Signature')

    # Tool Information
    tool_id_no = fields.Char(string='Tool ID Number', required=True)
    equipment_description = fields.Text(string='Equipment Description')

    # Quarterly Inspection Results
    q1_deviation = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('ELM', 'Equipment lost or missing'),
        ('REP', 'Equipment being repaired'),
        ('DEV1', 'Protective guard missing/broken'),
        ('DEV2', 'Firing mechanism faulty'),
        ('DEV3', 'Incorrect cartridges'),
        ('DEV4', 'Dirty/poorly maintained'),
        ('DEV5', 'Improper storage'),
        ('DEV6', 'Stored loaded'),
        ('DEV7', 'Warning notices missing'),
        ('DEV8', 'Other'),
    ], string='1st Quarter Deviation')
    q1_action = fields.Text(string='1st Quarter Action')
    q1_comments = fields.Text(string='1st Quarter Comments')

    q2_deviation = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('ELM', 'Equipment lost or missing'),
        ('REP', 'Equipment being repaired'),
        ('DEV1', 'Protective guard missing/broken'),
        ('DEV2', 'Firing mechanism faulty'),
        ('DEV3', 'Incorrect cartridges'),
        ('DEV4', 'Dirty/poorly maintained'),
        ('DEV5', 'Improper storage'),
        ('DEV6', 'Stored loaded'),
        ('DEV7', 'Warning notices missing'),
        ('DEV8', 'Other'),
    ], string='2nd Quarter Deviation')
    q2_action = fields.Text(string='2nd Quarter Action')
    q2_comments = fields.Text(string='2nd Quarter Comments')

    q3_deviation = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('ELM', 'Equipment lost or missing'),
        ('REP', 'Equipment being repaired'),
        ('DEV1', 'Protective guard missing/broken'),
        ('DEV2', 'Firing mechanism faulty'),
        ('DEV3', 'Incorrect cartridges'),
        ('DEV4', 'Dirty/poorly maintained'),
        ('DEV5', 'Improper storage'),
        ('DEV6', 'Stored loaded'),
        ('DEV7', 'Warning notices missing'),
        ('DEV8', 'Other'),
    ], string='3rd Quarter Deviation')
    q3_action = fields.Text(string='3rd Quarter Action')
    q3_comments = fields.Text(string='3rd Quarter Comments')

    q4_deviation = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('ELM', 'Equipment lost or missing'),
        ('REP', 'Equipment being repaired'),
        ('DEV1', 'Protective guard missing/broken'),
        ('DEV2', 'Firing mechanism faulty'),
        ('DEV3', 'Incorrect cartridges'),
        ('DEV4', 'Dirty/poorly maintained'),
        ('DEV5', 'Improper storage'),
        ('DEV6', 'Stored loaded'),
        ('DEV7', 'Warning notices missing'),
        ('DEV8', 'Other'),
    ], string='4th Quarter Deviation')
    q4_action = fields.Text(string='4th Quarter Action')
    q4_comments = fields.Text(string='4th Quarter Comments')

    spot_check_date = fields.Date(string='Spot Check/Audit Date')
    spot_check_initials = fields.Char(string='Spot Check Initials')

    compiled_by = fields.Char(string='Compiled By')
    compilation_date = fields.Date(string='Compilation Date')
    manager_name = fields.Char(string='Manager Name')
    approval_date = fields.Date(string='Approval Date')
    compiled_signature = fields.Binary(string='Compiled Signature')
    manager_signature = fields.Binary(string='Manager Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.report_action_explosive_tool_inspection').report_action(self)

