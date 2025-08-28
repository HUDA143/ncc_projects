from odoo import models, fields, api
from datetime import datetime


class ElectricityBill(models.Model):
    _name = 'electricity.bill'
    _description = 'Electricity Bills'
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
    electricity_bill_ids = fields.One2many(
        'electricity.bill.line', 'bill_id',
        string='Electricity Bill Details'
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

    @api.depends('electricity_bill_ids.unit', 'electricity_bill_ids.amount')
    def _compute_totals(self):
        for record in self:
            # Convert char fields to float for calculation, default to 0 if invalid
            total_liters = 0.0
            total_amount = 0.0
            for line in record.electricity_bill_ids:
                try:
                    if line.unit:
                        total_liters += float(line.unit)
                except (ValueError, TypeError):
                    pass
                try:
                    if line.amount:
                        total_amount += float(line.amount)
                except (ValueError, TypeError):
                    pass
            record.total_liters = total_liters
            record.total_amount = total_amount



class ElectricityBillLine(models.Model):
    _name = 'electricity.bill.line'
    _description = 'Electricity Bills Line'

    bill_id = fields.Many2one('electricity.bill', string='Electricity Bills', ondelete='cascade')
    project_location_id = fields.Many2one('project.location', string='Project/Location', required=True)
    unit = fields.Char(string='Unit')
    amount = fields.Char(string='Amount')