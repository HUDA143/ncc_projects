from datetime import datetime

from odoo import models, fields, api


class HygieneInspection(models.Model):
    _name = 'hygiene.inspection'
    _description = 'General Hygiene Inspection'
    _order = 'weekend_date desc'

    # Header Information
    operating_area = fields.Char('Operating Area')
    department = fields.Char('Department')
    project_name = fields.Char('Project Name')
    contractor_name = fields.Char('Contractor Name')
    project_type = fields.Char('Project Type')
    contract_no = fields.Char('Contract No.')
    location = fields.Char('Location')
    weekend_date = fields.Date('Weekend Date')

    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    # Inspector Information
    inspector_name = fields.Char('Inspector Name')
    inspector_date = fields.Date('Inspector Date')
    inspector_signature = fields.Binary('Inspector Signature')
    manager_name = fields.Char('Manager Name')
    manager_date = fields.Date('Manager Date')
    manager_signature = fields.Binary('Manager Signature')

    # Comments
    comments = fields.Text('Comments')

    # Daily Inspection Lines
    inspection_line_ids = fields.One2many('hygiene.inspection.line', 'inspection_id', 'Inspection Items')

    # Corrective Action Lines
    corrective_action_ids = fields.One2many('hygiene.corrective.action', 'inspection_id', 'Corrective Actions')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        # Create default inspection items when creating new record
        record = super(HygieneInspection, self).create(vals)
        self._create_default_inspection_items(record)
        return record

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.hygiene_inspection_report_action').report_action(self)

    def _create_default_inspection_items(self, record):
        """Create default inspection items based on the form structure"""
        inspection_items = [
            # TOILETS
            ('1', 'TOILETS', True),
            ('1.1', 'Sufficient', False),
            ('1.2', 'Clean, chemical toilets correct position and cleaned regularly.', False),
            ('1.3', 'Separate men/women', False),
            ('1.4', 'No damages (ie seats, cisterns, flushing, no leaks, blockages)', False),
            ('1.5', 'Partitions for privacy and in good order', False),
            ('1.6', 'Wash basins, no damages, leaks, soap, disinfectant.', False),
            ('1.7', 'Urinals clean, working, no blockages no leaks.', False),

            # CHANGE AREA
            ('2', 'CHANGE AREA', True),
            ('2.1', 'Sufficient, lighting, ventilation. (No changing in store/cement)', False),
            ('2.2', 'Area clean, disinfected.', False),
            ('2.3', 'No rubbish accumulation, sufficient refuse bins', False),

            # SHOWER/WASHING AREA
            ('3', 'SHOWER /WASHING AREA', True),
            ('3.1', 'Area clean, hygienic, good drainage.', False),
            ('3.2', 'Area demarcated screened off.', False),
            ('3.3', 'Hot water available.', False),

            # EATING AREAS
            ('4', 'EATING AREAS', True),
            ('4.1', 'Sufficient seating, dust free, clean, hygienic, dustbins available.', False),

            # KITCHEN
            ('5', 'KITCHEN', True),
            ('5.1', 'Floors clean, non-slip. Tables and chairs good condition.', False),
            ('5.2', 'Utensils clean, kitchen clean, disinfectant.', False),
            ('5.3', 'Hot water available, good ventilation and lighting.', False),
            ('5.4', 'Extinguisher in place, conditions of electrical equipment safe.', False),

            # CAFETERIA
            ('6', 'Cafeteria', True),
            ('6.1', 'Properly situated, clean, hygienic.', False),
            ('6.2', 'Refuse bins, no scraps, canopy provided.', False),
            ('6.3', 'Attendants practice sound hygiene practices.', False),
            ('6.4', 'Fly and rodent control.', False),
            ('6.5', 'Microwave oven and fridge clean, hygienic.', False),
            ('6.6', 'Extinguisher in place, conditions of electrical equipment safe.', False),

            # GENERAL
            ('7', 'GENERAL', True),
            ('7.1', 'Offices neat and tidy.', False),
            ('7.2', 'Sufficient lighting and ventilation.', False),
            ('7.3', 'Sufficient dustbins and waste removal program.', False),
            ('7.4', 'Chairs and desks safe and clean', False),
            ('7.5', 'Sufficient safety and emergency evacuation signage', False),
            ('7.6', 'Extinguisher in place, conditions of electrical equipment safe.', False),
        ]

        for item_no, description, is_header in inspection_items:
            self.env['hygiene.inspection.line'].create({
                'inspection_id': record.id,
                'item_no': item_no,
                'description': description,
                'is_header': is_header,
            })


class HygieneInspectionLine(models.Model):
    _name = 'hygiene.inspection.line'
    _description = 'Hygiene Inspection Line'
    _order = 'item_no'

    inspection_id = fields.Many2one('hygiene.inspection', 'Inspection', ondelete='cascade')
    item_no = fields.Char('No.', required=True)
    description = fields.Text('Inspection Item', required=True)
    is_header = fields.Boolean('Is Header', default=False)

    # Daily inspection fields
    saturday = fields.Selection([('OK', 'O.K.'), ('X', 'X'), ('NA', 'N/A')], 'SAT')
    sunday = fields.Selection([('OK', 'O.K.'), ('X', 'X'), ('NA', 'N/A')], 'SUN')
    monday = fields.Selection([('OK', 'O.K.'), ('X', 'X'), ('NA', 'N/A')], 'MON')
    tuesday = fields.Selection([('OK', 'O.K.'), ('X', 'X'), ('NA', 'N/A')], 'TUE')
    wednesday = fields.Selection([('OK', 'O.K.'), ('X', 'X'), ('NA', 'N/A')], 'WED')
    thursday = fields.Selection([('OK', 'O.K.'), ('X', 'X'), ('NA', 'N/A')], 'THU')
    friday = fields.Selection([('OK', 'O.K.'), ('X', 'X'), ('NA', 'N/A')], 'FRI')


class HygieneCorrectiveAction(models.Model):
    _name = 'hygiene.corrective.action'
    _description = 'Hygiene Corrective Action'

    inspection_id = fields.Many2one('hygiene.inspection', 'Inspection', ondelete='cascade')
    sequence = fields.Integer('No.', default=1)
    corrective_action = fields.Text('Corrective Action')
    action_date = fields.Date('Action Date')
    closed_out = fields.Selection([('yes', 'Yes'), ('no', 'No')], 'Closed Out')