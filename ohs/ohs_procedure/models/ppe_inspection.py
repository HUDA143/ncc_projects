
from odoo import models, fields, api


class PPEInspection(models.Model):
    _name = 'ppe.inspection'
    _description = 'Monthly PPE Inspection'

    operating_area = fields.Char(string="Operating Area")
    department = fields.Char(string="Department")
    project_name = fields.Char(string="Project Name")
    contractor_name = fields.Char(string="Contractor Name")
    project_type = fields.Char(string="Project Type")
    contract_no = fields.Char(string="Contract No.")

    ppe_inspection_line_ids = fields.One2many(
        'ppe.inspection.line', 'inspection_id', string="Inspection Lines")

    supervisor_name = fields.Char(string="Supervisor's Name")
    date_inspection = fields.Date(string="Date of Inspection", default=fields.Date.today)
    supervisor_signature = fields.Binary(string="Supervisor's Signature")
    spot_check = fields.Char(string="Spot-Check/Audit")



    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    ppe_comments_line_ids = fields.One2many(
        'ppe.inspection.comment', 'inspection_id', string="Comments")

    def print_report(self):
        # pass
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_ppe_inspection').report_action(self)


class PPEInspectionLine(models.Model):
    _name = 'ppe.inspection.line'
    _description = 'PPE Inspection Line'

    inspection_id = fields.Many2one('ppe.inspection', string="Inspection")
    serial_no = fields.Char(string="S.No.")
    ppe_no = fields.Selection([
        ('E1', 'E1 - Head protection (Hard hat etc.)'),
        ('E2', 'E2 - Eye and face protection'),
        ('E3', 'E3 - Foot protection'),
        ('E4', 'E4 - Dust masks/respirators'),
        ('E5', 'E5 - Ear protection'),
        ('E6', 'E6 - Hand protection (Gloves)'),
        ('E7', 'E7 - Welding protection (Shield glass)'),
        ('E8', 'E8 - Fall arrest protection (Harness)'),
        ('E9', 'E9 - Protective clothing (Overalls etc.)'),
        ('E10', 'E10 - Arc Flash CAT 2&4'),
        ('E11', 'E11 - Other'),
    ], string="PPE NO")
    ppe_name = fields.Char(string="PPE NAME", compute="_compute_ppe_name", store=True)

    jan_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="JAN")

    feb_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="FEB")
    mar_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="MAR")
    apr_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="APR")
    may_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="MAY")
    jun_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="JUN")
    jul_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="JUL")
    aug_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="AUG")
    sep_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="SEP")
    oct_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="OCT")
    nov_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="NOV")
    dec_status = fields.Selection([
        ('ok', 'OK'),
        ('d1', 'D1 - Soiling'),
        ('d2', 'D2 - Contamination from hazardous materials'),
        ('d3', 'D3 - Rips, tears, cuts in any layers'),
        ('d4', 'D4 - Moisture barrier integrity'),
        ('d5', 'D5 - Shrinkage'),
        ('d6', 'D6 - Loss of elasticity & flexibility'),
        ('d7', 'D7 - Physical damage or missing components'),
        ('d8', 'D8 - Thermal damage such as charring, burn holes, or melting'),
        ('d9', 'D9 - Zippers/Velcro/Closure Functional'),
        ('d10', 'D10 - Other'),
    ], string="DEC")

    # Add similar fields for MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC

    @api.depends('ppe_no')
    def _compute_ppe_name(self):
        for record in self:
            if record.ppe_no:
                record.ppe_name = dict(self._fields['ppe_no'].selection).get(record.ppe_no).split('- ')[1]
            else:
                record.ppe_name = False


class PPEInspectionComment(models.Model):
    _name = 'ppe.inspection.comment'
    _description = 'PPE Inspection Comment'

    inspection_id = fields.Many2one('ppe.inspection', string="Inspection")
    serial_no = fields.Char(string="NO.")
    deviation = fields.Char(string="DEVIATION")
    corrective_action = fields.Char(string="CORRECTIVE ACTION")
    date = fields.Date(string="DATE")