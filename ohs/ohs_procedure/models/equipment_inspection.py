from odoo import models, fields, api


class EquipmentInspection(models.Model):
    _name = 'equipment.inspection'
    _description = 'Equipment Inspection Record'

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)
    inspector = fields.Many2one('res.users', string='Inspector', default=lambda self: self.env.user)

    # Equipment lines
    inspection_line_ids = fields.One2many(
        'equipment.inspection.line',
        'inspection_id',
        string='Equipment Inspection Lines'
    )

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_equipment_inspection').report_action(self)

    notes = fields.Text(string='Notes',
                        default="""Do not "tick". Write Ok or use the code of the specific deviation in the legend. If the Equipment is defective, it must be tagged "Defective" and must be reported to the person responsible for the repair of the equipment. If the equipment is beyond repair, it must be destroyed and discarded. New equipment to replace the discarded equipment must be obtained to discourage the use of makeshift equipment.""")


class EquipmentInspectionLine(models.Model):
    _name = 'equipment.inspection.line'
    _description = 'Equipment Inspection Line'

    inspection_id = fields.Many2one('equipment.inspection', string='Inspection')
    equipment_id = fields.Char(string='Equipment ID No.')
    equipment_description = fields.Char(string='Equipment Description')
    location = fields.Char(string='Location')
    voltage = fields.Char(string='Voltage')

    # Monthly inspection status
    jan_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='January')

    feb_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='February')
    mar_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='MAR')
    apr_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='APR')
    may_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='MAY')
    jun_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='JUN')
    jly_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='JLY')
    aug_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='AUG')
    sep_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='SEP')
    oct_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='OCT')
    nov_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='NOV')
    dec_status = fields.Selection([
        ('ok', 'OK'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('c', 'C'),
        ('l1', 'L1'),
        ('l2', 'L2'),
        ('l3', 'L3'),
        ('l4', 'L4'),
        ('l5', 'L5'),
        ('l6', 'L6'),
        ('l7', 'L7'),
        ('l8', 'L8'),
        ('l9', 'L9'),
        ('l10', 'L10'),
        ('l11', 'L11'),
        ('l12', 'L12'),
    ], string='DES')
    ocr_status = fields.Selection([
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], string='OCR Status')


