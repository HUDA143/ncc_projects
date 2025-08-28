from datetime import datetime

from odoo import models, fields, api


class FirstAidInspection(models.Model):
    _name = 'first.aid.inspection'
    _description = 'First Aid Box Inspection'
    _order = 'date desc'

    # Header fields
    name = fields.Char(string='Inspection Reference', required=True, default='New')
    date = fields.Date(string='Inspection Date', default=fields.Date.today)
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection lines
    inspection_line_ids = fields.One2many(
        'first.aid.inspection.line',
        'inspection_id',
        string='Inspection Lines'
    )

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

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_first_aid_checklist').report_action(self)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('first.aid.inspection') or 'New'
        return super(FirstAidInspection, self).create(vals)


class FirstAidInspectionLine(models.Model):
    _name = 'first.aid.inspection.line'
    _description = 'First Aid Box Inspection Line'

    inspection_id = fields.Many2one('first.aid.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=1)
    first_aid_box_no = fields.Char(string='First Aid Box No.')
    equipment_location = fields.Char(string='Equipment Location')

    # Monthly inspection fields
    jan_dev = fields.Char(string='JAN Dev.')
    jan_ca = fields.Char(string='JAN CA')
    feb_dev = fields.Char(string='FEB Dev.')
    feb_ca = fields.Char(string='FEB CA')
    mar_dev = fields.Char(string='MAR Dev.')
    mar_ca = fields.Char(string='MAR CA')
    apr_dev = fields.Char(string='APR Dev.')
    apr_ca = fields.Char(string='APR CA')
    may_dev = fields.Char(string='MAY Dev.')
    may_ca = fields.Char(string='MAY CA')
    jun_dev = fields.Char(string='JUNE Dev.')
    jun_ca = fields.Char(string='JUNE CA')
    jul_dev = fields.Char(string='JULY Dev.')
    jul_ca = fields.Char(string='JULY CA')
    aug_dev = fields.Char(string='AUG Dev.')
    aug_ca = fields.Char(string='AUG CA')
    sep_dev = fields.Char(string='SEPT Dev.')
    sep_ca = fields.Char(string='SEPT CA')
    oct_dev = fields.Char(string='OCT Dev.')
    oct_ca = fields.Char(string='OCT CA')
    nov_dev = fields.Char(string='NOV Dev.')
    nov_ca = fields.Char(string='NOV CA')
    dec_dev = fields.Char(string='DEC Dev.')
    dec_ca = fields.Char(string='DEC CA')


class FirstAidInspectionSummary(models.Model):
    _name = 'first.aid.inspection.summary'
    _description = 'First Aid Inspection Summary'

    inspection_id = fields.Many2one('first.aid.inspection', string='Inspection', ondelete='cascade')
    month = fields.Selection([
        ('jan', 'January'),
        ('feb', 'February'),
        ('mar', 'March'),
        ('apr', 'April'),
        ('may', 'May'),
        ('jun', 'June'),
        ('jul', 'July'),
        ('aug', 'August'),
        ('sep', 'September'),
        ('oct', 'October'),
        ('nov', 'November'),
        ('dec', 'December'),
    ], string='Month')

    inspection_date = fields.Date(string='Date of Inspection')
    inspector_name = fields.Char(string='Name of Inspector')
    inspector_signature = fields.Binary(string='Signature of Inspector')
    auditor_initial = fields.Char(string='Spot Check or Auditors Initial')
    auditor_date = fields.Date(string='Auditor Date')