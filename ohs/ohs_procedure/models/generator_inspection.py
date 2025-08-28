from odoo import models, fields, api


class GeneratorInspection(models.Model):
    _name = 'generator.inspection'
    _description = 'Generator Inspection Record'

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)
    inspector = fields.Many2one('res.users', string='Inspector', default=lambda self: self.env.user)
    month_of_inspection = fields.Selection([
        ('1', 'January'), ('2', 'February'), ('3', 'March'), ('4', 'April'),
        ('5', 'May'), ('6', 'June'), ('7', 'July'), ('8', 'August'),
        ('9', 'September'), ('10', 'October'), ('11', 'November'), ('12', 'December')
    ], string='Month of Inspection')
    year = fields.Char(string='Year', default=lambda self: str(fields.Date.today().year))

    equipment_id = fields.Char(string='Equipment ID')
    equipment_description = fields.Char(string='Description')
    location = fields.Char(string='Location')
    capacity = fields.Char(string='Capacity')

    # Daily inspection status for each deviation
    daily_inspection_ids = fields.One2many(
        'generator.daily.inspection',
        'inspection_id',
        string='Daily Inspections'
    )

    comments_ids = fields.One2many(
        'generator.inspection.comment',
        'inspection_id',
        string='Comments'
    )

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_generator_inspection').report_action(self)


class GeneratorDailyInspection(models.Model):
    _name = 'generator.daily.inspection'
    _description = 'Generator Daily Inspection'

    inspection_id = fields.Many2one('generator.inspection', string='Inspection')
    deviation_code = fields.Selection([
        ('d1', 'D1 - Evidence of Oil Leaks'),
        ('d2', 'D2 - Guards Not in Place/Damaged'),
        ('d3', 'D3 - Gauges Faulty'),
        ('d4', 'D4 - Electric Cables Damaged'),
        ('d5', 'D5 - Barricades Insufficient/Not Provided'),
        ('d6', 'D6 - Stop/Start Buttons Faulty'),
        ('d7', 'D7 - Fire Extinguisher Faulty/Not Provided'),
        ('d8', 'D8 - Bunding Insufficient/Damaged/Not Provided'),
        ('d9', 'D9 - Signage Insufficient/Not Provided'),
        ('d10', 'D10 - Drip Tray Damaged/Not Provided'),
    ], string='Deviation Code', required=True)

    # Status for each day of the month (1-31)
    day_1 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 1')
    day_2 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 2')
    day_3 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 3')
    day_4 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 4')
    day_5 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 5')
    day_6 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 6')
    day_7 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 7')
    day_8 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 8')
    day_9 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 9')
    day_10 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 10')
    day_11 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 11')
    day_12 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 12')
    day_13 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 13')
    day_14 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 14')
    day_15 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 15')
    day_16 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 16')
    day_17 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 17')
    day_18 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 18')
    day_19 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 19')
    day_20 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 20')
    day_21 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 21')
    day_22 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 22')
    day_23 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 23')
    day_24 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 24')
    day_25 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 25')
    day_26 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 26')
    day_27 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 27')
    day_28 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 28')
    day_29 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 29')
    day_30 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 30')
    day_31 = fields.Selection([('ok', 'OK'), ('rep', 'REP'), ('c', 'C')], string='Day 31')

class GeneratorInspectionComment(models.Model):
    _name = 'generator.inspection.comment'
    _description = 'Generator Inspection Comment'

    inspection_id = fields.Many2one('generator.inspection', string='Inspection')
    date = fields.Date(string='Date', default=fields.Date.today)
    comment = fields.Text(string='Comment')