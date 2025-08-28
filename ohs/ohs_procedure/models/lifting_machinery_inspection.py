# models/lifting_machinery_inspection.py
from odoo import models, fields, api


class LiftingMachineryInspection(models.Model):
    _name = 'lifting.machinery.inspection'
    _description = 'Monthly Lifting Machinery Inspection'
    _order = 'inspection_date desc'

    name = fields.Char(string='Inspection No.', required=True, copy=False, readonly=True, default='New')

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection Details
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.context_today)
    inspection_year = fields.Integer(string='Year', compute='_compute_inspection_year', store=True)

    # Equipment Lines
    equipment_line_ids = fields.One2many('lifting.machinery.equipment.line', 'inspection_id', string='Equipment Lines')

    # Approval Section
    checked_by_name = fields.Char(string='Checked By Name')
    checked_by_designation = fields.Char(string='Checked By Designation')
    checked_by_signature = fields.Binary(string='Checked By Signature')

    reviewed_by_name = fields.Char(string='Reviewed By Name')
    reviewed_by_designation = fields.Char(string='Reviewed By Designation')
    reviewed_by_signature = fields.Binary(string='Reviewed By Signature')

    approved_by_name = fields.Char(string='Approved By Name')
    approved_by_designation = fields.Char(string='Approved By Designation')
    approved_by_signature = fields.Binary(string='Approved By Signature')

    # Comments
    comments_ids = fields.One2many('lifting.machinery.comments', 'inspection_id', string='Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('approved', 'Approved')
    ], default='draft', string='State')

    @api.depends('inspection_date')
    def _compute_inspection_year(self):
        for record in self:
            if record.inspection_date:
                record.inspection_year = record.inspection_date.year
            else:
                record.inspection_year = fields.Date.context_today(self).year

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_lifting_machinery_inspection_report').report_action(self)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('lifting.machinery.inspection') or 'New'
        return super(LiftingMachineryInspection, self).create(vals)


class LiftingMachineryEquipmentLine(models.Model):
    _name = 'lifting.machinery.equipment.line'
    _description = 'Lifting Machinery Equipment Line'

    inspection_id = fields.Many2one('lifting.machinery.inspection', string='Inspection', ondelete='cascade')
    manufacturer_serial_no = fields.Char(string='Manufacturer Serial No.')
    department = fields.Char(string='Department')
    location = fields.Char(string='Location')

    # Monthly inspection fields (J-D for Jan-Dec)
    january = fields.Char(string='Jan')
    february = fields.Char(string='Feb')
    march = fields.Char(string='Mar')
    april = fields.Char(string='Apr')
    may = fields.Char(string='May')
    june = fields.Char(string='Jun')
    july = fields.Char(string='Jul')
    august = fields.Char(string='Aug')
    september = fields.Char(string='Sep')
    october = fields.Char(string='Oct')
    november = fields.Char(string='Nov')
    december = fields.Char(string='Dec')


class LiftingMachineryComments(models.Model):
    _name = 'lifting.machinery.comments'
    _description = 'Lifting Machinery Comments'

    inspection_id = fields.Many2one('lifting.machinery.inspection', string='Inspection', ondelete='cascade')
    id_no = fields.Char(string='ID No')
    comments_log = fields.Text(string='Comments Log')