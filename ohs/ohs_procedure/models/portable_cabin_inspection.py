from datetime import datetime

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class CabinInspection(models.Model):
    _name = 'cabin.inspection'
    _description = 'Portable Cabin Inspection'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'
    _order = 'inspection_date desc'

    name = fields.Char(
        string='Inspection Reference',
        required=True,
        copy=False,
        readonly=True,
        index=True,
        default=lambda self: _('New')
    )

    # Header Information
    operating_area = fields.Char(string='Operating Area', required=True, tracking=True)
    department = fields.Char(string='Department', required=True, tracking=True)
    project_name = fields.Char(string='Project Name', required=True, tracking=True)
    contractor_name = fields.Char(string='Contractor Name', required=True, tracking=True)
    project_type = fields.Selection([
        ('construction', 'Construction'),
        ('maintenance', 'Maintenance'),
        ('renovation', 'Renovation'),
        ('inspection', 'Inspection'),
        ('other', 'Other')
    ], string='Project Type', required=True, tracking=True)
    contract_no = fields.Char(string='Contract No.', required=True, tracking=True)

    # Inspection Details
    inspector_name = fields.Char(string='Inspector Name', required=True, tracking=True)
    inspection_date = fields.Date(
        string='Inspection Date',
        required=True,
        default=fields.Date.context_today,
        tracking=True
    )
    inspection_month = fields.Selection([
        ('01', 'January'), ('02', 'February'), ('03', 'March'),
        ('04', 'April'), ('05', 'May'), ('06', 'June'),
        ('07', 'July'), ('08', 'August'), ('09', 'September'),
        ('10', 'October'), ('11', 'November'), ('12', 'December')
    ], string='Month of Inspection', required=True, tracking=True)

    # Inspection Lines
    inspection_line_ids = fields.One2many(
        'cabin.inspection.line',
        'inspection_id',
        string='Inspection Lines'
    )


    total_cabins = fields.Integer(
        string='Total Cabins',
        compute='_compute_cabin_counts',
        store=True
    )

    defective_cabins = fields.Integer(
        string='Defective Cabins',
        compute='_compute_cabin_counts',
        store=True
    )

    notes = fields.Text(string='General Notes')
    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('cabin.inspection') or _('New')
        return super(CabinInspection, self).create(vals)

    @api.depends('inspection_line_ids')
    def _compute_cabin_counts(self):
        for record in self:
            record.total_cabins = len(record.inspection_line_ids)
            record.defective_cabins = len(record.inspection_line_ids.filtered(lambda x: x.status != 'ok'))

    @api.onchange('inspection_date')
    def _onchange_inspection_date(self):
        if self.inspection_date:
            self.inspection_month = str(self.inspection_date.month).zfill(2)

    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.cabin_inspection_report').report_action(self)



class CabinInspectionLine(models.Model):
    _name = 'cabin.inspection.line'
    _description = 'Cabin Inspection Line'
    _rec_name = 'cabin_no'

    inspection_id = fields.Many2one(
        'cabin.inspection',
        string='Inspection',
        required=True,
        ondelete='cascade'
    )

    cabin_no = fields.Char(string='Cabin No', required=True)
    cabin_type = fields.Selection([
        ('office', 'Common Office'),
        ('toilet', 'Toilet'),
        ('canteen', 'Canteen'),
        ('mosque', 'Mosque'),
        ('store', 'Store'),
        ('others', 'Others')
    ], string='Cabin Type', required=True)

    location = fields.Char(string='Location', required=True)
    company = fields.Char(string='Company', required=True)
    date = fields.Date(string='Date', required=True, default=fields.Date.context_today)
    lux_reading = fields.Float(string='Lux Reading', help='Illumination reading in Lux')

    # Status and Defects
    status = fields.Selection([
        ('ok', 'OK - All in Good Condition'),
        ('elm', 'ELM - Equipment Lost or Missing'),
        ('rep', 'REP - Equipment Being Repaired'),
        ('defective', 'Defective - Needs Attention')
    ], string='Status', required=True, default='ok')

    # Defect Codes
    defect_codes = fields.Many2many(
        'cabin.defect.code',
        string='Defect Codes',
        help='Select applicable defect codes'
    )

    remarks = fields.Text(string='Remarks')
    other_comments = fields.Text(string='Other Comments')

    # Required Lux levels based on cabin type
    required_lux = fields.Float(
        string='Required Lux',
        compute='_compute_required_lux',
        help='Required illumination level'
    )

    lux_compliance = fields.Selection([
        ('compliant', 'Compliant'),
        ('non_compliant', 'Non-Compliant'),
        ('not_applicable', 'Not Applicable')
    ], string='Lux Compliance', compute='_compute_lux_compliance', store=True)

    @api.depends('cabin_type')
    def _compute_required_lux(self):
        lux_requirements = {
            'office': 400,
            'toilet': 100,
            'canteen': 400,
            'mosque': 100,
            'store': 100,
            'others': 100
        }

        for record in self:
            record.required_lux = lux_requirements.get(record.cabin_type, 100)

    @api.depends('lux_reading', 'required_lux')
    def _compute_lux_compliance(self):
        for record in self:
            if record.lux_reading and record.required_lux:
                if record.lux_reading >= record.required_lux:
                    record.lux_compliance = 'compliant'
                else:
                    record.lux_compliance = 'non_compliant'
            else:
                record.lux_compliance = 'not_applicable'


class CabinDefectCode(models.Model):
    _name = 'cabin.defect.code'
    _description = 'Cabin Defect Code'
    _rec_name = 'name'

    name = fields.Char(string='Code', required=True)
    description = fields.Text(string='Description', required=True)
    severity = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical')
    ], string='Severity', default='medium')

    active = fields.Boolean(string='Active', default=True)