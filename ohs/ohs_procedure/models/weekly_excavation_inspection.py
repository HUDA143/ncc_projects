from odoo import models, fields, api
from datetime import date

from odoo.exceptions import ValidationError


class ExcavationInspection(models.Model):
    _name = 'weekly.excavation.inspection'
    _description = 'Weekly Excavation Integrity Inspection'
    _order = 'inspection_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area', required=True)
    department = fields.Char(string='Department', required=True)
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name', required=True)
    project_type = fields.Char(string='Project Type', required=True)
    contract_no = fields.Char(string='Contract No.', required=True)
    location = fields.Char(string='Location', required=True)
    inspection_date = fields.Date(string='Date', required=True, default=fields.Date.today)

    # Inspection Items
    inspection_line_ids = fields.One2many('weekly.excavation.inspection.line', 'inspection_id', string='Inspection Items')

    # Footer Information
    site_engineer = fields.Char(string='Site Engineer')
    site_engineer_signature = fields.Binary(string='Site Engineer Signature')
    site_engineer_date = fields.Date(string='Site Engineer Date')

    construction_manager = fields.Char(string='Construction/Site Manager')
    construction_manager_signature = fields.Binary(string='Construction Manager Signature')
    construction_manager_date = fields.Date(string='Construction Manager Date')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('completed', 'Completed'),
        ('closed', 'Closed')
    ], string='Status', default='draft')


    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_weekly_excavation_inspection').report_action(self)

    @api.model
    def create(self, vals):
        # Create inspection with predefined checklist items
        inspection = super(ExcavationInspection, self).create(vals)
        self._create_default_inspection_lines(inspection)
        return inspection

    def _create_default_inspection_lines(self, inspection):
        """Create default inspection checklist items"""
        default_items = [
            # Shoring items (1-5)
            {
                'sequence': 1,
                'category': 'shoring',
                'item_description': 'The wall of the shoring system was not displaced or broken',
            },
            {
                'sequence': 2,
                'category': 'shoring',
                'item_description': 'The wall of shoring is made up of strong materials',
            },
            {
                'sequence': 3,
                'category': 'shoring',
                'item_description': 'No deformation or excessive deflection on the shoring wall/sheeting',
            },
            {
                'sequence': 4,
                'category': 'shoring',
                'item_description': 'Bracing system / raking support securely fastened',
            },
            {
                'sequence': 5,
                'category': 'shoring',
                'item_description': 'Bracing system resting on a strong and stable surface',
            },
            # Sloping and Benching items (6-9)
            {
                'sequence': 6,
                'category': 'sloping_benching',
                'item_description': 'Slope angle is as per the standard',
            },
            {
                'sequence': 7,
                'category': 'sloping_benching',
                'item_description': 'Safe angle of repose maintained',
            },
            {
                'sequence': 8,
                'category': 'sloping_benching',
                'item_description': 'No cave-ins or excessive erosion of soil',
            },
            {
                'sequence': 9,
                'category': 'sloping_benching',
                'item_description': 'No visible cracks or deterioration on the sides of the excavation',
            },
            # General Safety items (10-20)
            {
                'sequence': 10,
                'category': 'general_safety',
                'item_description': 'No groundwater in the excavation',
            },
            {
                'sequence': 11,
                'category': 'general_safety',
                'item_description': 'Adequate access is provided and firmly secured',
            },
            {
                'sequence': 12,
                'category': 'general_safety',
                'item_description': 'Excavation work does not jeopardise the stability of any adjacent structure',
            },
            {
                'sequence': 13,
                'category': 'general_safety',
                'item_description': 'Excavation work alongside roads is adequately supported',
            },
            {
                'sequence': 14,
                'category': 'general_safety',
                'item_description': 'Exposed underground services are properly supported and protected',
            },
            {
                'sequence': 15,
                'category': 'general_safety',
                'item_description': 'Adequate barriers/fencing provided',
            },
            {
                'sequence': 16,
                'category': 'general_safety',
                'item_description': 'Spoils and loose boulders were cleared off from the edge of the excavation',
            },
            {
                'sequence': 17,
                'category': 'general_safety',
                'item_description': 'Excavation warning sign provided',
            },
            {
                'sequence': 18,
                'category': 'general_safety',
                'item_description': 'The edges of the excavation are provided with hazard warning lights at night',
            },
            {
                'sequence': 19,
                'category': 'general_safety',
                'item_description': 'Heavy equipment or machinery not erected or permitted to operate near the edge of the excavation',
            },
            {
                'sequence': 20,
                'category': 'general_safety',
                'item_description': 'Excavation free of suffocating, toxic, and explosive gases',
            },
        ]

        for item_data in default_items:
            item_data['inspection_id'] = inspection.id
            self.env['weekly.excavation.inspection.line'].create(item_data)


class ExcavationInspectionLine(models.Model):
    _name = 'weekly.excavation.inspection.line'
    _description = 'Excavation Inspection Line Item'
    _order = 'sequence'

    inspection_id = fields.Many2one('weekly.excavation.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='No.', required=True)
    category = fields.Selection([
        ('shoring', 'Shoring'),
        ('sloping_benching', 'Sloping and Benching'),
        ('general_safety', 'General Safety')
    ], string='Category', required=True)
    item_description = fields.Text(string='Item Description & Reference', required=True)

    # Inspection Results
    yes = fields.Boolean(string='Yes')
    no = fields.Boolean(string='No')
    na = fields.Boolean(string='N/A')

    observation_recommendation = fields.Text(string='Observation & Recommendation')
    due_date = fields.Date(string='Due Date')
    responsible_person = fields.Char(string='Responsible Person')
    closed_out = fields.Boolean(string='Closed Out')

    @api.constrains('yes', 'no', 'na')
    def _check_single_selection(self):
        """Ensure only one option is selected"""
        for record in self:
            selected_count = sum([record.yes, record.no, record.na])
            if selected_count > 1:
                raise ValidationError("Please select only one option: Yes, No, or N/A")
