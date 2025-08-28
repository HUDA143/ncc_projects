from odoo import models, fields, api


class SafetyInspection(models.Model):
    _name = 'leadership.safety.inspection'
    _description = 'Safety Inspection'

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    location = fields.Char(string='Location')
    date = fields.Date(string='Date', default=fields.Date.today)
    inspection_leader = fields.Char(string='Person Leading the Inspection')
    team_members = fields.Text(string='Names of Team')

    # Inspection Items
    gi_1_1_clean_floors = fields.Selection([('y', 'Yes'), ('n', 'No'), ('na', 'N/A')],
                                           string='1.1 Floors clean and free of dangers')
    gi_1_1_floor_openings = fields.Selection([('y', 'Yes'), ('n', 'No'), ('na', 'N/A')],
                                             string='1.1 Floor openings covered')
    # Add all other GI items similarly...

    # Observations
    observation_ids = fields.One2many('safety.observation', 'inspection_id', string='Observations')

    # Follow-up actions
    action_ids = fields.One2many('safety.action', 'inspection_id', string='Actions')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('closed', 'Closed')
    ], string='Status', default='draft')
    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_leadership_safety_inspection_report').report_action(self)


class SafetyObservation(models.Model):
    _name = 'safety.observation'
    _description = 'Safety Observation'

    inspection_id = fields.Many2one('leadership.safety.inspection', string='Inspection')
    description = fields.Text(string='Observation')
    photo_before = fields.Binary(string='Photo Before')
    photo_after = fields.Binary(string='Photo After')
    risk_level = fields.Selection([
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low')
    ], string='Risk Level')
    action_taken = fields.Text(string='Action Taken')


class SafetyAction(models.Model):
    _name = 'safety.action'
    _description = 'Safety Action'

    inspection_id = fields.Many2one('leadership.safety.inspection', string='Inspection')
    description = fields.Text(string='Action Description')
    responsible = fields.Many2one('res.users', string='Responsible')
    deadline = fields.Date(string='Deadline')
    status = fields.Selection([
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed')
    ], string='Status', default='pending')