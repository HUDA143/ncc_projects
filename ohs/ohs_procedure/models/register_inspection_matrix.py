# -*- coding: utf-8 -*-

from odoo import models, fields, api


class OHSInspectionMatrix(models.Model):
    _name = 'ohs.inspection.matrix'
    _description = 'OHS Register Inspection Matrix'
    _order = 'year desc, id desc'

    name = fields.Char(string='Matrix Name', required=True, default='OHS Inspection Matrix')
    year = fields.Char(string='Year', required=True, default=lambda self: str(fields.Date.today().year))
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('completed', 'Completed')
    ], string='Status', default='draft')
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    inspection_line_ids = fields.One2many('ohs.inspection.line', 'matrix_id', string='Inspection Lines')

    # Control verification fields
    verified_by_id = fields.Many2one('hr.employee', string='Verified By')
    verification_date = fields.Date(string='Verification Date')
    notes = fields.Text(string='Notes')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        if not vals.get('name'):
            vals['name'] = f"OHS Matrix {vals.get('year', fields.Date.today().year)}"
        return super(OHSInspectionMatrix, self).create(vals)


    def action_pdf_report(self):
        # pass
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_ohs_inspection_matrix').report_action(self)


class OHSInspectionLine(models.Model):
    _name = 'ohs.inspection.line'
    _description = 'OHS Inspection Line'
    _order = 'sequence, id'

    matrix_id = fields.Many2one('ohs.inspection.matrix', string='Matrix', required=True, ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=10)

    form_description = fields.Char(string='Form Description', required=True)
    action_by = fields.Char(string='Action By')
    followed_up_by = fields.Char(string='Followed Up By (OHS)')
    review_frequency = fields.Char(string='Review Frequency')

    # Monthly status fields
    jan_status = fields.Boolean(string='January')
    feb_status = fields.Boolean(string='February')
    mar_status = fields.Boolean(string='March')
    apr_status = fields.Boolean(string='April')
    may_status = fields.Boolean(string='May')
    jun_status = fields.Boolean(string='June')
    jul_status = fields.Boolean(string='July')
    aug_status = fields.Boolean(string='August')
    sep_status = fields.Boolean(string='September')
    oct_status = fields.Boolean(string='October')
    nov_status = fields.Boolean(string='November')
    dec_status = fields.Boolean(string='December')

    # Additional fields for tracking
    responsible_person_id = fields.Many2one('hr.employee', string='Responsible Person')
    completion_percentage = fields.Float(string='Completion %', compute='_compute_completion_percentage', store=True)

    @api.depends('jan_status', 'feb_status', 'mar_status', 'apr_status', 'may_status', 'jun_status',
                 'jul_status', 'aug_status', 'sep_status', 'oct_status', 'nov_status', 'dec_status')
    def _compute_completion_percentage(self):
        for record in self:
            total_months = 12
            completed_months = sum([
                record.jan_status, record.feb_status, record.mar_status, record.apr_status,
                record.may_status, record.jun_status, record.jul_status, record.aug_status,
                record.sep_status, record.oct_status, record.nov_status, record.dec_status
            ])
            record.completion_percentage = (completed_months / total_months) * 100


class OHSInspectionMonthlyVerification(models.Model):
    _name = 'ohs.inspection.verification'
    _description = 'OHS Monthly Verification'

    matrix_id = fields.Many2one('ohs.inspection.matrix', string='Matrix', required=True)
    month = fields.Selection([
        ('01', 'January'), ('02', 'February'), ('03', 'March'), ('04', 'April'),
        ('05', 'May'), ('06', 'June'), ('07', 'July'), ('08', 'August'),
        ('09', 'September'), ('10', 'October'), ('11', 'November'), ('12', 'December')
    ], string='Month', required=True)

    verifier_name = fields.Char(string='Verifier Name')
    verifier_designation = fields.Char(string='Designation')
    signature = fields.Binary(string='Signature')
    verification_date = fields.Date(string='Date')

    _sql_constraints = [
        ('unique_month_matrix', 'unique(matrix_id, month)', 'Only one verification per month per matrix is allowed!')
    ]