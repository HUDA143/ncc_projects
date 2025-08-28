# models/chain_block_inspection.py
from odoo import models, fields, api


class ChainBlockInspection(models.Model):
    _name = 'chain.block.inspection'
    _description = 'Portable Chain Block Inspection'
    _order = 'inspection_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)

    # Inspection Lines
    inspection_line_ids = fields.One2many('chain.block.inspection.line', 'inspection_id', string='Inspection Lines')

    # Comments
    fault_comments = fields.Text(string='Comments (ID No Fault)')

    # Inspector Information
    inspector_name = fields.Char(string='Inspector Name')
    inspector_signature = fields.Binary(string='Inspector Signature')
    inspector_date = fields.Date(string='Inspector Date', default=fields.Date.today)

    # Site Manager Information
    site_manager_name = fields.Char(string='Site Manager Name')
    site_manager_signature = fields.Binary(string='Site Manager Signature')
    site_manager_date = fields.Date(string='Site Manager Date')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_chain_block_inspection_report').report_action(self)


class ChainBlockInspectionLine(models.Model):
    _name = 'chain.block.inspection.line'
    _description = 'Chain Block Inspection Line'
    _order = 'sequence'

    inspection_id = fields.Many2one('chain.block.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='S.No.', default=1)
    id_no = fields.Char(string='ID NO')
    department_location = fields.Char(string='Department/Location')

    # Chain Links
    twisted_stretched_bent = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Twisted, stretched, bent')

    nicked_gouged_cracked = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Nicked, gouged, cracked')

    inter_link_side_barrel_wear = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Inter link and side barrel wear')

    distorted_damaged_master_links = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Distorted/Damaged master links')

    distorted_damaged_coupling_links = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Distorted/Damaged coupling links')

    distorted_damaged_attachments = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Distorted/Damaged attachments')

    # Hooks
    spread_throat_opening = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Spread in throat opening')

    cracked_nicked_chaffed = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Cracked, nicked, chaffed')

    wear_eye_clevis_saddle = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Wear on eye, clevis, saddle, Load pin')

    side_bending = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Side bending')

    general_condition = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='General Condition')

    # Shackles
    wear_pin_threads = fields.Selection([
        ('OK', 'OK'), ('NOT', 'NOT'), ('ELM', 'ELM'), ('REP', 'REP'), ('N/A', 'N/A')
    ], string='Wear on pin/threads')

    maximum_mass_load = fields.Float(string='Maximum Mass Load')

    accepted_rejected = fields.Selection([
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected')
    ], string='Accepted/Rejected')