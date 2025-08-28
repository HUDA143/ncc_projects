from odoo import models, fields, api
from datetime import datetime


class WaterConsumption(models.Model):
    _name = 'water.consumption'
    _description = 'Water Consumption Monitoring Register'
    _rec_name = 'document_no'
    _order = 'effective_date desc, document_no desc'

    # Header fields
    document_no = fields.Char(string='Document No', required=True, copy=False)
    issue_no = fields.Char(string='Issue No')
    rev_no = fields.Char(string='Rev No')
    effective_date = fields.Date(string='Effective Date', default=fields.Date.context_today)
    select_month = fields.Selection([
        ('january', 'January'),
        ('february', 'February'),
        ('march', 'March'),
        ('april', 'April'),
        ('may', 'May'),
        ('june', 'June'),
        ('july', 'July'),
        ('august', 'August'),
        ('september', 'September'),
        ('october', 'October'),
        ('november', 'November'),
        ('december', 'December'),
    ], string='Select Month', required=True)
    select_year = fields.Integer(string='Select Year', default=lambda self: datetime.now().year)

    # Water consumption lines
    water_consumption_ids = fields.One2many(
        'water.consumption.line', 'consumption_id',
        string='Water Consumption Details'
    )

    # Computed fields
    total_liters = fields.Float(
        string='Total Liters',
        compute='_compute_totals',
        store=True
    )
    total_amount = fields.Float(
        string='Total Amount',
        compute='_compute_totals',
        store=True
    )

    @api.depends('water_consumption_ids.liter', 'water_consumption_ids.amount')
    def _compute_totals(self):
        for record in self:
            # Convert char fields to float for calculation, default to 0 if invalid
            total_liters = 0.0
            total_amount = 0.0
            for line in record.water_consumption_ids:
                try:
                    if line.liter:
                        total_liters += float(line.liter)
                except (ValueError, TypeError):
                    pass
                try:
                    if line.amount:
                        total_amount += float(line.amount)
                except (ValueError, TypeError):
                    pass
            record.total_liters = total_liters
            record.total_amount = total_amount


class WaterConsumptionLine(models.Model):
    _name = 'water.consumption.line'
    _description = 'Water Consumption Line'

    consumption_id = fields.Many2one('water.consumption', string='Water Consumption', ondelete='cascade')
    liter = fields.Char(string='Liter')
    amount = fields.Char(string='Amount')
    project_location_id = fields.Many2one('project.location', string='Project/Location', required=True)


class ProjectLocation(models.Model):
    _name = 'project.location'
    _description = 'Project / Location'
    _rec_name = 'name'

    name = fields.Char(string='Project/Location Name', required=True)

    water_consumption_line_ids = fields.One2many(
        'water.consumption.line', 'project_location_id',
        string='Water Consumption Records')


