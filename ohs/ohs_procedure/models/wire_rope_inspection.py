from odoo import models, fields, api


class WireRopeInspection(models.Model):
    _name = 'wire.rope.inspection'
    _description = 'Wire Rope Inspection'


    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)
    inspector_name = fields.Char(string='Inspector Name')
    inspector_signature = fields.Binary(string='Inspector Signature')
    site_manager_name = fields.Char(string='Site Manager Name')
    site_manager_signature = fields.Binary(string='Site Manager Signature')
    line_ids = fields.One2many('wire.rope.inspection.line', 'inspection_id', string='Inspection Lines')
    comments = fields.Text(string='Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_wire_rope_inspection').report_action(self)



class WireRopeInspectionLine(models.Model):
    _name = 'wire.rope.inspection.line'
    _description = 'Wire Rope Inspection Line'

    inspection_id = fields.Many2one('wire.rope.inspection', string='Inspection')
    serial_no = fields.Integer(string='S.No.')
    id_no = fields.Char(string='ID NO')
    department_location = fields.Char(string='Department/Location')

    # Wire Rope Fields
    wear_corrosion = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Wear/Corrosion')
    kinks_deforming = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Kinks/Deforming')
    fatigue_square_breaks = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Fatigue: Square Breaks')
    drying_out_lubrication = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Drying out of Lubrication')
    fitting_splices = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Fitting splices, Securing of fittings')
    mechanical_damage = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Mechanical Damage')

    # Hooks Fields
    spread_in_throat = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Spread in throat opening')
    cracked_nicked = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Cracked, nicked, chaffed')
    wear_on_eye = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Wear on eye, clevis, saddle, Load pin')
    side_bending = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Side bending')

    # Shackles Fields
    general_condition = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='General Condition')
    wear_on_pin = fields.Selection([
        ('OK', 'OK'),
        ('NOT', 'NOT Acceptable'),
        ('ELM', 'Equipment Lost or Missing'),
        ('REP', 'Equipment Being Repaired'),
        ('N/A', 'Not Applicable'),
    ], string='Wear on pin/threads')
    max_mass_load = fields.Float(string='Maximum Mass Load')

    accepted_rejected = fields.Selection([
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ], string='Accepted/Rejected')
    comments = fields.Text(string='Comments')

