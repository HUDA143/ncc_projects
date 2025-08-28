from odoo import models, fields, api, _
from odoo.exceptions import UserError


class ExcavationInspection(models.Model):
    _name = 'excavation.inspection'
    _description = 'Daily Excavation Inspection'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_of_inspection desc'

    # Header Information
    name = fields.Char('Reference', default=lambda self: _('New'), readonly=True)
    operating_area = fields.Char('Operating Area', required=True)
    department = fields.Char('Department', required=True)
    project_name = fields.Char('Project Name', required=True)
    contractor_name = fields.Char('Contractor Name')
    project_type = fields.Char('Project Type')
    contract_no = fields.Char('Contract No.')

    # Excavation Details
    excavation_location = fields.Char('Excavation Location', required=True)
    excavation_supervisor = fields.Char('Excavation Supervisor', required=True)
    depth_of_excavation = fields.Float('Depth of Excavation (meters/feet)')
    width_of_excavation = fields.Float('Width of Excavation (meters/feet)')
    date_of_inspection = fields.Date('Date of Inspection', default=fields.Date.today, required=True)

    # Inspection Lines
    inspection_line_ids = fields.One2many(
        'excavation.inspection.line',
        'inspection_id',
        string='Inspection Items'
    )

    # Signatures
    inspector_name = fields.Char('Inspector Name', required=True)
    inspector_signature = fields.Binary('Inspector Signature')
    inspector_date = fields.Date('Inspector Date', default=fields.Date.today)

    site_manager_name = fields.Char('Site Manager Name')
    site_manager_signature = fields.Binary('Site Manager Signature')
    site_manager_date = fields.Date('Site Manager Date')

    notes = fields.Text('Additional Notes')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        # Generate sequence number if new
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('excavation.inspection') or _('New')

        # Create the inspection record
        inspection = super(ExcavationInspection, self).create(vals)

        # Automatically create default inspection items
        inspection._create_default_inspection_items()

        return inspection

    def _create_default_inspection_items(self):
        """Create default inspection items for this inspection"""
        if self.inspection_line_ids:
            return  # Don't create if items already exist

        # Get default inspection items
        default_items = self._get_default_inspection_items()

        # Prepare items for creation
        items_to_create = []
        for seq, requirement in default_items.items():
            items_to_create.append({
                'sequence': seq,
                'safety_requirement': requirement,
                'inspection_id': self.id,
                'yes': False,
                'no': False,
                'na': False,
            })

        # Create all items at once
        if items_to_create:
            self.env['excavation.inspection.line'].create(items_to_create)

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_excavation_inspection').report_action(self)

    def action_create_default_items(self):
        """Button action to create default inspection items"""
        self.ensure_one()
        if self.inspection_line_ids:
            raise UserError(_("Inspection items already exist. Please delete existing items first."))

        self._create_default_inspection_items()
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }

    def _get_default_inspection_items(self):
        """Get default inspection items with dynamic context"""
        project_name = self.project_name or "N/A"
        excavation_location = self.excavation_location or "N/A"
        operating_area = self.operating_area or "N/A"
        department = self.department or "N/A"
        excavation_supervisor = self.excavation_supervisor or "N/A"

        return {
            1: f"Valid/current Work Permit displayed/available at worksite for {project_name} in {excavation_location}.",
            2: f"Confined Space Entry Permit, issued and displayed/available on site for {project_name}.",
            3: f"Risk Assessment, JSP and risk-based Toolbox Talks conducted with workers prior to start of excavation work at {excavation_location}. Displayed/available on site.",
            4: f"Pre-Excavation Checklist completed prior to digging at {excavation_location} under supervision of {excavation_supervisor}.",
            5: f"All relevant departments and stakeholders in {department} notified prior to digging at {excavation_location}.",
            6: f"Underground utilities, cables and pipeline located and marked prior to digging at {excavation_location}.",
            7: f"Gas testing required, and performed for excavations deeper than 1.2 m (4ft) at {excavation_location}.",
            8: f"Stand-by Man and/or Fire Watch on site at {excavation_location} for {project_name}.",
            9: f"Pedestrian crossovers provide (with guardrails) at {excavation_location}.",
            10: f"Access to plant/facilities/offices/shops etc. maintained in {operating_area}.",
            11: f"Excavation near to a roadway at {excavation_location} has flagmen with bright orange vests and red flags provided.",
            12: f"Installed shoring/sloping/benching acceptable to prevent sidewall cave-in at {excavation_location}. If not, possible trench boxes shall be used to protect workers from excavation collapse?",
            13: f"Shoring material at {excavation_location} in sound condition and free of damage/defects.",
            14: f"Shoring installed/maintained by qualified personnel at {excavation_location} under {excavation_supervisor}.",
            15: f"Adequate stairs, ramps and/or ladders (not homemade) provided within a travel distance of 7.5 m (25ft) at {excavation_location}.",
            16: f"Ladders at {excavation_location} properly secured and extend 1 m (3ft) above the surface.",
            17: f"Excavations at {excavation_location} free of tension cracks or other evidence of sidewall failure.",
            18: f"Excavations at {excavation_location} free of water, hydrocarbons, or other toxic substances.",
            19: f"Materials and spoils set back at least 1m (3ft) from the excavation's edge at {excavation_location}.",
            20: f"Underground utilities and piping at {excavation_location} located, marked and protected from damage.",
            21: f"Excavation at {excavation_location} clearly signed to warn those working there and public i.e., 'Warning--Deep Excavation'",
            22: f"Pedestrian barricades/lights placed at least 1m (3ft) from excavation edge at {excavation_location}.",
            23: f"Hard barricades for vehicles placed at least 1-2 meters from excavation edge at {excavation_location}.",
            24: f"Cranes not permitted closer to the edge of excavation at {excavation_location} than the depth of the excavation.",
            25: f"Excavation at {excavation_location} adequately illuminated especially at access and egress points and during hoisting operations.",
            26: f"Scaffolds erected no closer than 1.5 times the depth of excavation from its edge at {excavation_location}.",
            27: f"Overall conditions at {excavation_location} for {project_name} acceptable and safe for work.",
            28: f"Surface encumbrances/ loose rocks or soil at {excavation_location} removed or supported.",
            29: f"Minimum PPEs (Hard hats, Safety Shoes, gloves and reflective vests are provided and worn by all employees at {excavation_location}.",
            30: f"Employees prohibited from working on the shoring, faces of slopes or benched excavations above other employees at {excavation_location}.",
            31: f"Approved ramps at {excavation_location} constructed of materials with uniform thickness, cleated together on the bottom, equipped with no-slip surface for Equipment/vehicle Crossings.",
            32: f"Inspections made after every rainstorm or other hazard-increasing occurrence at {excavation_location}.",
            33: f"Emergency equipment, such as breathing apparatus, safety harness and lifeline, and/or basket stretcher readily available at {excavation_location} where hazardous atmospheres could or do exist.",
            34: f"Others (specify for {project_name} at {excavation_location}):",
            35: f"Others (specify for {project_name} at {excavation_location}):",
            36: f"Others (specify for {project_name} at {excavation_location}):",
        }


