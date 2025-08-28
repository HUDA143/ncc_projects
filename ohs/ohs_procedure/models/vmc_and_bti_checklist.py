from odoo import models, fields, api
from datetime import datetime, timedelta


class CraneInspection(models.Model):
    _name = 'crane.inspection'
    _description = 'Vehicle Mounted Crane Inspection'
    _order = 'inspection_date desc'

    operating_area = fields.Char(string="Operating Area")
    department = fields.Char(string="Department")
    project_name = fields.Char(string="Project Name")
    contractor_name = fields.Char(string="Contractor Name")
    project_type = fields.Char(string="Project Type")
    contract_no = fields.Char(string="Contract No.")

    operator_name = fields.Char(string="Operator Name")
    crane_make_type = fields.Char(string="Crane Make & Type")
    year_of_manufacture = fields.Char(string="Year of Manufacture")
    registration_no = fields.Char(string="Registration No.")
    crane_id_no = fields.Char(string="Crane ID No.")

    inspection_line_ids = fields.One2many(
        'crane.inspection.line',
        'inspection_id',
        string="Inspection Items"
    )

    week_date = fields.Date(string="Week Date")
    inspection_date = fields.Date(string="Date", default=fields.Date.today)

    operator_signature = fields.Binary(string="Operator Signature")
    supervisor_name = fields.Char(string="Supervisor Name")
    supervisor_signature = fields.Binary(string="Supervisor Signature")
    safety_officer_name = fields.Char(string="Safety Officer Name")
    safety_officer_signature = fields.Binary(string="Safety Officer Signature")

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    comments_log = fields.Text(string="Comments Log")

    @api.model
    def create(self, vals):
        """Override create to automatically populate inspection line items"""
        record = super(CraneInspection, self).create(vals)
        record._create_default_inspection_lines()
        return record

    def _create_default_inspection_lines(self):
        """Create default inspection line items based on the checklist"""
        inspection_items = [
            {
                'sequence': 1,
                'part_item': 'Outrigger',
                'description': 'Maintain horizontal / level surface for maximum extension, and more than 2 pads shall not be used'
            },
            {
                'sequence': 2,
                'part_item': 'Outrigger Extension Pin',
                'description': 'Fully extended and secured in position'
            },
            {
                'sequence': 3,
                'part_item': 'Overload limiter',
                'description': 'When overloaded, lifting and load increasing movement will be stopped with an alarm sounding'
            },
            {
                'sequence': 4,
                'part_item': 'Over-winding prevention device',
                'description': 'Before a hook reaches the top, operation stops with an alarm sounding'
            },
            {
                'sequence': 5,
                'part_item': 'Hook & Sheave',
                'description': 'Hook latch is firmly fixed to prevent rope from being taken out Hook and sheave rotate smoothly.'
            },
            {
                'sequence': 6,
                'part_item': 'Brake & Clutch',
                'description': 'Normal function on brake, clutch, and controlling gear.'
            },
            {
                'sequence': 7,
                'part_item': 'Hydraulic system and cylinder',
                'description': 'No leakage, breakage, or abrasion on hydraulic motor, cylinder, and pipe'
            },
            {
                'sequence': 8,
                'part_item': 'Winding machine',
                'description': 'Installed in accordance per manufacturer standards to wind the rope properly from to end of rope'
            },
            {
                'sequence': 9,
                'part_item': 'Socket & wire rope termination',
                'description': 'Wire rope termination including wedge socket size safety standards shall be complied with.'
            },
            {
                'sequence': 10,
                'part_item': 'Emergency Stop button',
                'description': 'Power is shut off when button is pressed. Button shall be red and manual reset type.'
            },
            {
                'sequence': 11,
                'part_item': 'Slewing Device',
                'description': 'No loosening or damage on retaining bolts, and normal use of fixed pin of slewing device.'
            },
            {
                'sequence': 12,
                'part_item': 'Main Structures',
                'description': 'Condition of structural connection, without deformation, or cracks for body and cargo box, etc.'
            },
            {
                'sequence': 13,
                'part_item': 'Equipment setting',
                'description': 'No interference with high-voltage lines subsidence and ongoing work around the operation'
            },
            {
                'sequence': 14,
                'part_item': 'Battery',
                'description': 'The battery and its connections were safe'
            },
            {
                'sequence': 15,
                'part_item': 'Tires',
                'description': 'Tires, wheels, and tracks in good condition'
            },
            {
                'sequence': 16,
                'part_item': 'Leaks',
                'description': 'Fuel, Hydraulic & lube oils, water for leaks.'
            },
            {
                'sequence': 17,
                'part_item': 'Horn / Lights / Warning Lights',
                'description': 'Presence of Warning and indicator lights function'
            },
            {
                'sequence': 18,
                'part_item': 'Weather condition',
                'description': 'Weather (Wind > 21 Mph, Lightning, Rain Etc.)'
            },
            {
                'sequence': 19,
                'part_item': 'Working near to live lines',
                'description': 'Electrical lines (the MAD to EPL is 10 ft ≤ 50Kv add 4 inches of distance for every 10 Kv above 50 Kv. ((MAD) Minimum Approach Distance to any (EPL) Energized Power Line.))'
            },
            {
                'sequence': 20,
                'part_item': 'Fire extinguisher',
                'description': 'The presence of a Fire extinguisher in the mobile crane'
            },
            {
                'sequence': 21,
                'part_item': 'Work surfaces condition',
                'description': 'Work surfaces (Slope > 5 degrees, cracks, holes, debris, drops offs, ropes or cords, etc.)'
            }
        ]

        # Create inspection line items
        for item in inspection_items:
            self.env['crane.inspection.line'].create({
                'inspection_id': self.id,
                'sequence': item['sequence'],
                'part_item': item['part_item'],
                'description': item['description'],
            })

    def action_pdf_report(self):
        return self.env.ref('ohs_procedure.crane_inspection_report_action').report_action(self)

    def action_reset_inspection_lines(self):
        """Action to reset/recreate inspection lines if needed"""
        # Delete existing lines
        self.inspection_line_ids.unlink()
        # Create new default lines
        self._create_default_inspection_lines()
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }


