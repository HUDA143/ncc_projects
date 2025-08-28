from odoo import models, fields, api
from datetime import datetime, date


class StackingInspection(models.Model):
    _name = 'storage.inspections'
    _description = 'Stacking and Storage Inspection'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'operating_area'

    # Header Information
    operating_area = fields.Char(string='Operating Area', required=True, tracking=True)
    department = fields.Char(string='Department', required=True, tracking=True)
    project_name = fields.Char(string='Project Name', required=True, tracking=True)
    contractor_name = fields.Char(string='Contractor Name', required=True, tracking=True)
    project_type = fields.Char(string='Project Type', tracking=True)
    contract_no = fields.Char(string='Contract No.', tracking=True)

    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    # Inspector Information
    inspector_name = fields.Char(string='Inspector Name', required=True, tracking=True)
    inspection_date = fields.Date(
        string='Inspection Date',
        required=True,
        default=fields.Date.context_today,
        tracking=True
    )
    inspector_signature = fields.Binary(string='Inspector Signature')

    # Site Manager Information
    site_manager_name = fields.Char(string='Site Manager Name', required=True, tracking=True)
    site_manager_date = fields.Date(string='Site Manager Date', default=fields.Date.today, tracking=True)
    site_manager_signature = fields.Binary(string='Site Manager Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    # Inspection Items
    inspection_items = fields.One2many('storage.inspection.line', 'inspection_id', string='Inspection Items')

    def action_print_report(self):
        """Print inspection report"""
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_stacking_storage_inspection').report_action(self)

    @api.model
    def create(self, vals):
        """Create inspection with default items"""
        inspection = super(StackingInspection, self).create(vals)
        inspection._create_default_items()
        return inspection

    def _create_default_items(self):
        """Create default inspection items based on the form structure"""
        default_items = [
            # Administration
            (1, 'Administration', 'Dedicated and competent stacking supervisor appointed'),
            (2, 'Administration', 'Watchman / security appointed'),
            (3, 'Administration', 'Incoming and outgoing materials documented and updated report ready for audit'),
            (4, 'Administration', 'Weekly written inspection updated'),

            # General Safety Rules
            (5, 'General Safety Rules',
             'Stacking and storage areas surrounded by fencing or hoardings to prevent unauthorized entry'),
            (6, 'General Safety Rules',
             'Each employee required to work in elevated areas equipped with personal fall arrest equipment.'),
            (7, 'General Safety Rules',
             'Stacking area situated in a secure and safe location with no danger of vehicles or machinery coming in contact with them'),
            (8, 'General Safety Rules', 'All stacking observed safe and stable.'),
            (9, 'General Safety Rules',
             'Pertinent safety signs e.g., PPE to be worn, unauthorised entry, etc. posted at the entrance of the stacking area. Translated into Arabic, Hindi and other language known to the majority of persons in the area.'),
            (10, 'General Safety Rules',
             'No persons observed climbing onto unstable stacks. All climbing to access stacks done with the aid of a ladder or other safe means.'),
            (11, 'General Safety Rules',
             'Adequate means of access provided for personnel and machinery used to lift or transfer materials'),
            (12, 'General Safety Rules',
             'General stacking areas and access walkways free from redundant materials. Separate areas for rubbish and recyclable materials provided.'),
            (13, 'General Safety Rules',
             'Maximum stacking under sprinkler heads at least 650mm below sprinkler heads.'),
            (14, 'General Safety Rules',
             'Cabinets and storage compartments are kept neat and tidy. Heaviest objects stored in the lowest tier and lighter objects in the highest tiers to prevent top heaviness.'),

            # Base/Foundation
            (15, 'Base/Foundation', 'The base of stack level capable of sustaining the weight of the stack.'),
            (16, 'Base/Foundation',
             'Articles making up lower tiers capable of sustaining the weight of the articles stacked above them.'),
            (17, 'Base/Foundation',
             'All racks or other support structures used for the stacking of articles are structurally sound and able to support articles stacked on them.'),

            # Steel
            (18, 'Steel', 'Steel components / materials stacked separately from other articles'),
            (19, 'Steel', 'Steel components provided with base / pallet to prevent deterioration'),
            (20, 'Steel',
             'Steel components not compatible with other steels stacked separately (e.g., Carbon steel and stainless)'),
            (21, 'Steel',
             'Superfluous steel materials intended for disposal collected from the stacking areas to prevent obstruction and transferred to dedicated scrap collection area.'),

            # Pipe
            (22, 'Pipe',
             'Stacking of bigger pipes or any cylindrical objects such as pipes, round bars and cable drums must be suitably chocked or blocked i.e., dunnage.'),
            (23, 'Pipe', 'Bigger diameter pipes stacked beneath smaller pipes.'),

            # Woods/Timbers
            (24, 'Woods/Timbers', 'All nails removed from timber before stacking.'),

            # Lifting Machinery/gear Safety Requirements
            (25, 'Lifting Machinery/gear Safety Requirements',
             'Plant machinery used in stacking/storage area is inspected daily and operators have valid licences.'),

            # Storage of Chemicals/Hazardous/Flammable Substance
            (26, 'Storage of Chemicals/Hazardous/Flammable Substance',
             'Sufficient and intrinsically safe illumination provided inside the storage area.'),
            (27, 'Storage of Chemicals/Hazardous/Flammable Substance',
             'Adequate cool ventilation provided to control storeroom temperature and prevent build-up of flammable vapours.'),
            (28, 'Storage of Chemicals/Hazardous/Flammable Substance',
             'MSDS / Alphabetic list of all chemicals available and updated at store.'),
            (29, 'Storage of Chemicals/Hazardous/Flammable Substance',
             'Incompatible chemicals separated according to MSDS or company specifications.'),
            (30, 'Storage of Chemicals/Hazardous/Flammable Substance',
             'Highly Flammable substances to be stored in a safe location and away from ignition sources.'),
        ]

        InspectionLine = self.env['storage.inspection.line']
        for item_no, category, description in default_items:
            InspectionLine.create({
                'inspection_id': self.id,
                'item_no': item_no,
                'category': category,
                'description': description,
            })


class StackingInspectionLine(models.Model):
    _name = 'storage.inspection.line'
    _description = 'Stacking Inspection Line'
    _order = 'item_no'

    inspection_id = fields.Many2one('storage.inspections', string='Inspection', required=True, ondelete='cascade')
    item_no = fields.Integer(string='No.', required=True)
    category = fields.Char(string='Category', required=True)
    description = fields.Text(string='Item Description & Reference', required=True)

    # Compliance Status - Only one can be True at a time
    yes = fields.Boolean(string='Yes', default=False)
    no = fields.Boolean(string='No', default=False)
    na = fields.Boolean(string='N/A', default=False)

    observation = fields.Text(string='Observation & Recommendation')
    due_date = fields.Date(string='Due Date')
    responsible_person = fields.Char(string='Responsible Person')
    closed_out = fields.Boolean(string='Closed Out (Y/N)', default=False)

    @api.onchange('yes')
    def _onchange_yes(self):
        """When Yes is selected, clear other options"""
        if self.yes:
            self.no = False
            self.na = False

    @api.onchange('no')
    def _onchange_no(self):
        """When No is selected, clear other options"""
        if self.no:
            self.yes = False
            self.na = False

    @api.onchange('na')
    def _onchange_na(self):
        """When N/A is selected, clear other options"""
        if self.na:
            self.yes = False
            self.no = False

    @api.constrains('yes', 'no', 'na')
    def _check_compliance_status(self):
        """Ensure only one compliance status is selected"""
        for record in self:
            selected_count = sum([record.yes, record.no, record.na])
            if selected_count > 1:
                raise models.ValidationError("Please select only one compliance status (Yes, No, or N/A).")