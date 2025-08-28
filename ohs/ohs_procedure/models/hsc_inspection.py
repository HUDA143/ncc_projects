# models/hsc_inspection.py
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class HSCInspection(models.Model):
    _name = 'hsc.inspection'
    _description = 'Hazardous Substance Control Inspection'
    _rec_name = 'project_name'

    # Header Information
    project_name = fields.Char('Project Name', required=True)
    project_type = fields.Char('Project Type')
    contractor_names = fields.Text('Contractor Names')
    contract_no = fields.Char('Contract No.')

    manager = fields.Char('Manager')
    coordinator = fields.Char('Coordinator')
    designation = fields.Char('Designation')
    area_inspected = fields.Char('Area Inspected')

    inspector_name = fields.Char('Inspector Name')
    designation_inspector = fields.Char('Designation (Inspector)')
    date_of_inspection = fields.Date('Date of Inspection')
    re_inspection_date = fields.Date('Re-inspection Date')

    # Inspection Items
    inspection_line_ids = fields.One2many('hsc.inspection.line', 'inspection_id', 'Inspection Items')

    # Signatures and Dates
    hsc_coordinator_signature = fields.Char('HSC Coordinator Signature')
    inspector_signature = fields.Char('Inspector Signature')
    manager_signature = fields.Char('Manager Signature')

    coordinator_date = fields.Date('Coordinator Date')
    inspector_date = fields.Date('Inspector Date')
    manager_date = fields.Date('Manager Date')
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        # Create the inspection record
        inspection = super(HSCInspection, self).create(vals)

        # Automatically create default inspection items
        self.env['hsc.inspection.line'].create_default_items(inspection.id)

        return inspection

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_hsc_inspection').report_action(self)

    def action_create_default_items(self):
        """Button action to create default inspection items"""
        self.ensure_one()
        if self.inspection_line_ids:
            raise UserError(_("Inspection items already exist. Please delete existing items first."))

        self.env['hsc.inspection.line'].create_default_items(self.id)
        return {
            'type': 'ir.actions.client',
            'tag': 'reload',
        }