class CraneInspectionItem(models.Model):
    _name = 'crane.inspection.item'
    _description = 'Crane Inspection Item Template'
    _order = 'sequence'

    sequence = fields.Integer(string='Sequence', default=10)
    name = fields.Char(string='Part Item', required=True)
    description = fields.Text(string='Description', required=True)
    reference_image = fields.Binary(string='Reference Image')
    is_active = fields.Boolean(string='Active', default=True)


class CraneInspectionLine(models.Model):
    _name = 'crane.inspection.line'
    _description = 'Crane Inspection Line'
    _order = 'sequence'

    sequence = fields.Integer(string="Sequence", default=10)
    inspection_id = fields.Many2one('crane.inspection', string="Inspection", ondelete='cascade')
    part_item = fields.Char(string="Part Item", required=True)
    description = fields.Text(string="Description")

    sunday_status = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('DEF', 'DEF - Defected/Missing'),
        ('NA', 'N/A - Not Applicable'),
    ], string="S")

    monday_status = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('DEF', 'DEF - Defected/Missing'),
        ('NA', 'N/A - Not Applicable'),
    ], string="M")

    tuesday_status = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('DEF', 'DEF - Defected/Missing'),
        ('NA', 'N/A - Not Applicable'),
    ], string="T")

    wednesday_status = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('DEF', 'DEF - Defected/Missing'),
        ('NA', 'N/A - Not Applicable'),
    ], string="W")

    thursday_status = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('DEF', 'DEF - Defected/Missing'),
        ('NA', 'N/A - Not Applicable'),
    ], string="TH")

    # Missing Saturday field - adding it
    saturday_status = fields.Selection([
        ('OK', 'OK - All in good condition'),
        ('DEF', 'DEF - Defected/Missing'),
        ('NA', 'N/A - Not Applicable'),
    ], string="SA")

    inspection_photo = fields.Binary(string="Inspection Photo")
    reference_photo = fields.Binary(string="Reference Photo")

    @api.model
    def get_status_display(self, status_value):
        """Helper method to get display value for status"""
        status_dict = {
            'OK': 'OK',
            'DEF': 'DEF',
            'NA': 'N/A'
        }
        return status_dict.get(status_value, '')