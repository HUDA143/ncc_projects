from odoo import models, fields, api
from datetime import datetime


class FireEquipmentInspection(models.Model):
    _name = 'fire.equipment.inspection'
    _description = 'Fire Fighting Equipment Inspection'
    _order = 'create_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    fire_equipment_type = fields.Selection([
        ('fire_extinguisher', 'Fire Extinguisher'),
        ('hose_reel', 'Hose Reel'),
        ('hydrant', 'Hydrant'),
        ('other', 'Other')
    ], string='Fire Fighting Equipment Type')

    # Inspection Lines
    inspection_line_ids = fields.One2many('fire.equipment.inspection.line', 'inspection_id', string='Inspection Items')

    # Monthly Inspection Tracking
    monthly_inspection_ids = fields.One2many('fire.equipment.monthly.inspection', 'inspection_id',
                                             string='Monthly Inspections')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_fire_equipment_inspection_report').report_action(self)


class FireEquipmentInspectionLine(models.Model):
    _name = 'fire.equipment.inspection.line'
    _description = 'Fire Equipment Inspection Line'

    inspection_id = fields.Many2one('fire.equipment.inspection', string='Inspection', ondelete='cascade')
    id_no = fields.Char(string='ID NO', required=True)
    location = fields.Char(string='Location', required=True)

    # Monthly checkboxes for each equipment
    jan_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='January')
    feb_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='February')
    mar_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='March')
    apr_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='April')
    may_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='May')
    jun_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='June')
    jul_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='July')
    aug_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='August')
    sep_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='September')
    oct_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='October')
    nov_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='November')
    dec_status = fields.Selection([('ok', 'OK'), ('defect', 'Defect')], string='December')


class FireEquipmentMonthlyInspection(models.Model):
    _name = 'fire.equipment.monthly.inspection'
    _description = 'Monthly Fire Equipment Inspection'

    inspection_id = fields.Many2one('fire.equipment.inspection', string='Inspection', ondelete='cascade')
    month = fields.Selection([
        ('jan', 'January'), ('feb', 'February'), ('mar', 'March'),
        ('apr', 'April'), ('may', 'May'), ('jun', 'June'),
        ('jul', 'July'), ('aug', 'August'), ('sep', 'September'),
        ('oct', 'October'), ('nov', 'November'), ('dec', 'December')
    ], string='Month', required=True)

    date_inspected = fields.Date(string='Date Inspected')
    inspector_initials = fields.Char(string="Inspector's Initials")
    spot_check_audit = fields.Char(string='Spot check / Audit')