# -*- coding: utf-8 -*-
from odoo import models, fields, api


class LadderInspection(models.Model):
    _name = 'ladder.inspection'
    _description = 'Portable Ladder Inspection Checklist'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(
        string='Reference',
        required=True,
        readonly=True,
        default=lambda self: 'New',
        tracking=True
    )
    inspection_date = fields.Date(
        string='Date of Inspection',
        default=fields.Date.today,
        tracking=True
    )
    operating_area = fields.Char(string='Operating Area', tracking=True)
    department = fields.Char(string='Department', tracking=True)
    project_name = fields.Char(string='Project Name', tracking=True)
    contractor_name = fields.Char(string='Contractor Name', tracking=True)
    project_type = fields.Char(string='Project Type', tracking=True)
    contract_no = fields.Char(string='Contract No.', tracking=True)

    inspector_name = fields.Char(string='Name of Inspector', tracking=True)
    inspector_signature = fields.Binary(string='Signature', tracking=True)
    manager_name = fields.Char(string='Manager Name', tracking=True)
    manager_signature = fields.Binary(string='Manager Signature', tracking=True)

    # Ladder condition items (L1-L16)
    l1 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L1. Loose rungs (move by hand)', tracking=True)
    l2 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L2. Loose nails, screws, bolts, etc', tracking=True)
    l3 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L3. Loose mounting bracket etc.', tracking=True)
    l4 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L4. Cracked, broken, split, or bent rungs', tracking=True)
    l5 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L5. Splinters on stays or rungs', tracking=True)
    l6 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L6. Damaged/worn non-slip devices', tracking=True)
    l7 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L7. Unstable', tracking=True)
    l8 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L8. Loose or defective hinge spreaders', tracking=True)
    l9 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L9. Defective Centre guide for extension', tracking=True)
    l10 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L10. Defective extension locks', tracking=True)
    l11 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L11. Defective rope pulley', tracking=True)
    l12 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L12. Deterioration of rope', tracking=True)
    l13 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L13. Painting of wooden ladders needed', tracking=True)
    l14 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L14. No identification number', tracking=True)
    l15 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L15. Storage place not acceptable', tracking=True)
    l16 = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C')
    ], string='L16. Other - specify', tracking=True)

    # Monthly inspection tracking
    jan_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='January', tracking=True)
    feb_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='February', tracking=True)
    mar_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='March', tracking=True)
    apr_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='April', tracking=True)
    may_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='May', tracking=True)
    jun_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='June', tracking=True)
    jul_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='July', tracking=True)
    aug_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='August', tracking=True)
    sep_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='September', tracking=True)
    oct_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='October', tracking=True)
    nov_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='November', tracking=True)
    dec_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP')
    ], string='December', tracking=True)

    comments = fields.Text(string='Comments', tracking=True)
    id_no = fields.Char(string='ID NO', tracking=True)
    location = fields.Char(string='LOCATION', tracking=True)
    approval_date = fields.Date(string='Approval Date', tracking=True)

    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
        tracking=True
    )

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('ladder.inspection') or 'New'
        return super(LadderInspection, self).create(vals)

    def print_report(self):
        return self.env.ref('ohs_procedure.action_report_ladder_inspection').report_action(self)