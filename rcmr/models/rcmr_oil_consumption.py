from odoo import models, fields, api
from datetime import datetime


class OilConsumption(models.Model):
    _name = 'oil.consumption'
    _description = 'Oil Consumption'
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
    oil_consumption_ids = fields.One2many(
        'oil.consumption.line', 'consumption_id',
        string='Oil Consumption Details'
    )

    # Computed fields


    total_diesel_engine_oil = fields.Float(
        string='Total Diesel Engine Oil',
        compute='_compute_totals',
        store=True
    )
    total_petrol_engine_oil = fields.Float(
        string='Total Petrol Engine Oil',
        compute='_compute_totals',
        store=True
    )
    total_hydraulic_oil = fields.Float(
        string='Total Hydraulic Oil',
        compute='_compute_totals',
        store=True
    )


    @api.depends('oil_consumption_ids.diesel_engine_oil', 'oil_consumption_ids.petrol_engine_oil',
                 'oil_consumption_ids.hydraulic_oil')
    def _compute_totals(self):
        for record in self:
            # Initialize totals
            total_diesel = 0.0
            total_petrol = 0.0
            total_hydraulic = 0.0

            for line in record.oil_consumption_ids:
                # Calculate diesel engine oil total
                try:
                    if line.diesel_engine_oil:
                        total_diesel += float(line.diesel_engine_oil)
                except (ValueError, TypeError):
                    pass

                # Calculate petrol engine oil total
                try:
                    if line.petrol_engine_oil:
                        total_petrol += float(line.petrol_engine_oil)
                except (ValueError, TypeError):
                    pass

                # Calculate hydraulic oil total
                try:
                    if line.hydraulic_oil:
                        total_hydraulic += float(line.hydraulic_oil)
                except (ValueError, TypeError):
                    pass

            # Set the computed totals
            record.total_diesel_engine_oil = total_diesel
            record.total_petrol_engine_oil = total_petrol
            record.total_hydraulic_oil = total_hydraulic

class OilConsumptionLine(models.Model):
    _name = 'oil.consumption.line'
    _description = 'Oil Consumption Line'

    consumption_id = fields.Many2one('oil.consumption', string='Oil Consumption', ondelete='cascade')
    project_location_id = fields.Many2one('project.location', string='Project/Location', required=True)
    diesel_engine_oil = fields.Char(string="Diesel Engine Oil")
    petrol_engine_oil = fields.Char(string="Petrol Engine Oil")
    hydraulic_oil = fields.Char(string="Hydraulic Oil")
