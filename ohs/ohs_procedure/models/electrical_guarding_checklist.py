from odoo import models, fields, api
from datetime import datetime


class ElectricalGuardingChecklist(models.Model):
    _name = 'electrical.guarding.checklist'
    _description = 'Electrical Guarding Checklist'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection Details
    inspection_date = fields.Date(string='Date of Inspection', default=fields.Date.today)
    inspector_name = fields.Char(string='Name of Inspector')
    inspection_year = fields.Integer(string='Inspection Year', default=lambda self: datetime.now().year)

    # Checklist Status Fields
    panel_covers_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='Panel Covers and Doors Status')

    buss_bars_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='Buss Bars Enclosed Status')

    contacts_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='Contacts Enclosed Status')

    back_covers_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='Back Covers in Place Status')

    db_face_plates_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='DB Face Plates Enclosed Status')

    transformer_bays_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='Transformer Bays Fenced and Locked Status')

    energized_equipment_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='Energized Equipment Status')

    arc_flash_labeling_status = fields.Selection([
        ('ok', 'OK'),
        ('dm', 'DM - Damaged/Missing'),
        ('rep', 'REP - Requires Repair'),
        ('c', 'C - Comments')
    ], string='Arc Flash Labeling Status')

    # Signature Fields
    compiled_by = fields.Char(string='Compiled By')
    manager_name = fields.Char(string='Manager Name')
    compiled_date = fields.Date(string='Compiled Date', default=fields.Date.today)
    approved_date = fields.Date(string='Date Approved')

    # Photo Fields
    photo_1 = fields.Binary(string='Photo 1')
    photo_2 = fields.Binary(string='Photo 2')
    photo_3 = fields.Binary(string='Photo 3')
    photo_4 = fields.Binary(string='Photo 4')
    photo_5 = fields.Binary(string='Photo 5')
    photo_6 = fields.Binary(string='Photo 6')

    # One2many relations
    guard_inspection_lines = fields.One2many(
        'electrical.guarding.inspection.line',
        'checklist_id',
        string='Guard Inspection Lines'
    )

    comment_lines = fields.One2many(
        'electrical.guarding.comment.line',
        'checklist_id',
        string='Comment Lines'
    )

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        # Auto-generate some default inspection lines if none provided
        record = super(ElectricalGuardingChecklist, self).create(vals)
        if not record.guard_inspection_lines:
            # Create some default empty lines
            for i in range(5):
                self.env['electrical.guarding.inspection.line'].create({
                    'checklist_id': record.id,
                    'guard_id_no': f'GUARD-{i + 1:03d}',
                    'location': f'Location {i + 1}',
                })
        return record
    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_electrical_guarding_report').report_action(self)



class ElectricalGuardingInspectionLine(models.Model):
    _name = 'electrical.guarding.inspection.line'
    _description = 'Electrical Guarding Inspection Line'

    checklist_id = fields.Many2one('electrical.guarding.checklist', string='Checklist', ondelete='cascade')
    guard_id_no = fields.Char(string='Guard ID No', required=True)
    location = fields.Char(string='Location', required=True)

    # Monthly status fields
    jan_status = fields.Char(string='January')
    feb_status = fields.Char(string='February')
    mar_status = fields.Char(string='March')
    apr_status = fields.Char(string='April')
    may_status = fields.Char(string='May')
    jun_status = fields.Char(string='June')
    jul_status = fields.Char(string='July')
    aug_status = fields.Char(string='August')
    sep_status = fields.Char(string='September')
    oct_status = fields.Char(string='October')
    nov_status = fields.Char(string='November')
    dec_status = fields.Char(string='December')


class ElectricalGuardingCommentLine(models.Model):
    _name = 'electrical.guarding.comment.line'
    _description = 'Electrical Guarding Comment Line'

    checklist_id = fields.Many2one('electrical.guarding.checklist', string='Checklist', ondelete='cascade')
    id_no = fields.Char(string='ID No', required=True)
    comment = fields.Text(string='Comment', required=True)