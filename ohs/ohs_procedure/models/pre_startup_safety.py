from odoo import models, fields, api


class PreStartupSafety(models.Model):
    _name = 'pre.startup.safety'
    _description = 'Pre-Startup Safety Review Checklist'

    operating_area = fields.Char(string="Operating Area")
    department = fields.Char(string="Department")
    project_name = fields.Char(string="Project Name")
    contractor_name = fields.Char(string="Contractor Name")
    project_type = fields.Char(string="Project Type")
    contract_no = fields.Char(string="Contract No.")

    # Header Information
    review_number = fields.Char(string="Pre-Startup Safety Review Number")
    review_date = fields.Date(string="Review Date", default=fields.Date.today)
    department_area = fields.Char(string="Department / Area")
    plant_process_equipment = fields.Char(string="Plant / Process / Equipment")
    moc_number = fields.Char(string="MOC Number")

    # Signatures Section
    dept_manager_name = fields.Char(string="Department Manager Name")
    dept_manager_signature = fields.Binary(string="Department Manager Signature")
    dept_manager_date = fields.Date(string="Department Manager Date")

    tech_services_name = fields.Char(string="Technical Services Name")
    tech_services_signature = fields.Binary(string="Technical Services Signature")
    tech_services_date = fields.Date(string="Technical Services Date")

    asset_mgmt_name = fields.Char(string="Asset Management Name")
    asset_mgmt_signature = fields.Binary(string="Asset Management Signature")
    asset_mgmt_date = fields.Date(string="Asset Management Date")

    health_safety_name = fields.Char(string="Health & Safety Name")
    health_safety_signature = fields.Binary(string="Health & Safety Signature")
    health_safety_date = fields.Date(string="Health & Safety Date")

    environmental_name = fields.Char(string="Environmental Name")
    environmental_signature = fields.Binary(string="Environmental Signature")
    environmental_date = fields.Date(string="Environmental Date")

    project_mgr_name = fields.Char(string="Project Manager Name")
    project_mgr_signature = fields.Binary(string="Project Manager Signature")
    project_mgr_date = fields.Date(string="Project Manager Date")

    # Constraining Action Items
    constraining_line_ids = fields.One2many(
        'pre.startup.constraining.line', 'checklist_id', string="Constraining Action Items")

    # Final Approval
    final_dept_manager_name = fields.Char(string="Final Department Manager Name")
    final_dept_manager_signature = fields.Binary(string="Final Department Manager Signature")
    final_dept_manager_date = fields.Date(string="Final Department Manager Date")

    # Non-Constraining Action Items
    non_constraining_line_ids = fields.One2many(
        'pre.startup.non.constraining.line', 'checklist_id', string="Non-Constraining Action Items")

    # Checklist Items
    checklist_line_ids = fields.One2many(
        'pre.startup.checklist.line', 'checklist_id', string="Checklist Items")

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        record = super(PreStartupSafety, self).create(vals)
        record._create_default_checklist_items()
        return record

    def _create_default_checklist_items(self):
        default_items = [
            # 1.1 MACHINERY / EQUIPMENT SAFETY
            ('1.1', 'MACHINERY / EQUIPMENT SAFETY', ''),
            ('1.1.1',
             'Has the machinery/equipment been installed so that it will be stable and secure during operation?', ''),
            ('1.1.2',
             'Has all access to dangerous moving parts or danger zones created by the equipment been prevented by the provision of the correct guards, interlocks, and/or barriers?',
             ''),
            ('1.1.3',
             'Have the correct safety measures been taken to prevent any risk from ejection of material, failure of parts and their ejection, overheating, or fire?',
             ''),
            ('1.1.4',
             'Has safe access been provided to the equipment for normal operations, adjustments, service, calibration, maintenance, or repair?',
             ''),
            ('1.1.5',
             'Is the equipment provided with the properly identified START/STOP and EMERGENCY controls that are positioned for safe operation without hesitation, loss of time, and without ambiguity?',
             ''),
            ('1.1.6',
             'Is the equipment provided with a clearly identified means to securely isolate it from ALL energy sources?',
             ''),
            ('1.1.7', 'Are points of isolation clearly marked/labeled and readily accessible?', ''),
            ('1.1.8', 'Is the interior of all guard\'s orange?', ''),

            # 1.2 ERGONOMICS
            ('1.2', 'ERGONOMICS', ''),
            ('1.2.1',
             'Have the workstations or equipment been constructed so that the need for stooping, bending, stretching, over-reaching, and working over-head during operation has been eliminated or minimized?',
             ''),
            ('1.2.2',
             'Has the need to lift, carry, push, or pull heavy loads or parts been eliminated to the extent possible?',
             ''),
            ('1.2.3',
             'Are all displays, screens, dials and START/STOP/ EMERGENCY buttons positioned so that they are readily visible and accessible by the operating personnel?',
             ''),
            ('1.2.4',
             'Have displays and screens been positioned so that interference from glare is reduced to a minimum?', ''),
            ('1.2.5',
             'Have workstations been designed and equipped so that the operator can adopt a comfortable position?', ''),
            ('1.2.6', 'Does the operation of this equipment increase the risk of upper limb disorders?', ''),

            # 1.3 OCCUPATIONAL HEALTH
            ('1.3', 'OCCUPATIONAL HEALTH', ''),
            ('1.3.1',
             'Has adequate local ventilation been installed, tested, balanced, and entered on an inspection schedule?',
             ''),
            ('1.3.2', 'Has a noise survey been considered and a noise compliance plan prepared, if required?', ''),
            ('1.3.3', 'Has all insulation been identified?', ''),
            ('1.3.4',
             'Have all pipe work, tanks, and equipment containing hazardous materials been adequately labeled?', ''),

            # 2.1 PROCESS TECHNOLOGY
            ('2.1', 'PROCESS TECHNOLOGY', ''),
            ('2.1.1', 'Are up-to-date Material Safety Data Sheets available?', ''),
            ('2.1.2',
             'Do relief devices vent to safe locations and is containment provided for liquids and solids released from pressure relief devices?',
             ''),
            ('2.1.3',
             'Are there isolation valves that, if closed, will inhibit the operation of pressure relief devices? If yes, does an operations control plan exist to insure that relief valve operation is not inhibited?',
             ''),

            # 2.3 PROCESS HAZARDS ANALYSIS
            ('2.3', 'PROCESS HAZARDS ANALYSIS', ''),
            ('2.3.1', 'Has a project risk assessment / PHA been completed and documented?', ''),
            ('2.3.2', 'Has a HAZOP been completed and documented?', ''),
            ('2.3.3',
             'Have all recommended actions deemed necessary by the risk assessment / PHA / HAZOP team for start-up been completed?',
             ''),

            # 2.4 QUALITY ASSURANCE
            ('2.4', 'QUALITY ASSURANCE', ''),
            ('2.4.1',
             'Based on a field check as part of this PSSR, does the construction meet the design specifications and match the engineering drawings?',
             ''),

            # 2.5 INTERLOCKS AND ALARMS
            ('2.5', 'INTERLOCKS AND ALARMS', ''),
            ('2.5.1',
             'Did the loop testing confirm that the alarm/interlock action proved, under all conceivable failure conditions, to be fail-safe?',
             ''),
            ('2.5.2', 'Are alarm volumes sufficient for the expected operating noise environment?', ''),

            # 3.0 TRAINING AND PERFORMANCE
            ('3.0', 'TRAINING AND PERFORMANCE', ''),
            ('3.1',
             'Have ALL appropriate personnel (Operations, Maintenance, and Technical Services) received adequate and appropriate training on the equipment, job task, and operating procedures?',
             ''),
            ('3.2', 'Have all personnel who may interact with the location or facility been Oriented /familiarized?',
             ''),

            # 4.0 ENVIRONMENTAL
            ('4.0', 'ENVIRONMENTAL', ''),
            ('4.1',
             'Are all secondary containment facilities adequate, including the unloading areas for bulk liquid chemicals (110% of truck volume)?',
             ''),
            ('4.2', 'Are all material storage facilities adequate and appropriately labeled?', ''),
            ('4.3',
             'Are material unloading facilities adequate and constructed in accordance with corporate safety, health, and environmental standards?',
             ''),

            # 5.0 EMERGENCY RESPONSE
            ('5.0', 'EMERGENCY RESPONSE', ''),
            ('5.1', 'Are emergency escape routes, including ladders, adequate and clearly marked?', ''),
            ('5.2',
             'Is sufficient respiratory protective equipment such as escape sets or self-contained breathing apparatus (SCBA) available?',
             ''),
            ('5.3', 'Have assembly points been identified and marked?', ''),

            # 6.0 ELECTRICAL EQUIPMENT
            ('6.0', 'ELECTRICAL EQUIPMENT', ''),
            ('6.1',
             'Has the equipment been properly installed and constructed to corporate guidelines and local legislation, and does it meet any special installation requirements noted on the manufacturer\'s certificate?',
             ''),
            ('6.2', 'Is all arc flash, voltage identification, and hazard rating in place?', ''),
            ('6.3',
             'Are single-line drawings and PPE requirements readily available in motor control centers (MCCs), electrical control rooms (ECRs), and substations, as appropriate?',
             ''),
            ('6.4', 'Are MCCs labeled, secure, and ready for use?', ''),
            ('6.5',
             'Have any electrical circuits, made redundant by this installation, been properly de-energized and removed?',
             ''),
            ('6.6', 'Have MCC rooms been cleared of construction debris?', ''),
            ('6.7', 'Is access to electrical equipment for operation and maintenance clear and adequate?', ''),
            ('6.8', 'Have MCC rooms and electrical enclosures been made inaccessible to unauthorized personnel?', ''),

            # 7.0 GENERAL SAFETY
            ('7.0', 'GENERAL SAFETY', ''),
            ('7.1',
             'Has sufficient lighting been provided so that operation and maintenance activities can be carried out safely?',
             ''),
            ('7.2', 'Is lighting in approach and parking areas adequate?', ''),
            ('7.3', 'Is emergency lighting sufficient?', ''),
            ('7.4',
             'Have all hot / cold surfaces been adequately guarded to prevent burns? Are all cold surfaces adequately insulated to prevent condensation drips (slip hazards)?',
             ''),
            ('7.5', 'Are all instruments, equipment and piping adequately labeled?', ''),
            ('7.6', 'Is there any rusted and/or damaged equipment?', ''),
            ('7.8', 'Are swing gates or chains installed at the top of ladders and / or access platforms?', ''),
            ('7.9', 'Are there any gaps between platforms and equipment that could create a foot hazard?', ''),
            ('7.10', 'Is equipment and platform access adequate?', ''),
            ('7.11',
             'Do safety shower / eye wash stations create a hazard to personnel (slips), potential for contamination of product (entry to equipment) or ingress to electrical equipment?',
             ''),
            ('7.12', 'Are safety shower and eye wash facilities provided, adequately marked and readily accessible?',
             ''),
            ('7.13', 'Are all pipelines color coded and labeled?', ''),
            ('7.14',
             'Are all electrical switches, disconnects, MCCs, control panels, cables, etc. labeled and demarcated?',
             ''),
            ('7.15',
             'Is all the equipment color coded and clearly labeled? Where required, are the materials and hazards included on the labeling?',
             ''),
            ('7.16', 'Are wall penetrations adequately sealed?', ''),
            ('7.17', 'Are electrical conduits sealed in accordance with code requirements?', ''),
            ('7.18', 'Are fire extinguishers installed properly?', ''),
            ('7.19', 'Has the required signage been posted?', ''),
            ('7.20', 'Are emergency stops provided where there is a potential for entrapment or exposure?', ''),
            ('7.21', 'Has all scaffolding and construction equipment been removed? Is housekeeping acceptable?', ''),
            ('7.22', 'Is all required equipment guarding installed and does it meet regulatory standards?', ''),
            ('7.23',
             'Does all the applicable equipment have the required CE marking displayed? Does all the applicable equipment have the required UL or equivalent listing / labeling?',
             ''),
            ('7.24',
             'Have noise-monitoring evaluations been completed? Have signs been posted where noise levels excess 85dB? Are ear-plugs available near areas exceeding 85 dB?',
             ''),
            ('7.25',
             'Have bump hazards, trip hazards and sharp edges been properly identified, adequately marked or removed?',
             ''),
            ('7.26', 'Have proper guarding, handrails and barriers been provided to prevent falls?', ''),
            ('7.27',
             'Have all overhead fixtures (e.g., pipe-hangers, pipe sleeves, pipe sleeve covers, valve handles, floor opening covers, etc.) which could fall or be dislodged been properly secured?',
             ''),
            ('7.28',
             'Are fire protection facilities adequate (e.g., fire extinguishers, fire walls, sprinkler systems, etc.)?',
             ''),
            ('7.29',
             'Are all overhead cranes and other lifting equipment tested, certified, labeled and safely accessible?',
             ''),
            ('7.30', 'Does the equipment comply with the appropriate flameproof or explosion proof category?', ''),
            ('7.33',
             'Has the equipment been numbered and entered into the appropriate log books, registers, checklists, etc.?',
             ''),
            ('7.34', 'Is the maintenance system updated with new plant, equipment requirements (EOM available)?', ''),
            ('7.35', 'Are safety or critical valves etc. correctly set and identified?', ''),
            ('7.36', 'Have confined spaces been identified, labeled and enter into a register?', ''),
            ('7.37', 'Has the correct protective equipment been provided?', ''),
            ('7.38', 'Are adequate warning notices, symbolic signs displayed?', ''),
        ]

        for item in default_items:
            self.env['pre.startup.checklist.line'].create({
                'checklist_id': self.id,
                'pssr_item_no': item[0],
                'category_item': item[1],
                'comments': item[2],
            })

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_pre_startup_safety').report_action(self)


