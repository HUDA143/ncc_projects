from odoo import models, fields, api
from datetime import datetime


class RcmrScrap(models.Model):
    _name = 'rcmr.scrap'
    _description = 'Scrap'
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

    # Scrap lines - Fixed field reference
    rcmr_scrap_ids = fields.One2many(
        'rcmr.scrap.line', 'scrap_id',
        string='Scrap Details'
    )

    # Computed fields
    total_wood = fields.Float(
        string='Total Wood',
        compute='_compute_totals',
        store=True
    )
    total_empty_drum = fields.Float(
        string='Total Empty Drum',
        compute='_compute_totals',
        store=True
    )
    total_tyres = fields.Float(
        string='Total Tyres',
        compute='_compute_totals',
        store=True
    )
    total_filters = fields.Float(
        string='Total Filters',
        compute='_compute_totals',
        store=True
    )
    total_battery = fields.Float(
        string='Total Battery',
        compute='_compute_totals',
        store=True
    )
    total_used_oil = fields.Float(
        string='Total Used Oil',
        compute='_compute_totals',
        store=True
    )

    @api.depends('rcmr_scrap_ids.wood', 'rcmr_scrap_ids.empty_drum', 'rcmr_scrap_ids.tyres',
                 'rcmr_scrap_ids.filters', 'rcmr_scrap_ids.battery', 'rcmr_scrap_ids.used_oil')
    def _compute_totals(self):
        for record in self:
            # Initialize totals
            total_wood = 0.0
            total_empty_drum = 0.0
            total_tyres = 0.0
            total_filters = 0.0
            total_battery = 0.0
            total_used_oil = 0.0

            for line in record.rcmr_scrap_ids:
                # Calculate wood total
                try:
                    if line.wood:
                        total_wood += float(line.wood)
                except (ValueError, TypeError):
                    pass

                # Calculate empty drum total
                try:
                    if line.empty_drum:
                        total_empty_drum += float(line.empty_drum)
                except (ValueError, TypeError):
                    pass

                # Calculate tyres total
                try:
                    if line.tyres:
                        total_tyres += float(line.tyres)
                except (ValueError, TypeError):
                    pass

                # Calculate filters total
                try:
                    if line.filters:
                        total_filters += float(line.filters)
                except (ValueError, TypeError):
                    pass

                # Calculate battery total
                try:
                    if line.battery:
                        total_battery += float(line.battery)
                except (ValueError, TypeError):
                    pass

                # Calculate used oil total
                try:
                    if line.used_oil:
                        total_used_oil += float(line.used_oil)
                except (ValueError, TypeError):
                    pass

            # Set the computed totals
            record.total_wood = total_wood
            record.total_empty_drum = total_empty_drum
            record.total_tyres = total_tyres
            record.total_filters = total_filters
            record.total_battery = total_battery
            record.total_used_oil = total_used_oil


class RcmrScrapLine(models.Model):
    _name = 'rcmr.scrap.line'
    _description = 'Scrap Line'

    # Fixed: Changed field name from 'consumptions_id' to 'scrap_id' to match One2many reference
    scrap_id = fields.Many2one('rcmr.scrap', string='Scrap', ondelete='cascade')
    project_location_id = fields.Many2one('project.location', string='Project/Location', required=True)
    wood = fields.Char(string="Wood (Ton)")
    empty_drum = fields.Char(string='Empty Drum (Pcs)')
    tyres = fields.Char(string="Tyres (Pcs)")
    filters = fields.Char(string="Filters (Pcs)")
    battery = fields.Char(string="Battery (Pcs)")
    used_oil = fields.Char(string="Used Oil (Liters)")