class ExcavationInspectionLine(models.Model):
    _name = 'excavation.inspection.line'
    _description = 'Excavation Inspection Line'
    _order = 'sequence'

    inspection_id = fields.Many2one(
        'excavation.inspection',
        string='Inspection',
        ondelete='cascade',
        required=True
    )
    sequence = fields.Integer('No.', required=True)
    safety_requirement = fields.Text('Safety Requirement', required=True)
    yes = fields.Boolean('Yes')
    no = fields.Boolean('No')
    na = fields.Boolean('N/A')
    observation_recommendation = fields.Text('Observation & Recommendation')
    closed_out = fields.Boolean('Closed Out (Y/N)')

    @api.constrains('yes', 'no', 'na')
    def _check_yes_no_na_exclusive(self):
        for record in self:
            if sum([bool(record.yes), bool(record.no), bool(record.na)]) > 1:
                raise UserError(_("Only one of Yes/No/N/A can be selected for each item."))

    @api.onchange('yes')
    def _onchange_yes(self):
        if self.yes:
            self.no = False
            self.na = False

    @api.onchange('no')
    def _onchange_no(self):
        if self.no:
            self.yes = False
            self.na = False

    @api.onchange('na')
    def _onchange_na(self):
        if self.na:
            self.yes = False
            self.no = False

    @api.model
    def create_default_items(self, inspection_id):
        """Create default inspection items - kept for backward compatibility"""
        inspection = self.env['excavation.inspection'].browse(inspection_id)
        if inspection.exists():
            inspection._create_default_inspection_items()

    def _get_default_inspection_items_with_context(self, project_name, excavation_location, operating_area, department,
                                                   excavation_supervisor):
        """Get default inspection items with dynamic context - kept for backward compatibility"""
        return {
            # This method is kept for backward compatibility but not used
            # The main logic is now in the parent model's _get_default_inspection_items method
        }