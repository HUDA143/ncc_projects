from odoo import models, fields, api


class EarthLeakageInspection(models.Model):
    _name = 'earth.leakage.inspection'
    _description = 'Earth Leakage Inspection'
    _order = 'create_date desc'

    # Header Information

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspector_name = fields.Char(string='Inspector Name')
    year = fields.Char(string='Year', default=lambda self: str(fields.Date.today().year))

    # Inspection Lines
    inspection_line_ids = fields.One2many('earth.leakage.inspection.line', 'inspection_id', string='Inspection Lines')

    # Comments
    comment_ids = fields.One2many('earth.leakage.inspection.comment', 'inspection_id', string='Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_earth_leakage_inspection').report_action(self)



class EarthLeakageInspectionLine(models.Model):
    _name = 'earth.leakage.inspection.line'
    _description = 'Earth Leakage Inspection Line'

    inspection_id = fields.Many2one('earth.leakage.inspection', string='Inspection', ondelete='cascade')
    location = fields.Char(string='Location')
    db_no = fields.Char(string='D.B No.')
    el_setting = fields.Char(string='E.L. Setting')
    circuit = fields.Char(string='Circuit')
    switch_socket_no = fields.Char(string='Switch Socket No.')

    # 1st Quarter
    q1_check = fields.Char(string='1st Quarter Check')
    q1_action = fields.Char(string='1st Quarter Action')

    # 2nd Quarter
    q2_check = fields.Char(string='2nd Quarter Check')
    q2_action = fields.Char(string='2nd Quarter Action')

    # 3rd Quarter
    q3_check = fields.Char(string='3rd Quarter Check')
    q3_action = fields.Char(string='3rd Quarter Action')

    # 4th Quarter
    q4_check = fields.Char(string='4th Quarter Check')
    q4_action = fields.Char(string='4th Quarter Action')


class EarthLeakageInspectionComment(models.Model):
    _name = 'earth.leakage.inspection.comment'
    _description = 'Earth Leakage Inspection Comment'

    inspection_id = fields.Many2one('earth.leakage.inspection', string='Inspection', ondelete='cascade')
    id_number = fields.Char(string='ID Number')
    comments = fields.Text(string='Comments')
    action = fields.Text(string='Action')

