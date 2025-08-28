from odoo import models, fields, api
from datetime import datetime


class GasWeldingInspection(models.Model):
    _name = 'gas.welding.inspection'
    _description = 'Gas Welding and Cutting Inspection'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection Lines
    # inspection_line_ids = fields.One2many('gas.welding.inspection.line', 'inspection_id', string='Inspection Items')

    # Monthly Tracking
    equipment_tracking_ids = fields.One2many('gas.welding.equipment.tracking', 'inspection_id',
                                             string='Equipment Tracking')

    # Inspector Information
    inspector_name = fields.Char(string='Name of Inspector')
    inspection_date = fields.Date(string='Date of Inspection', default=fields.Date.context_today)
    inspector_signature = fields.Binary(string='Signature')

    # Comments
    comment_ids = fields.One2many('gas.welding.inspection.comment', 'inspection_id', string='Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_gas_welding_inspection').report_action(self)


class GasWeldingEquipmentTracking(models.Model):
    _name = 'gas.welding.equipment.tracking'
    _description = 'Gas Welding Equipment Monthly Tracking'

    inspection_id = fields.Many2one('gas.welding.inspection', string='Inspection', ondelete='cascade')
    id_no = fields.Char(string='ID NO', required=True)
    location = fields.Char(string='Location', required=True)

    # Monthly fields
    jan = fields.Char(string='JAN')
    feb = fields.Char(string='FEB')
    mar = fields.Char(string='MAR')
    apr = fields.Char(string='APR')
    may = fields.Char(string='MAY')
    jun = fields.Char(string='JUN')
    jul = fields.Char(string='JUL')
    aug = fields.Char(string='AUG')
    sep = fields.Char(string='SEP')
    oct = fields.Char(string='OCT')
    nov = fields.Char(string='NOV')
    dec = fields.Char(string='DEC')


class GasWeldingInspectionComment(models.Model):
    _name = 'gas.welding.inspection.comment'
    _description = 'Gas Welding Inspection Comments'

    inspection_id = fields.Many2one('gas.welding.inspection', string='Inspection', ondelete='cascade')
    id_no = fields.Char(string='ID NO')
    comment = fields.Text(string='Comments')

    @api.model
    def create(self, vals):
        # Auto-generate ID NO if not provided
        if not vals.get('id_no'):
            existing_comments = self.search([('inspection_id', '=', vals.get('inspection_id'))])
            vals['id_no'] = str(len(existing_comments) + 1)
        return super().create(vals)