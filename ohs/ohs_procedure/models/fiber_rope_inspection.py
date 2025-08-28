# models/fiber_rope_inspection.py
from odoo import models, fields, api


class FiberRopeInspection(models.Model):
    _name = 'fiber.rope.inspection'
    _description = 'Fiber Rope/Web Sling Inspection'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspector Information
    inspector_name = fields.Char(string='Inspector Name', required=True)
    inspector_signature = fields.Binary(string='Inspector Signature')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)

    # Site Manager Information
    site_manager_name = fields.Char(string='Site Manager Name')
    site_manager_signature = fields.Binary(string='Site Manager Signature')
    site_manager_date = fields.Date(string='Site Manager Date')

    # Inspection Lines
    inspection_line_ids = fields.One2many(
        'fiber.rope.inspection.line',
        'inspection_id',
        string='Inspection Lines'
    )

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    # Comments
    comments = fields.Text(string='Comments')
    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_fiber_rope_inspection').report_action(self)


class FiberRopeInspectionLine(models.Model):
    _name = 'fiber.rope.inspection.line'
    _description = 'Fiber Rope Inspection Line'

    inspection_id = fields.Many2one('fiber.rope.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='S.No.', default=10)
    id_no = fields.Char(string='ID NO', required=True)
    department_location = fields.Char(string='Department/Location')

    # Rope Sling Inspections
    free_from_wear = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Free from wear, abrasion, mechanical damage')

    free_from_broken_fibers = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Free from broken, cut, powdered fibers')

    free_from_displaced_strands = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Free from displaced years/strands')

    condition_strands_safe = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Condition of strands safe')

    free_from_discoloration = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Free from discoloration')

    # Hooks Inspections
    free_from_corrosives_heat = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Free from exposure to corrosives, Heat')

    throat_opening_spread = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Spread in throat opening')

    cracked_nicked_chaffed = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Cracked, nicked, chaffed')

    wear_on_eye_clevis = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Wear on eye, clevis, saddle, Load pin')

    # Shackles Inspections
    side_bending = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Side bending')

    general_condition = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='General Condition')

    wear_on_pin_threads = fields.Selection([
        ('OK', 'OK - Acceptable'),
        ('NOT', 'NOT - Not Acceptable'),
        ('ELM', 'ELM - Equipment Lost or Missing'),
        ('REP', 'REP - Equipment Being Repaired'),
        ('N/A', 'N/A - Not Applicable')
    ], string='Wear on pin/threads')

    # Final Status
    accepted_rejected = fields.Selection([
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected')
    ], string='Accepted/Rejected')

    @api.model
    def create(self, vals):
        if not vals.get('sequence'):
            max_sequence = self.search([('inspection_id', '=', vals.get('inspection_id'))],
                                       order='sequence desc', limit=1)
            vals['sequence'] = (max_sequence.sequence or 0) + 1
        return super().create(vals)