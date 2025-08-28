from odoo import models, fields, api
from datetime import datetime


class PetrolP95Consumption(models.Model):
    _name = 'petrol.p95.consumption'
    _description = 'Petrol P95 Consumption'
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
    petrol_p95_consumption_ids = fields.One2many(
        'petrol.p95.consumption.line', 'consumption_id',
        string='Petrol P95 Consumption Details'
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

    @api.depends('petrol_p95_consumption_ids.liter', 'petrol_p95_consumption_ids.amount')
    def _compute_totals(self):
        for record in self:
            # Convert char fields to float for calculation, default to 0 if invalid
            total_liters = 0.0
            total_amount = 0.0
            for line in record.petrol_p95_consumption_ids:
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



class PetrolP95ConsumptionLine(models.Model):
    _name = 'petrol.p95.consumption.line'
    _description = '95 Petrol Consumption Line'

    consumption_id = fields.Many2one('petrol.p95.consumption', string='P95 Petrol Consumption', ondelete='cascade')
    project_location_id = fields.Many2one('project.location', string='Project/Location', required=True)
    liter = fields.Char(string='Liter')
    amount = fields.Char(string='Amount')