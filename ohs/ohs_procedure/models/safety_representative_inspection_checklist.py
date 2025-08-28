from datetime import datetime

from odoo import models, fields, api


class SafetyInspection(models.Model):
    _name = 'safety.inspection'
    _description = 'Construction Safety Inspection'
    _order = 'inspection_date desc'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)

    # 1. Site (Porta Cabin) Checklist Items
    site_safety_officer = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Safety Officer/Safety Representative', default='check')
    site_project_organogram = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Project Management Organogram', default='check')
    site_first_aid = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='First Aid Facilities/Boxes Accessible', default='na')
    site_safety_plan = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Approved Project Safety Plan', default='check')
    site_health_program = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Copy of Company Health & Safety Program', default='check')
    site_notice_board = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Safety Notice Board', default='check')
    site_emergency_numbers = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Emergency Phone Numbers Posted', default='check')
    site_training_records = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Training Records', default='check')
    site_fire_extinguishers = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Fire Extinguishers', default='check')
    site_evacuation_plan = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Evacuation Plan', default='check')

    # 2. Facility Security and Public Safety
    facility_perimeter_fence = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Site Perimeter Fence', default='check')
    facility_warning_signs = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Warning Signs (PPE, No Trespassing, etc.)', default='check')
    facility_access_control = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Access Control / Employees & Vehicles/ID Cards', default='check')
    facility_travel_ways = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Travel/Access ways', default='check')
    facility_lighting = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Adequate Lighting for Site and Public', default='check')
    facility_detours = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Necessary Detours, Canopies, Sidewalks', default='check')
    facility_traffic_control = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Traffic Control Plan', default='check')
    facility_excavations = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Excavations/Holes - protected', default='check')
    facility_guardrails = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Guardrails > 6 feet high', default='check')
    facility_visitor_controls = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Visitor Controls', default='check')

    # 3. PPE
    ppe_hard_hats = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Hard Hats AT ALL TIMES', default='check')
    ppe_safety_glasses = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Safety Glasses', default='check')
    ppe_hand_protection = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Hand Protection', default='check')
    ppe_foot_protection = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Foot Protection', default='check')
    ppe_hearing_protection = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Hearing Protection', default='check')
    ppe_coveralls = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Protective Coveralls/Aprons', default='check')
    ppe_visibility_vests = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Visibility Vests', default='check')
    ppe_life_jackets = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Approved Life Jackets', default='na')

    # 4. Housekeeping
    housekeeping_exits = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Exits and Access ways', default='check')
    housekeeping_trash_receptacles = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Trash Receptacles', default='check')
    housekeeping_materials_storage = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Materials Stacking and Storage', default='check')
    housekeeping_projecting_nails = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Projecting Nails', default='check')
    housekeeping_trash_piles = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Trash Piles', default='check')
    housekeeping_trash_chutes = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Enclosed Trash Chutes', default='na')
    housekeeping_toilet_facilities = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Toilet /Rest Facilities', default='check')
    housekeeping_contractor_responsibilities = fields.Selection([
        ('check', '✔'), ('x', 'X'), ('na', 'NA')
    ], string='Contractors Responsibilities', default='check')

    # Corrective Actions
    corrective_action_ids = fields.One2many('safety.inspection.corrective.action', 'inspection_id',
                                            string='Corrective Actions')
    observation_ids = fields.One2many('safety.inspection.observation', 'inspection_id',
                                            string='observation Actions')

    # Approvals
    prepared_by = fields.Char(string='Prepared By')
    prepared_date = fields.Date(string='Prepared Date')
    prepared_designation = fields.Char(string='Prepared Designation', default='Safety Officer/Engr.')

    verified_by = fields.Char(string='Verified By')
    verified_date = fields.Date(string='Verified Date')
    verified_designation = fields.Char(string='Verified Designation', default='SEC Safety Consultant')

    approved_by = fields.Char(string='Approved By')
    approved_date = fields.Date(string='Approved Date')
    approved_designation = fields.Char(string='Approved Designation', default='Site/Construction Manager')

    # Additional sections can be added here following the same pattern...

    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_safety_inspection_report').report_action(self)


class SafetyInspectionCorrectiveAction(models.Model):
    _name = 'safety.inspection.corrective.action'
    _description = 'Safety Inspection Corrective Action'
    _order = 'sequence'

    inspection_id = fields.Many2one('safety.inspection', string='Inspection', required=True, ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=1)
    corrective_action = fields.Text(string='Corrective Action', required=True)
    action_by = fields.Char(string='Action By')
    closeout_date = fields.Date(string='Closeout Date')


class SafetyInspectionObservation(models.Model):
    _name = 'safety.inspection.observation'
    _description = 'Safety Inspection Observation'
    _order = 'sequence'

    inspection_id = fields.Many2one('safety.inspection', string='Inspection', required=True, ondelete='cascade')
    sequence = fields.Integer(string='Sequence', default=1)
    safety_observation = fields.Text(string='Safety Observation')
    action_taken = fields.Text(string='Action Taken')
    before_photo = fields.Binary(string='Before Photo')
    after_photo = fields.Binary(string='After Photo')
    inspection_report_date = fields.Date(string='Inspection Report Date')
    inspected_by = fields.Char(string='Inspected By')
    correction_report_date = fields.Date(string='Correction Report Date')
    corrected_by = fields.Char(string='Corrected By')