class HSCInspectionLine(models.Model):
    _name = 'hsc.inspection.line'
    _description = 'HSC Inspection Line'
    _order = 'sequence'

    inspection_id = fields.Many2one('hsc.inspection', 'Inspection', ondelete='cascade')
    sequence = fields.Integer('Sequence', default=1)
    section = fields.Char('Section')
    item_no = fields.Char('Item No.')
    areas_of_concern = fields.Text('Areas of Concern', required=True)
    yes = fields.Boolean('Yes')
    no = fields.Boolean('No')
    action_date = fields.Date('Action Date')

    @api.constrains('yes', 'no')
    def _check_yes_no_exclusive(self):
        """Ensure only one of Yes/No is selected"""
        for record in self:
            if record.yes and record.no:
                raise UserError(_("Cannot select both Yes and No for the same item"))

    @api.onchange('yes')
    def _onchange_yes(self):
        """Clear 'no' when 'yes' is selected"""
        if self.yes:
            self.no = False

    @api.onchange('no')
    def _onchange_no(self):
        """Clear 'yes' when 'no' is selected"""
        if self.no:
            self.yes = False

    @api.model
    def create_default_items(self, inspection_id):
        """Create default inspection items based on the form, fetching values from inspection"""
        inspection = self.env['hsc.inspection'].browse(inspection_id)

        if not inspection.exists():
            raise UserError(_("Inspection record not found!"))

        # Clear existing items if any
        existing_items = self.search([('inspection_id', '=', inspection_id)])
        if existing_items:
            existing_items.unlink()

        # Get values from inspection record to use in items
        project_name = inspection.project_name or "N/A"
        area_inspected = inspection.area_inspected or "N/A"
        date_of_inspection = inspection.date_of_inspection or fields.Date.today()
        operating_area = inspection.operating_area or "N/A"
        department = inspection.department or "N/A"

        default_items = [
            # Basic Safety Items (1-24)
            (1, None, f"The storeroom for {project_name} in {area_inspected} is properly labelled."),
            (2, None, f"The storeroom in {area_inspected} can be locked and access restricted."),
            (3, None, f"Fire resistant cabinets for flammable liquids are available in {area_inspected}."),
            (4, None, f"All chemical refrigerators in {department} are explosion proof and labelled 'No Food'."),
            (5, None, f"The shelving in {area_inspected} is secured to the wall or floor."),
            (6, None, f"The chemical shelving in {area_inspected} has raised edges to prevent accidents."),
            (7, None, f"Ventilation is adequate in {area_inspected} as of {date_of_inspection}."),
            (8, None, f"Chemicals in {area_inspected} are stored according to their chemical properties."),
            (9, None, f"Acids (greater than 6M) in {area_inspected} are stored in corrosion-resistant cabinets."),
            (10, None, f"Leak proof containers are available in {department} for transporting corrosive chemicals."),
            (11, None, f"An annually updated inventory of chemicals is available for {project_name}."),
            (12, None, f"MSDS sheets are available for every chemical in {area_inspected}."),
            (13, None, f"State Safety Manual and Chemical Hygiene plan are available in {department}."),
            (14, None,
             f"Peroxide-forming chemicals in {area_inspected} are marked with the date opened and tested for peroxides every 6 months or disposed of."),
            (15, None, f"Gas cylinders in {area_inspected} are firmly secured."),
            (16, None, f"Waste chemical and waste containers in {department} are capped and clearly labelled."),
            (17, None,
             f"All containers of chemicals in {area_inspected} are clearly labelled with the name of the chemical, appropriate hazard warning, and name of manufacturer."),
            (18, None,
             f"Reagent chemical labels in {department} contain the date mixed, name of chemical, and name of preparer."),
            (19, None, f"All containers in {area_inspected} are free of rust and corrosion."),
            (20, None, f"Explosion-proof lighting is installed in {area_inspected}."),
            (21, None,
             f"Grounding straps and bonding wires are available in {department} for spark-free transfer of flammable liquids and are in good condition."),
            (22, None, f"Containers in {area_inspected} are dated when received and opened."),
            (23, None, f"New containers in {department} are marked to show the full level."),
            (24, None, f"Glass containers in {area_inspected} are stored in a manner to prevent breakage."),
        ]

        # Add CHECK section items with dynamic values
        check_items = [
            (25, "CHECK", f"""Are Dangerous Goods used at {project_name} ({area_inspected})?
    Dangerous Goods used at the site may include explosives, flammable liquids such as petrol, kerosene, turps and flammable paints; corrosives such as hydrochloric acid; oxy acetylene welding sets and LPG. Make sure there is a Material Safety Data Sheet for each Dangerous Good in {department}. Get these from the supplier or manufacturer of the substance. Provide correct storage and handling instructions. Where required, ensure first aid procedures are suitable for Dangerous Goods on the site, including adequate eyewash. Make sure workers have been trained in the use of these substances."""),

            (26, "CHECK", f"""Are flammable and combustible liquids used at {project_name}?
    Store these liquids away from any ignition sources or heat in {area_inspected}, keep containers closed when not in use and ensure when the site is unattended, remove all combustible materials from areas where flammable liquids are stored, used or decanted. Transfer flammable liquids using anti-static equipment in {department}."""),

            (27, "CHECK", f"""Is LPG used at {project_name} ({area_inspected})?
    Keep LPG cylinders in an upright position at all times in {department}. Restrain them from falling and protect them from physical damage. Keep cylinder valves closed when not in use. Ensure LPG cylinders are never near any heat source and have adequate ventilation. Ensure LPG cylinders are never to be burned under any circumstance in freeze plant. Ensure valves and fittings are compatible and installed by a qualified person. Store cylinders in a well-ventilated area away from combustible materials. Provide security for cylinders when the workplace is unattended."""),

            (28, "CHECK", f"""Are welding sets used at {project_name}?
    Ensure welding equipment is compatible and a regulator set is provided where necessary in {area_inspected}. Provide personal protective equipment for welding in {department}."""),

            (29, "CHECK", f"""Are Hazardous Substances used at {project_name} ({area_inspected})?
    A warning such as "POISON", "DANGEROUS POISON" or "HAZARDOUS" on the label will identify a Hazardous Substance in {department}. Hazardous substances may include two-pack timber stains, paints and thinners, acids and alkalis, some disinfectants and paint strippers. Hazardous substances can also be Dangerous Goods."""),
        ]

        # Add Training section items with dynamic values
        training_items = [
            (30, "TRAINING AND INFORMATION", f"""Have you provided information and training for {project_name}?
    Provide Material Safety Data Sheets on all Hazardous Substances in {department}. Get these from the supplier or manufacturer. Check all containers are labelled when purchasing hazardous substances. Ensure information is available in a language workers can understand. Instruct and train workers on the safe use of substances in {area_inspected}."""),

            (31, "RISK ASSESSMENT", f"""Have you conducted a risk assessment for {project_name}?
    Determine if there is potential for harm associated with the use of the hazardous substance in {area_inspected}. Work out Material Safety Data Sheet for {department}."""),

            (32, "RECORD KEEPING", f"""Are records kept for {project_name}?
    Keep a register of Hazardous Substances and Material Safety Data Sheets for {department}. Record results of any health monitoring in {area_inspected}."""),
        ]

        # Add Flammable and Combustible Materials section with dynamic values
        flammable_items = [
            (33, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are combustible scraps, debris and waste materials (oily rags, etc.) in {area_inspected} stored in covered metal receptacles and removed from the workplace promptly?"),
            (34, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Is proper segregation practiced in {department} to minimize the risk of fire including spontaneous combustion?"),
            (35, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are approved containers and tanks used in {area_inspected} for the storage and handling of flammable and combustible liquids?"),
            (36, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are all connections on drums and combustible liquid piping in {department} vapour and liquid tight?"),
            (37, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are all flammable liquids in {area_inspected} kept in closed containers when not in use (e.g. parts cleaning tanks, etc.)?"),
            (38, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are bulk drums of flammable liquids in {department} grounded and bonded to containers during dispensing?"),
            (39, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Do storage rooms for flammable and combustible liquids in {area_inspected} have explosion-proof lights?"),
            (40, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Do storage rooms for flammable and combustible liquids in {department} have mechanical or gravity ventilation?"),
            (41, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Is liquefied petroleum gas stored, handled, and used in {area_inspected} in accordance with safe practices and standards?"),
            (42, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are 'NO SMOKING' signs posted on liquefied petroleum gas tanks in {department}?"),
            (43, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are liquefied petroleum storage tanks in {area_inspected} guarded to prevent damage from vehicles?"),
            (44, "FLAMMABLE AND COMBUSTIBLE MATERIALS",
             f"Are all solvent wastes and flammable liquids in {department} kept in fire-resistant, covered containers until they are removed from the worksite?"),
        ]

        # Combine all items
        all_items = default_items + check_items + training_items + flammable_items

        items_to_create = []
        for seq, section, description in all_items:
            items_to_create.append({
                'sequence': seq,
                'section': section,
                'item_no': str(seq),
                'areas_of_concern': description,
                'inspection_id': inspection.id,
                'yes': False,
                'no': False,
                'action_date': date_of_inspection,  # Set default action date to inspection date
            })

        # Create all items at once
        created_items = self.create(items_to_create)

        return {
            'created_count': len(created_items),
            'message': _('Successfully created %d inspection items') % len(created_items)
        }