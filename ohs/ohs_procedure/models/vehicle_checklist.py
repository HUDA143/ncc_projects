from odoo import models, fields, api

from odoo import models, fields, api


class VehicleChecklist(models.Model):
    _name = 'vehicle.checklist'
    _description = 'Light Motor Vehicle Checklist'

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    driver_name = fields.Char(string='Driver Name')
    driver_signature = fields.Binary(string='Driver Signature')
    date_from = fields.Date(string='Date From')
    date_to = fields.Date(string='To')
    vehicle_type = fields.Char(string='Vehicle Type')
    vehicle_number = fields.Char(string='Vehicle Number')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    month = fields.Selection([
        ('1', 'January'), ('2', 'February'), ('3', 'March'), ('4', 'April'),
        ('5', 'May'), ('6', 'June'), ('7', 'July'), ('8', 'August'),
        ('9', 'September'), ('10', 'October'), ('11', 'November'), ('12', 'December')
    ], string='Month')
    year = fields.Char(string='Year', default=lambda self: str(fields.Date.today().year))

    # Checklist items
    checklist_line_ids = fields.One2many('vehicle.checklist.line', 'checklist_id', string='Checklist Items')

    # Spot check fields
    checked_by = fields.Char(string='Checked by')
    designation = fields.Char(string='Designation')
    check_date = fields.Date(string='Date')
    check_signature = fields.Binary(string='Signature')
    comments = fields.Text(string='Comments')

    @api.model
    def create(self, vals):
        # Create the checklist first
        checklist = super(VehicleChecklist, self).create(vals)
        # Add default checklist items automatically
        checklist._create_default_checklist_items()
        return checklist

    def _create_default_checklist_items(self):
        """Automatically create default checklist items for the vehicle checklist"""
        # Only create items if none exist (to prevent duplicates on copy)
        if not self.checklist_line_ids:
            default_items = [
                # Engine items
                {'item_category': 'engine', 'item_code': 'A', 'item_description': 'Radiator Water (light or gauge)'},
                {'item_category': 'engine', 'item_code': 'B', 'item_description': 'Oil Level (light or gauge)'},
                {'item_category': 'engine', 'item_code': 'C', 'item_description': 'Brake Fluid Level (light or gauge)'},
                {'item_category': 'engine', 'item_code': 'D', 'item_description': 'Engine Coolant (level/condition)'},
                {'item_category': 'engine', 'item_code': 'E', 'item_description': 'Fan Belt (tension/condition)'},
                {'item_category': 'engine', 'item_code': 'F', 'item_description': 'Battery (light or gauge)'},

                # Tyres
                {'item_category': 'tyres', 'item_code': 'A',
                 'item_description': 'Condition of Tyres, Pressure, Wheel Nuts'},

                # Spare Wheel
                {'item_category': 'spare_wheel', 'item_code': 'A', 'item_description': 'Jack'},
                {'item_category': 'spare_wheel', 'item_code': 'B', 'item_description': 'Wheel Spanner'},
                {'item_category': 'spare_wheel', 'item_code': 'C', 'item_description': 'Warning Triangles'},

                # Windscreen
                {'item_category': 'windscreen', 'item_code': 'A', 'item_description': 'Windows (cracked)'},
                {'item_category': 'windscreen', 'item_code': 'B', 'item_description': 'Body Work'},
                {'item_category': 'windscreen', 'item_code': 'C', 'item_description': 'Number Plates'},
                {'item_category': 'windscreen', 'item_code': 'D', 'item_description': 'Licence Disc'},

                # Lights
                {'item_category': 'lights', 'item_code': 'A',
                 'item_description': 'Head, Tail, Reverse, Park, Stop, Hazard Warning'},

                # Brakes
                {'item_category': 'brakes', 'item_code': 'A', 'item_description': 'Foot and Handbrake / Park Brake'},

                # General
                {'item_category': 'general', 'item_code': 'A', 'item_description': 'Rear and Side View Mirrors'},
                {'item_category': 'general', 'item_code': 'B', 'item_description': 'Seat Belts in Good Order'},
                {'item_category': 'general', 'item_code': 'C', 'item_description': 'Hooter'},
                {'item_category': 'general', 'item_code': 'D',
                 'item_description': 'Gauges and Switches in Working Order'},
                {'item_category': 'general', 'item_code': 'E', 'item_description': 'Cab interior Clean'},
                {'item_category': 'general', 'item_code': 'F', 'item_description': 'Fire Extinguisher'},
            ]

            # Create checklist lines
            for item in default_items:
                self.env['vehicle.checklist.line'].create({
                    'checklist_id': self.id,
                    'item_category': item['item_category'],
                    'item_code': item['item_code'],
                    'item_description': item['item_description'],
                })

    def get_grouped_checklist_items(self):
        """Return checklist items grouped by category"""
        categories = [
            ('engine', '1. Engine'),
            ('tyres', '2. Tyres'),
            ('spare_wheel', '3. Spare Wheel'),
            ('windscreen', '4. Windscreen'),
            ('lights', '5. Lights'),
            ('brakes', '6. Brakes'),
            ('general', '7. General'),
        ]

        grouped_items = []
        for category_key, category_name in categories:
            items = self.checklist_line_ids.filtered(lambda x: x.item_category == category_key)
            if items:
                grouped_items.append({
                    'category': category_name,
                    'items': items
                })
        return grouped_items

    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_vehicle_checklist').report_action(self)



class VehicleChecklistLine(models.Model):
    _name = 'vehicle.checklist.line'
    _description = 'Vehicle Checklist Items'
    _order = 'item_category, item_code'

    checklist_id = fields.Many2one('vehicle.checklist', string='Checklist')
    item_category = fields.Selection([
        ('engine', '1. Engine'),
        ('tyres', '2. Tyres'),
        ('spare_wheel', '3. Spare Wheel'),
        ('windscreen', '4. Windscreen'),
        ('lights', '5. Lights'),
        ('brakes', '6. Brakes'),
        ('general', '7. General'),
    ], string='Category')
    item_code = fields.Char(string='Item Code')
    item_description = fields.Char(string='Description')

    # Week 1
    week1_sun1 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week1_sun2 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week1_mon = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Mon')
    week1_tue = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Tue')
    week1_wed = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Wed')
    week1_thu = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Thu')

    # Week 2
    week2_sun1 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week2_sun2 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week2_mon = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Mon')
    week2_tue = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Tue')
    week2_wed = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Wed')
    week2_thu = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Thu')

    # Week 3
    week3_sun1 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week3_sun2 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week3_mon = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Mon')
    week3_tue = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Tue')
    week3_wed = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Wed')
    week3_thu = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Thu')

    # Week 4
    week4_sun1 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week4_sun2 = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Sun')
    week4_mon = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Mon')
    week4_tue = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Tue')
    week4_wed = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Wed')
    week4_thu = fields.Selection([('ok', 'OK'), ('def', 'DEF')], string='Thu')

    def get_field_display_value(self, field_name):
        """Helper method to get display value of selection fields"""
        field_value = getattr(self, field_name, False)
        if field_value:
            return dict(self._fields[field_name].selection).get(field_value, '')
        return ''

    def name_get(self):
        result = []
        for record in self:
            name = f"{record.item_code}. {record.item_description}"
            result.append((record.id, name))
        return result

