from odoo import models, fields, api
from datetime import date, timedelta


class ForkliftInspection(models.Model):
    _name = 'forklift.daily.inspection'
    _description = 'Forklift Daily Inspection'
    _order = 'date_from desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Vehicle Information
    driver_name = fields.Char(string='Driver Name', required=True)
    vehicle_number = fields.Char(string='Vehicle Number', required=True)
    vehicle_type = fields.Char(string='Vehicle Type', default='Forklift')
    meter_reading = fields.Float(string='Meter Reading')

    # Date Range
    date_from = fields.Date(string='Date From', required=True, default=fields.Date.today)
    date_to = fields.Date(string='Date To', required=True)

    # Weekly Inspection Lines
    inspection_line_ids = fields.One2many('forklift.daily.inspection.line', 'inspection_id', string='Inspection Items')

    # Daily Signatures
    monday_driver = fields.Char(string='Monday Driver Initial')
    monday_supervisor = fields.Char(string='Monday Supervisor Initial')
    monday_fit = fields.Selection([('yes', 'YES'), ('no', 'NO')], string='Monday Fit for Use')

    tuesday_driver = fields.Char(string='Tuesday Driver Initial')
    tuesday_supervisor = fields.Char(string='Tuesday Supervisor Initial')
    tuesday_fit = fields.Selection([('yes', 'YES'), ('no', 'NO')], string='Tuesday Fit for Use')

    wednesday_driver = fields.Char(string='Wednesday Driver Initial')
    wednesday_supervisor = fields.Char(string='Wednesday Supervisor Initial')
    wednesday_fit = fields.Selection([('yes', 'YES'), ('no', 'NO')], string='Wednesday Fit for Use')

    thursday_driver = fields.Char(string='Thursday Driver Initial')
    thursday_supervisor = fields.Char(string='Thursday Supervisor Initial')
    thursday_fit = fields.Selection([('yes', 'YES'), ('no', 'NO')], string='Thursday Fit for Use')

    friday_driver = fields.Char(string='Friday Driver Initial')
    friday_supervisor = fields.Char(string='Friday Supervisor Initial')
    friday_fit = fields.Selection([('yes', 'YES'), ('no', 'NO')], string='Friday Fit for Use')

    saturday_driver = fields.Char(string='Saturday Driver Initial')
    saturday_supervisor = fields.Char(string='Saturday Supervisor Initial')
    saturday_fit = fields.Selection([('yes', 'YES'), ('no', 'NO')], string='Saturday Fit for Use')

    sunday_driver = fields.Char(string='Sunday Driver Initial')
    sunday_supervisor = fields.Char(string='Sunday Supervisor Initial')
    sunday_fit = fields.Selection([('yes', 'YES'), ('no', 'NO')], string='Sunday Fit for Use')

    # Spot Check
    spot_check_by = fields.Char(string='Spot Check By')
    spot_check_designation = fields.Char(string='Designation')
    spot_check_date = fields.Date(string='Spot Check Date')
    spot_check_signature = fields.Char(string='Spot Check Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    @api.model
    def create(self, vals):
        """Override create method to automatically create inspection lines"""
        record = super(ForkliftInspection, self).create(vals)
        record._create_inspection_lines()
        return record

    def write(self, vals):
        """Override write method to handle updates"""
        result = super(ForkliftInspection, self).write(vals)
        # You can add any additional logic here if needed when updating records
        return result

    def action_pdf_report(self):
        return self.env.ref('ohs_procedure.action_forklift_daily_inspection_report').report_action(self)

    def _create_inspection_lines(self):
        """Create default inspection items"""
        # Check if inspection lines already exist to avoid duplicates
        if self.inspection_line_ids:
            return

        items = [
            'Lubrication adequate?',
            'Switches in good working order?',
            'Gauges in good working order?',
            'Brakes in good working order?',
            'Forks / Backrest / Mast / Chains / Rollers: no damage, good working condition?',
            'Horn in good working order?',
            'Lights in good working order?',
            'Pedal rubbers in good condition?',
            'Wheel nuts secure rims and tyres in good condition?',
            'All pipes in good condition?',
            'Oil and coolant levels and leaks?',
            'Fan belt/s in good condition and correct tension?',
            'Caps (i.e., oil, petrol, etc.) secure?',
            'Battery mounting secure?',
            'Control levers in good working order?',
            'Compartment/seat in good condition?',
            'Seatbelt: good working order, no damage?',
            'Hydraulic oil level, correct?',
            'Propane tank (if applicable), secured, connections tight, hose and shutoff valve in good condition?',
            'Reverse siren',
            'Beacon or strobe warning light',
            'Fire Extinguisher mounted, numbered & checked',
            'Signage and stickers legible / Capacity plate.',
        ]

        inspection_lines = []
        for i, item in enumerate(items, 1):
            inspection_lines.append((0, 0, {
                'sequence': i,
                'item_name': item,
            }))

        self.write({'inspection_line_ids': inspection_lines})

    @api.onchange('date_from')
    def _onchange_date_from(self):
        if self.date_from:
            # Set date_to to 6 days after date_from (weekly inspection)
            self.date_to = self.date_from + timedelta(days=6)

    def action_regenerate_inspection_lines(self):
        """Manual action to regenerate inspection lines if needed"""
        # Remove existing lines
        self.inspection_line_ids.unlink()
        # Create new lines
        self._create_inspection_lines()
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }


class ForkliftInspectionLine(models.Model):
    _name = 'forklift.daily.inspection.line'
    _description = 'Forklift Inspection Line'
    _order = 'sequence'

    inspection_id = fields.Many2one('forklift.daily.inspection', string='Inspection', ondelete='cascade', required=True)
    sequence = fields.Integer(string='Sequence', default=1)
    item_name = fields.Char(string='Item to be Checked', required=True)

    # Daily Checkboxes
    sunday_status = fields.Selection([('ok', 'OK'), ('def', 'DEF'), ('na', 'N/A')], string='Sunday')
    monday_status = fields.Selection([('ok', 'OK'), ('def', 'DEF'), ('na', 'N/A')], string='Monday')
    tuesday_status = fields.Selection([('ok', 'OK'), ('def', 'DEF'), ('na', 'N/A')], string='Tuesday')
    wednesday_status = fields.Selection([('ok', 'OK'), ('def', 'DEF'), ('na', 'N/A')], string='Wednesday')
    thursday_status = fields.Selection([('ok', 'OK'), ('def', 'DEF'), ('na', 'N/A')], string='Thursday')
    friday_status = fields.Selection([('ok', 'OK'), ('def', 'DEF'), ('na', 'N/A')], string='Friday')
    saturday_status = fields.Selection([('ok', 'OK'), ('def', 'DEF'), ('na', 'N/A')], string='Saturday')

    comment = fields.Text(string='Comment')

    @api.model
    def create(self, vals):
        """Override create method for any additional logic on line creation"""
        return super(ForkliftInspectionLine, self).create(vals)

    def write(self, vals):
        """Override write method for any additional logic on line updates"""
        return super(ForkliftInspectionLine, self).write(vals)