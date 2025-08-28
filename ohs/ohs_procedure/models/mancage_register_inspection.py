from odoo import models, fields, api


class MancageInspection(models.Model):
    _name = 'mancage.inspection'
    _description = 'Man Cage Register & Inspection'
    _order = 'cage_number, year desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Cage Information
    cage_number = fields.Char(string='Cage No:', required=True)
    cage_location = fields.Text(string='Location of Cage')
    mml_rated_capacity = fields.Char(string='MML / Rated Capacity')
    max_persons = fields.Integer(string='Max No of Persons')
    year = fields.Integer(string='Year', required=True, default=lambda self: fields.Date.today().year)

    # Monthly Inspection Results
    january_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='January')
    february_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='February')
    march_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='March')
    april_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='April')
    may_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='May')
    june_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='June')
    july_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='July')
    august_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='August')
    september_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='September')
    october_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='October')
    november_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='November')
    december_result = fields.Selection([('ok', 'OK'), ('x', 'X')], string='December')

    # Inspection Details
    inspection_line_ids = fields.One2many('mancage.inspection.line', 'inspection_id', string='Inspection Items')

    # Signature Information
    checked_by_name = fields.Char(string='Checked By Name')
    checked_by_designation = fields.Char(string='Checked By Designation')
    reviewed_by_name = fields.Char(string='Reviewed By Name')
    reviewed_by_designation = fields.Char(string='Reviewed By Designation')
    approved_by_name = fields.Char(string='Approved By Name')
    approved_by_designation = fields.Char(string='Approved By Designation')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_mancage_inspection').report_action(self)

    # Corrective Actions
    corrective_action_ids = fields.One2many('mancage.corrective.action', 'inspection_id', string='Corrective Actions')


class MancageInspectionLine(models.Model):
    _name = 'mancage.inspection.line'
    _description = 'Man Cage Inspection Line Items'

    inspection_id = fields.Many2one('mancage.inspection', string='Inspection', required=True)
    category = fields.Selection([
        ('welds', 'WELDS'),
        ('safety_latches', 'SAFETY LATCHES'),
        ('generals', 'GENERALS')
    ], string='Category', required=True)

    item_code = fields.Char(string='Item Code')
    description = fields.Text(string='Description', required=True)

    # Monthly Results for each inspection item
    january = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Jan')
    february = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Feb')
    march = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Mar')
    april = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Apr')
    may = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='May')
    june = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Jun')
    july = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Jul')
    august = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Aug')
    september = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Sep')
    october = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Oct')
    november = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Nov')
    december = fields.Selection([('ok', 'OK'), ('x', 'X'), ('na', 'N/A')], string='Dec')


class MancageCorrectiveAction(models.Model):
    _name = 'mancage.corrective.action'
    _description = 'Man Cage Corrective Action'

    inspection_id = fields.Many2one('mancage.inspection', string='Inspection', required=True)
    cage_number = fields.Char(string='Cage No.', related='inspection_id.cage_number', readonly=True)
    remedial_action = fields.Text(string='Remedial Action', required=True)
    by_whom = fields.Char(string='By Whom')
    action_date = fields.Date(string='Action Date')
    status = fields.Selection([
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed')
    ], string='Status', default='pending')