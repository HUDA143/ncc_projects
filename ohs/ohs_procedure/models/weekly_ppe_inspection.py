from odoo import models, fields, api


class PPEInspection(models.Model):
    _name = 'weekly.ppe.inspection'
    _description = 'Weekly Personal Protective Equipment Inspection'
    _order = 'date desc'

    name = fields.Char(string='Inspection Reference', required=True, copy=False, readonly=True, default='New')
    date = fields.Date(string='Inspection Date', required=True, default=fields.Date.context_today)
    week = fields.Char(string='Week', required=True)

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspector Information
    inspector_name = fields.Char(string='Name of Inspector', required=True)
    inspector_signature = fields.Binary(string='Inspector Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    # Inspection Lines
    weekly_ppe_inspection_line_ids = fields.One2many('weekly.ppe.inspection.line', 'weekly_inspection_id', string='Inspection Lines')

    # Comments
    weekly_ppe_comments_ids = fields.One2many('weekly.ppe.inspection.comment', 'weekly_inspection_id', string='Comments')

    def action_pdf_report(self):
        # pass
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_weekly_ppe_inspection').report_action(self)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('ppe.inspection') or 'New'
        return super(PPEInspection, self).create(vals)


class PPEInspectionLine(models.Model):
    _name = 'weekly.ppe.inspection.line'
    _description = 'PPE Inspection Line'

    weekly_inspection_id = fields.Many2one('weekly.ppe.inspection', string='Inspection', ondelete='cascade')
    date = fields.Date(string='Date', required=True)
    employee_id = fields.Many2one('hr.employee', string='Employee')
    id_no = fields.Char(string='ID No.')
    employee_name = fields.Char(string='Name', required=True)

    # PPE Items Inspection Status
    hardhat = fields.Char(string='Hardhat', default='OK')
    safety_shoes = fields.Char(string='Safety Shoes', default='OK')
    eye_protection = fields.Char(string='Eye Protection', default='OK')
    gloves = fields.Char(string='Gloves', default='OK')
    ear_plugs = fields.Char(string='Ear Plugs', default='OK')
    ear_muffs = fields.Char(string='Ear Muffs', default='OK')
    dust_mask = fields.Char(string='Dust Mask', default='OK')
    respirator = fields.Char(string='Respirator', default='OK')
    safety_vest = fields.Char(string='Safety Vest', default='OK')
    arc_flash_clothing = fields.Char(string='Arc Flash Clothing', default='OK')


class PPEInspectionComment(models.Model):
    _name = 'weekly.ppe.inspection.comment'
    _description = 'PPE Inspection Comment'

    weekly_inspection_id = fields.Many2one('weekly.ppe.inspection', string='Inspection', ondelete='cascade')
    id_no = fields.Char(string='ID No.')
    comment = fields.Text(string='Comment', required=True)