# models/air_compressor_checklist.py

from odoo import models, fields, api


class AirCompressorChecklist(models.Model):
    _name = 'air.compressor.checklist'
    _description = 'Air Compressor Checklist'
    _order = 'date_inspection desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    name = fields.Char(string='Checklist Reference', required=True, copy=False, readonly=True, default='New')
    id_no = fields.Char(string='ID No', required=True)
    department = fields.Char(string='Department', required=True)
    location = fields.Char(string='Location', required=True)

    # Quarterly inspection fields
    q1_status = fields.Selection([
        ('ok', 'OK'),
        ('a1', 'A1'), ('a2', 'A2'), ('a3', 'A3'), ('a4', 'A4'), ('a5', 'A5'),
        ('a6', 'A6'), ('a7', 'A7'), ('a8', 'A8'), ('a9', 'A9'), ('a10', 'A10'),
        ('a11', 'A11'), ('a12', 'A12'), ('a13', 'A13'),
        ('elm', 'ELM'), ('rep', 'REP'), ('c', 'C')
    ], string='1st Quarter')

    q2_status = fields.Selection([
        ('ok', 'OK'),
        ('a1', 'A1'), ('a2', 'A2'), ('a3', 'A3'), ('a4', 'A4'), ('a5', 'A5'),
        ('a6', 'A6'), ('a7', 'A7'), ('a8', 'A8'), ('a9', 'A9'), ('a10', 'A10'),
        ('a11', 'A11'), ('a12', 'A12'), ('a13', 'A13'),
        ('elm', 'ELM'), ('rep', 'REP'), ('c', 'C')
    ], string='2nd Quarter')

    q3_status = fields.Selection([
        ('ok', 'OK'),
        ('a1', 'A1'), ('a2', 'A2'), ('a3', 'A3'), ('a4', 'A4'), ('a5', 'A5'),
        ('a6', 'A6'), ('a7', 'A7'), ('a8', 'A8'), ('a9', 'A9'), ('a10', 'A10'),
        ('a11', 'A11'), ('a12', 'A12'), ('a13', 'A13'),
        ('elm', 'ELM'), ('rep', 'REP'), ('c', 'C')
    ], string='3rd Quarter')

    q4_status = fields.Selection([
        ('ok', 'OK'),
        ('a1', 'A1'), ('a2', 'A2'), ('a3', 'A3'), ('a4', 'A4'), ('a5', 'A5'),
        ('a6', 'A6'), ('a7', 'A7'), ('a8', 'A8'), ('a9', 'A9'), ('a10', 'A10'),
        ('a11', 'A11'), ('a12', 'A12'), ('a13', 'A13'),
        ('elm', 'ELM'), ('rep', 'REP'), ('c', 'C')
    ], string='4th Quarter')

    # Inspector information
    inspector_name = fields.Char(string='Name of Inspector')
    date_inspection = fields.Date(string='Date of Inspection', default=fields.Date.context_today)
    inspector_initial = fields.Char(string='Initial', size=10)

    # Comments
    comments = fields.Text(string='Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_air_compressor_checklist').report_action(self)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('air.compressor.checklist') or 'New'
        return super(AirCompressorChecklist, self).create(vals)

    def get_deviation_text(self, code):
        """Return the deviation text for a given code"""
        deviations = {
            'a1': 'Dirty – oil /dust, etc., on the compressor',
            'a2': 'Oil leaks on the compressor',
            'a3': 'V–Belt drive not guarded',
            'a4': 'The guard does not cover back backside',
            'a5': 'No red line on meter dial face',
            'a6': 'Safety valve not accessible, locked, sealed, or calibrated',
            'a7': 'Compressor not numbered or identified',
            'a8': 'The manufacturer plate is not displayed or visible',
            'a9': 'Water drained & drain cock okay',
            'a10': 'Free of external corrosion',
            'a11': 'Compressor due for pressure test- according to legal standard',
            'a12': 'Electric cord, plug in poor state of repair',
            'a13': 'Other - Specify',
            'ok': 'ALL IN GOOD CONDITION',
            'elm': 'EQUIPMENT LOST OR MISSING',
            'rep': 'EQUIPMENT BEING REPAIRED',
            'c': 'COMMENTS'
        }
        return deviations.get(code, '')


class AirCompressorChecklistLine(models.Model):
    _name = 'air.compressor.checklist.line'
    _description = 'Air Compressor Checklist Line'

    checklist_id = fields.Many2one('air.compressor.checklist', string='Checklist', required=True, ondelete='cascade')
    id_no = fields.Char(string='ID No', required=True)
    department = fields.Char(string='Department')
    location = fields.Char(string='Location')
    q1_status = fields.Char(string='1st Quarter')
    q2_status = fields.Char(string='2nd Quarter')
    q3_status = fields.Char(string='3rd Quarter')
    q4_status = fields.Char(string='4th Quarter')