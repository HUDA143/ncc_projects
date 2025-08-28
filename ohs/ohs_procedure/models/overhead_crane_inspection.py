from odoo import models, fields, api
from datetime import datetime, timedelta


class OverheadCraneDailyInspection(models.Model):
    _name = 'overhead.crane.daily.inspection'
    _description = 'Overhead Crane Daily Inspection'
    _order = 'inspection_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Crane Information
    location_area_zone = fields.Char(string='Location/Area/Zone')
    operator_name = fields.Char(string='Name of Operator')
    certificate_expiry_date = fields.Date(string='Certificate Expiry Date')
    overhead_crane_no = fields.Char(string='Overhead Crane No.')
    serial_no = fields.Char(string='Serial No.')
    slings_shackles_beams = fields.Char(string='Slings, Shackles, Beams')
    serial_nos = fields.Char(string='Serial Nos.')

    # Inspection Details
    week_no = fields.Char(string='Week No.')
    inspection_date = fields.Date(string='Date', default=fields.Date.context_today)

    # Daily inspection checkpoints for a week (Saturday to Friday)
    checkpoint_ids = fields.One2many('overhead.crane.checkpoint', 'inspection_id', string='Checkpoints')

    # Approval Section
    checked_by_operator_name = fields.Char(string='Checked By - Operator Name')
    checked_by_signature = fields.Binary(string='Checked By Signature')

    reviewed_by_supervisor_name = fields.Char(string='Reviewed By - Supervisor Name')
    reviewed_by_signature = fields.Binary(string='Reviewed By Signature')

    # Comments
    findings_comments = fields.Text(string='Findings & Comments')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    @api.model
    def _get_default_checkpoints(self):
        """Return default checkpoint descriptions"""
        return [
            'Check the inspection sticker and the correct color code.',
            'Crane main disconnect switch',
            'Check the functions of the remote control. (up, down, east, west, north & south)',
            'Visual check of the wire rope for damage',
            'Check Hook (Bent, cracked, and Safety latch)',
            'Check Upper Limit Switch (Hook block stop)',
            'Check the Brake System (Trolley, bridge, and hoist)',
            'Check Trolley and Bridge Travel (stopper in place and limits working, travel path must be clear of obstructions)',
            'Inspect Rigging Equipment to be Utilized (Slings, shackles, guide ropes, use personnel protection equipment)',
            'Check the movement signaling device and amber rotating light.',
            'Check the lubrication of moving parts',
            'Check Notice: High tension wires displayed. Check Notice: Stating maximum load displayed.',
            'Check Safe accessibility & machine guards fitted.',
            'Check the Fire Extinguisher fitted and serviced.',
            'Other:'
        ]

    def action_populate_default_checkpoints(self):
        """Populate default checkpoints for the inspection"""
        self.ensure_one()

        # Clear existing checkpoints
        self.checkpoint_ids.unlink()

        # Create default checkpoints
        default_checkpoints = self._get_default_checkpoints()

        checkpoint_vals = []
        for i, description in enumerate(default_checkpoints, 1):
            checkpoint_vals.append({
                'inspection_id': self.id,
                'checkpoint_description': description,
                'sequence': i * 10,
            })

        self.env['overhead.crane.checkpoint'].create(checkpoint_vals)

        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Success',
                'message': f'{len(default_checkpoints)} default checkpoints have been loaded.',
                'type': 'success',
            }
        }

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_overhead_crane_inspection_report').report_action(self)


class OverheadCraneCheckpoint(models.Model):
    _name = 'overhead.crane.checkpoint'
    _description = 'Overhead Crane Daily Inspection Checkpoint'
    _order = 'sequence, id'

    inspection_id = fields.Many2one('overhead.crane.daily.inspection', string='Inspection', ondelete='cascade')
    checkpoint_description = fields.Text(string='Checkpoint Description', required=True)
    sequence = fields.Integer(string='Sequence', default=10)

    # Daily inspection fields (Saturday to Friday)
    saturday = fields.Char(string='Sat')
    sunday = fields.Char(string='Sun')
    monday = fields.Char(string='Mon')
    tuesday = fields.Char(string='Tue')
    wednesday = fields.Char(string='Wed')
    thursday = fields.Char(string='Thu')
    friday = fields.Char(string='Fri')