from odoo import models, fields, api


class ScaffoldingInspection(models.Model):
    _name = 'scaffolding.inspection'
    _description = 'Scaffolding Inspection Register'
    _order = 'inspection_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection Details
    inspection_date = fields.Date(string='Inspection Date', required=True, default=fields.Date.context_today)
    load_capacity_m2 = fields.Float(string='Load Capacity M2')
    scaffold_no = fields.Char(string='Scaffold No.')
    location = fields.Text(string='Location')

    # Reason for Inspection
    reason_erection = fields.Boolean(string='Erection')
    reason_modification = fields.Boolean(string='After Modification')
    reason_dismantle = fields.Boolean(string='Dismantle')
    inspection_no = fields.Char(string='Inspection No.')

    # Scaffold Framework Inspection Items
    framework_ids = fields.One2many('scaffolding.framework.line', 'inspection_id', string='Framework Inspection')
    platform_ids = fields.One2many('scaffolding.platform.line', 'inspection_id', string='Platform Inspection')

    # Approval Section
    inspector_name = fields.Char(string='Scaffolding Inspector')
    inspector_date = fields.Date(string='Inspector Date')
    inspector_signature = fields.Binary(string='Inspector Signature')

    safety_officer_name = fields.Char(string='Safety Officer Name')
    safety_officer_date = fields.Date(string='Safety Officer Date')
    safety_officer_signature = fields.Binary(string='Safety Officer Signature')

    site_manager_name = fields.Char(string='Site Manager Name')
    site_manager_date = fields.Date(string='Site Manager Date')
    site_manager_signature = fields.Binary(string='Site Manager Signature')

    inspected_by = fields.Char(string='Inspected By')
    checked_by = fields.Char(string='Checked By')
    approved_by = fields.Char(string='Approved By')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_pdf_report(self):
            self.ensure_one()
            return self.env.ref('ohs_procedure.action_report_scaffolding_inspection').report_action(self)


    @api.model
    def create(self, vals):
        # Auto-populate framework and platform lines when creating new record
        record = super(ScaffoldingInspection, self).create(vals)

        # Create framework inspection lines
        framework_items = [
            'Firm footing (foundation).',
            'Sole plates under standards.',
            'Base plates under standards.',
            'Standards supported and secured.',
            'Standards effectively braced',
            'All Pins in Place (coupling pins)',
            'Scaffold level and plumb.',
            'Horizontally and vertically secured.',
            'Free from makeshift devices',
            'Material corrosion free.',
            'Has public protection been provided (Barricades, warning signs, watchman, etc.)?',
            'All nuts and bolts tightened.',
            'Catch nets provided where necessary'
        ]

        for i, item in enumerate(framework_items, 1):
            self.env['scaffolding.framework.line'].create({
                'inspection_id': record.id,
                'sequence': i,
                'description': item,
            })

        # Create platform inspection lines
        platform_items = [
            'Planking in good condition.',
            'Planking securely fastened.',
            'Toe-boards fitted.',
            'Guard rails fitted.',
            'Safe and convenient access.',
            'Free from superfluous material.',
            'Warning Scaff tags signs displayed.',
            'Put log scaffold incline.',
            'Overhead Protection (access under deck barricaded, extended toe boards, mesh)'
        ]

        for i, item in enumerate(platform_items, 1):
            self.env['scaffolding.platform.line'].create({
                'inspection_id': record.id,
                'sequence': i,
                'description': item,
            })

        return record


class ScaffoldingFrameworkLine(models.Model):
    _name = 'scaffolding.framework.line'
    _description = 'Scaffolding Framework Inspection Line'
    _order = 'sequence'

    inspection_id = fields.Many2one('scaffolding.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='Sequence')
    description = fields.Text(string='Framework Item', required=True)
    deviations_faults = fields.Text(string='Deviations/Faults Found During Inspection')
    corrective_action = fields.Text(string='Corrective Action')
    signature = fields.Binary(string='Signature')


class ScaffoldingPlatformLine(models.Model):
    _name = 'scaffolding.platform.line'
    _description = 'Scaffolding Platform Inspection Line'
    _order = 'sequence'

    inspection_id = fields.Many2one('scaffolding.inspection', string='Inspection', ondelete='cascade')
    sequence = fields.Integer(string='Sequence')
    description = fields.Text(string='Platform Item', required=True)
    deviations_faults = fields.Text(string='Deviations/Faults Found During Inspection')
    corrective_action = fields.Text(string='Corrective Action')
    signature = fields.Binary(string='Signature')