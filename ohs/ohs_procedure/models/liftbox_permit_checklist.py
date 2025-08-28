# -*- coding: utf-8 -*-

from odoo import models, fields, api


class LiftBoxPermit(models.Model):
    _name = 'lift.box.permit'
    _description = 'Lift Box Permit Checklist'
    _rec_name = 'workbox_no'

    # Basic Information
    crane_type = fields.Char(string='Crane Type', required=True)
    location = fields.Char(string='Location', required=True)
    workbox_no = fields.Char(string='Workbox No.', required=True)
    task_description = fields.Text(string='Task Description', required=True)
    task_duration = fields.Char(string='Task Duration')
    approval_date = fields.Date(string='Approval Date', default=fields.Date.today)

    operating_area = fields.Char(string="Operating Area")
    department = fields.Char(string="Department")
    project_name = fields.Char(string="Project Name")
    contractor_name = fields.Char(string="Contractor Name")
    project_type = fields.Char(string="Project Type")
    contract_no = fields.Char(string="Contract No.")

    # Section A - Workbox Rigger Checklist
    suspension_slings = fields.Boolean(string='Four suspension slings with shackles moussed/hammer locked')
    safety_sling = fields.Boolean(string='Safety sling attached from workbox head ring')
    safety_latch = fields.Boolean(string='Safety latch on crane hook moussed closed')
    wll_check = fields.Boolean(string='Work Load Limit (WLL) verified')
    high_visibility_paint = fields.Boolean(string='High-visibility exterior paint')
    harness_anchor_points = fields.Boolean(string='Approved harness/lanyard anchor points')
    harness_lanyard = fields.Boolean(string='Harness & lanyard for each occupant')
    id_plate_wll = fields.Boolean(string='ID Plate - Work Load Limit (WLL)')
    id_plate_tare_mass = fields.Boolean(string='ID Plate - Tare Mass')
    id_plate_number = fields.Boolean(string='ID Plate - Identification Number')

    # Section B - Crane Operator Checklist
    prestart_check = fields.Boolean(string='Pre-start check completed with no faults identified')
    self_centering_controls = fields.Boolean(string='Fitted with self-centering controls and automatic brake engagement')
    failsafe_lockout = fields.Boolean(string='Fitted with failsafe positive lockout to prevent free-fall')
    up_limit_switch = fields.Boolean(string='Fitted with up-limit switch (anti two block)')
    down_limit_switch = fields.Boolean(string='Fitted with down-limit switch')
    minimum_wll = fields.Boolean(string='Has minimum WLL of at least double the total load')

    # Section C - Lifting Operations Supervisor Checklist
    crane_maintenance_current = fields.Boolean(string='Minimum scheduled crane maintenance current')
    max_three_occupants = fields.Boolean(string='No more than three occupants in workbox at a time')
    work_method_statements = fields.Boolean(string='Work method statements documented and work team/s briefed')
    workbox_certification_current = fields.Boolean(string='Workbox inspection/certification current')
    workbox_inspected_before_use = fields.Boolean(string='Workbox has been inspected before use')

    # Signatures and Certifications
    rigger_name = fields.Char(string='Rigger Name')
    rigger_cert_no = fields.Char(string='Rigger Certification Number')
    rigger_signature = fields.Char(string='Rigger Signature')

    crane_operator_name = fields.Char(string='Crane Operator Name')
    crane_operator_cert = fields.Char(string='Crane Operator Certification')
    crane_operator_signature = fields.Char(string='Crane Operator Signature')

    lifting_supervisor_name = fields.Char(string='Lifting Supervisor Name')
    lifting_supervisor_cert_no = fields.Char(string='Lifting Supervisor Cert No.')
    lifting_supervisor_signature = fields.Char(string='Lifting Supervisor Signature')

    manager_name = fields.Char(string='Manager Name')
    manager_signature = fields.Char(string='Manager Signature')



    create_date = fields.Datetime(string='Creation Date', readonly=True)

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    @api.model
    def create(self, vals):
        # Auto-generate workbox number if not provided
        if not vals.get('workbox_no'):
            vals['workbox_no'] = self.env['ir.sequence'].next_by_code('lift.box.permit') or 'LBP-001'
        return super(LiftBoxPermit, self).create(vals)

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_lift_box_permit').report_action(self)
    @api.constrains('task_duration')
    def _check_wind_speed_warning(self):
        """Add constraint or warning for wind speed"""
        # This could be extended to check weather conditions
        pass

    def name_get(self):
        """Custom name display"""
        result = []
        for record in self:
            name = f"{record.workbox_no} - {record.location}"
            result.append((record.id, name))
        return result