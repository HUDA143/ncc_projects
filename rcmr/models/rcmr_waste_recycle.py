from odoo import models, fields, api
from datetime import datetime


class WasteRecycle(models.Model):
    _name = 'waste.recycle'
    _description = 'Waste Recycle'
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
    waste_recycle_ids = fields.One2many(
        'waste.recycle.line', 'consumption_id',
        string='Waste Recycle Details'
    )

    # Computed fields


    total_paper = fields.Float(
        string='Total Paper',
        compute='_compute_totals',
        store=True
    )
    total_wood = fields.Float(
        string='Total Wood',
        compute='_compute_totals',
        store=True
    )
    total_metal = fields.Float(
        string='Total Metal',
        compute='_compute_totals',
        store=True
    )
    total_plastic = fields.Float(
        string='Total Plastic',
        compute='_compute_totals',
        store=True
    )


    @api.depends('waste_recycle_ids.paper', 'waste_recycle_ids.wood','waste_recycle_ids.metal',
                 'waste_recycle_ids.plastic')
    def _compute_totals(self):
        for record in self:
            # Initialize totals
            total_paper = 0.0
            total_wood = 0.0
            total_metal = 0.0
            total_plastic = 0.0

            for line in record.waste_recycle_ids:
                # Calculate diesel engine oil total
                try:
                    if line.paper:
                        total_paper += float(line.paper)
                except (ValueError, TypeError):
                    pass

                # Calculate petrol engine oil total
                try:
                    if line.wood:
                        total_wood += float(line.wood)
                except (ValueError, TypeError):
                    pass

                # Calculate hydraulic oil total
                try:
                    if line.metal:
                        total_metal += float(line.metal)
                except (ValueError, TypeError):
                    pass
                try:
                    if line.plastic:
                        total_plastic += float(line.plastic)
                except (ValueError, TypeError):
                    pass

            # Set the computed totals
            record.total_paper = total_paper
            record.total_wood = total_wood
            record.total_metal = total_metal
            record.total_plastic = total_plastic

class WasteRecycleLine(models.Model):
    _name = 'waste.recycle.line'
    _description = 'Waste Recycle Line'

    consumption_id = fields.Many2one('waste.recycle', string='Waste Recycle', ondelete='cascade')
    project_location_id = fields.Many2one('project.location', string='Project/Location', required=True)
    paper = fields.Char(string='Paper')
    wood = fields.Char(string="Wood")
    metal = fields.Char(string="Metal")
    plastic = fields.Char(string="Plastic")
    # amount = fields.Char(string='Amount')