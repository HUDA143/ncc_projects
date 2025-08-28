from odoo import models, fields, api

class PreCommissioningInspection(models.Model):
    _name = 'pre.commissioning.inspection'
    _description = 'Pre-Commissioning Inspection Checklist'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    department_site = fields.Char(string='Department/Site')
    inspection_date = fields.Date(string='Date', default=fields.Date.context_today)

    # Checklist Items
    checklist_line_ids = fields.One2many(
        'pre.commissioning.checklist.line',
        'inspection_id',
        string='Checklist Items'
    )

    # Sign-off Information
    management_name = fields.Char(string='Management Name')
    management_signature = fields.Binary(string='Management Signature')
    management_date = fields.Date(string='Management Date')

    engineering_name = fields.Char(string='Engineering/Technical Name')
    engineering_signature = fields.Binary(string='Engineering/Technical Signature')
    engineering_date = fields.Date(string='Engineering/Technical Date')

    safety_engineer_name = fields.Char(string='Safety Engineer Name')
    safety_engineer_signature = fields.Binary(string='Safety Engineer Signature')
    safety_engineer_date = fields.Date(string='Safety Engineer Date')

    production_name = fields.Char(string='Production Name')
    production_signature = fields.Binary(string='Production Signature')
    production_date = fields.Date(string='Production Date')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_pre_commissioning_inspection').report_action(self)

    @api.model
    def create(self, vals):
        # Create default checklist items when creating new inspection
        inspection = super(PreCommissioningInspection, self).create(vals)
        self._create_default_checklist_items(inspection)
        return inspection

    def _create_default_checklist_items(self, inspection):
        """Create default checklist items"""
        default_items = [
            'Has a proper lock-out system been provided?',
            'Are all moving machine parts adequately guarded?',
            'Is the interior of all guard\'s orange?',
            'Have proper stairways and fixed ladders been provided?',
            'Are handrails adequate?',
            'Are toe boards fitted where necessary?',
            'Are the floors non-slip?',
            'Are the floors and walkways correctly demarcated?',
            'Has provision been made for spillage / washing up?',
            'Are all controls clearly labeled and colored coded?',
            'Is the lighting level adequate?',
            'Is the ventilation, natural or forced adequate?',
            'Are suitable interlocks provided where necessary?',
            'Is the equipment correctly color coded?',
            'Is the noise level below 85 dB (A)?',
            'Is the dust/fume level acceptable?',
            'Is the equipment ergonomically, correct?',
            'Does the equipment comply with all the provisions of SEC design requirements?',
            'Are safety or critical valves etc. correctly set and identified?',
            'Are pressure gauges marked on the dial face?',
            'Does the equipment comply with the appropriate flameproof or explosion-proof category?',
            'Has adequate firefighting equipment been provided?',
            'Has the correct protective equipment been provided?',
            'Has the equipment been numbered and entered into the appropriate logbooks, registers, checklists, etc.?',
            'Are adequate warning notices, symbolic signs displayed?',
            'Has the staff been trained in the use of this plant/equipment/ standard operating/work procedure?',
            'Has a risk assessment been conducted?',
            'Is the maintenance system updated with new plant, equipment requirements (EOM available)?',
            'Other: Specify'
        ]

        for sequence, item in enumerate(default_items, 1):
            self.env['pre.commissioning.checklist.line'].create({
                'inspection_id': inspection.id,
                'sequence': sequence,
                'item_description': item,
            })


class PreCommissioningChecklistLine(models.Model):
    _name = 'pre.commissioning.checklist.line'
    _description = 'Pre-Commissioning Checklist Line'
    _order = 'sequence'

    inspection_id = fields.Many2one(
        'pre.commissioning.inspection',
        string='Inspection',
        ondelete='cascade'
    )
    sequence = fields.Integer(string='Sequence', default=10)
    item_description = fields.Text(string='Item Description', required=True)
    comments_observation = fields.Text(string='Comments/Observation')
    action_by = fields.Char(string='Action By')
    action_date = fields.Date(string='Date')
    status = fields.Selection([
        ('ok', 'OK'),
        ('not_ok', 'Not OK'),
        ('na', 'N/A')
    ], string='Status')