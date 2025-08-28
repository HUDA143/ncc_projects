from odoo import models, fields, api
from datetime import date


class IntrinsicSafeInspection(models.Model):
    _name = 'intrinsic.safe.inspection'
    _description = 'Intrinsically Safe Electrical Equipment Inspection'
    _order = 'date_inspection desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Equipment Lines
    equipment_line_ids = fields.One2many('intrinsic.safe.equipment.line', 'inspection_id', string='Equipment Lines')

    # Inspector Information
    date_inspection = fields.Date(string='Date of Inspection', default=fields.Date.today)
    inspector_name = fields.Char(string='Name of Inspector')
    inspector_signature = fields.Binary(string='Signature')
    total_equipment = fields.Integer(string='Total Equipment', compute='_compute_total_equipment', store=True)
    defective_count = fields.Integer(string='Defective Equipment', compute='_compute_defective_count', store=True)

    # Comments
    comments_line_ids = fields.One2many('intrinsic.safe.comments', 'inspection_id', string='Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    name = fields.Char(string='Reference', default='New', readonly=True)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('intrinsic.safe.inspection') or 'New'
        return super(IntrinsicSafeInspection, self).create(vals)

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_intrinsic_safe_inspection').report_action(self)

class IntrinsicSafeEquipmentLine(models.Model):
    _name = 'intrinsic.safe.equipment.line'
    _description = 'Equipment Inspection Line'

    inspection_id = fields.Many2one('intrinsic.safe.inspection', string='Inspection', ondelete='cascade')
    id_no = fields.Char(string='ID NO', required=True)
    department = fields.Char(string='Department')
    location = fields.Char(string='Location')

    # Equipment details
    equipment_type = fields.Char(string='Equipment Type')
    manufacturer = fields.Char(string='Manufacturer')
    model = fields.Char(string='Model')
    serial_number = fields.Char(string='Serial Number')

    # Quarterly Inspections with improved selection
    first_quarter = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        # Mechanical Inspections
        ('m1', 'M1'), ('m2', 'M2'), ('m3', 'M3'), ('m4', 'M4'),
        ('m5', 'M5'), ('m6', 'M6'), ('m7', 'M7'),
        # Electrical Test
        ('e1', 'E1'), ('e2', 'E2'), ('e3', 'E3'), ('e4', 'E4'),
        # Classification of Equipment
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'),
        # Other
        ('o1', 'O1'), ('o2', 'O2'), ('o3', 'O3'), ('o4', 'O4'),
    ], string='1st Quarter')

    second_quarter = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('m1', 'M1'), ('m2', 'M2'), ('m3', 'M3'), ('m4', 'M4'),
        ('m5', 'M5'), ('m6', 'M6'), ('m7', 'M7'),
        ('e1', 'E1'), ('e2', 'E2'), ('e3', 'E3'), ('e4', 'E4'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'),
        ('o1', 'O1'), ('o2', 'O2'), ('o3', 'O3'), ('o4', 'O4'),
    ], string='2nd Quarter')

    third_quarter = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('m1', 'M1'), ('m2', 'M2'), ('m3', 'M3'), ('m4', 'M4'),
        ('m5', 'M5'), ('m6', 'M6'), ('m7', 'M7'),
        ('e1', 'E1'), ('e2', 'E2'), ('e3', 'E3'), ('e4', 'E4'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'),
        ('o1', 'O1'), ('o2', 'O2'), ('o3', 'O3'), ('o4', 'O4'),
    ], string='3rd Quarter')

    fourth_quarter = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('m1', 'M1'), ('m2', 'M2'), ('m3', 'M3'), ('m4', 'M4'),
        ('m5', 'M5'), ('m6', 'M6'), ('m7', 'M7'),
        ('e1', 'E1'), ('e2', 'E2'), ('e3', 'E3'), ('e4', 'E4'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'),
        ('o1', 'O1'), ('o2', 'O2'), ('o3', 'O3'), ('o4', 'O4'),
    ], string='4th Quarter')

    # Additional fields for tracking
    last_inspection_date = fields.Date(string='Last Inspection Date')
    next_inspection_date = fields.Date(string='Next Inspection Date')
    notes = fields.Text(string='Notes')

    # Computed field to check if equipment needs attention
    needs_attention = fields.Boolean(string='Needs Attention', compute='_compute_needs_attention', store=True)

    @api.depends('first_quarter', 'second_quarter', 'third_quarter', 'fourth_quarter')
    def _compute_needs_attention(self):
        attention_codes = ['elm', 'rep', 'm1', 'm2', 'm3', 'm4', 'm5', 'm6', 'm7',
                           'e1', 'e2', 'e3', 'e4', 'c1', 'c2', 'c4', 'o1', 'o2', 'o3', 'o4']
        for record in self:
            quarters = [record.first_quarter, record.second_quarter,
                        record.third_quarter, record.fourth_quarter]
            record.needs_attention = any(quarter in attention_codes for quarter in quarters if quarter)

    def get_code_description(self, code):
        """Get description for inspection codes"""
        descriptions = {
            'ok': 'All in good condition',
            'elm': 'Equipment lost or missing',
            'rep': 'Equipment being repaired',
            'c': 'Comments',
            # Mechanical Inspections
            'm1': 'The equipment has metal cracks or broken glass',
            'm2': 'Cables and cable entries are unsafe',
            'm3': 'Portable electrical equipment is unsafe',
            'm4': 'Cable armoring is not properly earthed',
            'm5': 'Clamps in poor condition',
            'm6': 'Joints in conduit runs and fittings are not secured',
            'm7': 'Metal equipment not earthed and certified for use',
            # Electrical Test
            'e1': 'Insulation resistance of the equipment is not acceptable',
            'e2': 'Regular earthing and polarity check are not carried out',
            'e3': 'Regular inspection of switches & plugs is not carried out',
            'e4': 'Regular inspection of the electrical panel was not carried out',
            # Classification of Equipment
            'c1': 'Equipment unsuitable for the specific hazardous location',
            'c2': 'Illegal modifications or make shifts repairs have been made',
            'c3': 'Equipment sealed according to requirements',
            'c4': 'Total installation of equipment considered unsafe',
            # Other
            'o1': 'Applicable safety signs are not posted at the entrance to the areas',
            'o2': 'Safety signs not in good condition',
            'o3': 'Potential environmental impacts have not been identified',
            'o4': 'Not in good state of repair',
        }
        return descriptions.get(code, code)


class IntrinsicSafeComments(models.Model):
    _name = 'intrinsic.safe.comments'
    _description = 'Inspection Comments'

    inspection_id = fields.Many2one('intrinsic.safe.inspection', string='Inspection', ondelete='cascade')
    id_no = fields.Char(string='ID NO', required=True)
    comments_log = fields.Text(string='Comments Log', required=True)
    date_comment = fields.Date(string='Comment Date', default=fields.Date.today)
    user_id = fields.Many2one('res.users', string='User', default=lambda self: self.env.user)