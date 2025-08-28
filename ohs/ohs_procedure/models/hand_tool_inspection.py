from odoo import models, fields, api
from datetime import datetime


class HandToolInspection(models.Model):
    _name = 'hand.tool.inspection'
    _description = 'Hand Tool Inspection Control'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection Lines
    inspection_line_ids = fields.One2many('hand.tool.inspection.line', 'inspection_id', string='Inspection Items')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    @api.model
    def create(self, vals):
        """Override create to automatically add predefined inspection items"""
        record = super(HandToolInspection, self).create(vals)
        record._create_default_inspection_lines()
        return record

    def _create_default_inspection_lines(self):
        """Create default inspection lines for all predefined tools"""
        default_items = [
            ('brooms', 'BROOMS'),
            ('mops', 'MOPS'),
            ('squeegees', 'SQUEEGEES'),
            ('trolleys', 'TROLLEYS'),
            ('toolbox', 'TOOLBOX'),
            ('ring_spanners', 'RING SPANNERS'),
            ('screw_drivers', 'SCREW DRIVERS'),
            ('pliers', 'PLIERS'),
            ('chisels', 'CHISELS'),
            ('hammers', 'HAMMERS'),
            ('spades_shovels', 'SPADES / SHOVELS'),
            ('picks_gwala', 'PICKS / GWALA'),
            ('rakes', 'RAKES'),
            ('wheelbarrow', 'WHEELBARROW'),
            ('knives', 'KNIVES'),
            ('others', 'OTHERS'),
        ]

        inspection_lines = []
        for item_code, item_name in default_items:
            inspection_lines.append((0, 0, {
                'item_name': item_code,
                'inspection_id': self.id,
            }))

        self.write({'inspection_line_ids': inspection_lines})

    # Inspector Information
    inspector_name = fields.Char(string='Name of Inspectors')
    inspector_initials = fields.Char(string="Inspector's Initials")
    date_inspected = fields.Date(string='Date Inspected', default=fields.Date.context_today)
    spot_check_audit = fields.Char(string='Spot Check / Audit')

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_hand_tool_inspection').report_action(self)


class HandToolInspectionLine(models.Model):
    _name = 'hand.tool.inspection.line'
    _description = 'Hand Tool Inspection Line'

    inspection_id = fields.Many2one('hand.tool.inspection', string='Inspection', ondelete='cascade')
    item_name = fields.Selection([
        ('brooms', 'BROOMS'),
        ('mops', 'MOPS'),
        ('squeegees', 'SQUEEGEES'),
        ('trolleys', 'TROLLEYS'),
        ('toolbox', 'TOOLBOX'),
        ('ring_spanners', 'RING SPANNERS'),
        ('screw_drivers', 'SCREW DRIVERS'),
        ('pliers', 'PLIERS'),
        ('chisels', 'CHISELS'),
        ('hammers', 'HAMMERS'),
        ('spades_shovels', 'SPADES / SHOVELS'),
        ('picks_gwala', 'PICKS / GWALA'),
        ('rakes', 'RAKES'),
        ('wheelbarrow', 'WHEELBARROW'),
        ('knives', 'KNIVES'),
        ('others', 'OTHERS'),
    ], string='Item', required=True)

    # Monthly inspection data
    jan_lg = fields.Char(string='Jan LG')
    jan_dq = fields.Integer(string='Jan DQ')
    jan_tq = fields.Integer(string='Jan TQ')

    feb_lg = fields.Char(string='Feb LG')
    feb_dq = fields.Integer(string='Feb DQ')
    feb_tq = fields.Integer(string='Feb TQ')

    mar_lg = fields.Char(string='Mar LG')
    mar_dq = fields.Integer(string='Mar DQ')
    mar_tq = fields.Integer(string='Mar TQ')

    apr_lg = fields.Char(string='Apr LG')
    apr_dq = fields.Integer(string='Apr DQ')
    apr_tq = fields.Integer(string='Apr TQ')

    may_lg = fields.Char(string='May LG')
    may_dq = fields.Integer(string='May DQ')
    may_tq = fields.Integer(string='May TQ')

    jun_lg = fields.Char(string='Jun LG')
    jun_dq = fields.Integer(string='Jun DQ')
    jun_tq = fields.Integer(string='Jun TQ')

    jul_lg = fields.Char(string='Jul LG')
    jul_dq = fields.Integer(string='Jul DQ')
    jul_tq = fields.Integer(string='Jul TQ')

    aug_lg = fields.Char(string='Aug LG')
    aug_dq = fields.Integer(string='Aug DQ')
    aug_tq = fields.Integer(string='Aug TQ')

    sep_lg = fields.Char(string='Sep LG')
    sep_dq = fields.Integer(string='Sep DQ')
    sep_tq = fields.Integer(string='Sep TQ')

    oct_lg = fields.Char(string='Oct LG')
    oct_dq = fields.Integer(string='Oct DQ')
    oct_tq = fields.Integer(string='Oct TQ')

    nov_lg = fields.Char(string='Nov LG')
    nov_dq = fields.Integer(string='Nov DQ')
    nov_tq = fields.Integer(string='Nov TQ')

    dec_lg = fields.Char(string='Dec LG')
    dec_dq = fields.Integer(string='Dec DQ')
    dec_tq = fields.Integer(string='Dec TQ')