class PreStartupConstrainingLine(models.Model):
    _name = 'pre.startup.constraining.line'
    _description = 'Pre-Startup Constraining Action Items'

    checklist_id = fields.Many2one('pre.startup.safety', string="Checklist")
    item_no = fields.Char(string="Checklist Item No.")
    details = fields.Text(string="Details")
    responsibility = fields.Char(string="Responsibility")
    completion_date = fields.Date(string="Completion Date")


class PreStartupNonConstrainingLine(models.Model):
    _name = 'pre.startup.non.constraining.line'
    _description = 'Pre-Startup Non-Constraining Action Items'

    checklist_id = fields.Many2one('pre.startup.safety', string="Checklist")
    item_no = fields.Char(string="Checklist Item No.")
    details = fields.Text(string="Details")
    responsibility = fields.Char(string="Responsibility")
    completion_date = fields.Date(string="Completion Date")


class PreStartupChecklistLine(models.Model):
    _name = 'pre.startup.checklist.line'
    _description = 'Pre-Startup Checklist Items'

    checklist_id = fields.Many2one('pre.startup.safety', string="Checklist")
    pssr_item_no = fields.Char(string="PSSR Item No.")
    category_item = fields.Text(string="Category / Item to Assess")
    response = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO'),
        ('na', 'N/A')
    ], string="Response")
    comments = fields.Text(string="Comments")