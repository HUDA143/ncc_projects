from odoo import models, fields, api


class InvestigationReport(models.Model):
    _name = 'investigation.report'
    _description = 'Investigation Report'
    _rec_name = 'project_name'

    doc_ref = fields.Char(string='Doc. Ref.', default='NCCT&D.S.FRM.053')
    revision = fields.Char(string='Revision', default='00')
    ver_date = fields.Date(string='Version Date', default=fields.Date.context_today)
    effective_date = fields.Date(string='Effective Date', default=fields.Date.context_today)


    # Location Details
    project_name = fields.Char('Project Name')
    contract_no = fields.Char('Contract No')
    event_location = fields.Char('Event Location')
    region = fields.Char('Region')

    # Event Details
    occurrence_date = fields.Date('Occurrence Date')
    event_time = fields.Char('Event Time')
    incident_classification = fields.Text(string='Incident Classification')
    actual_severity = fields.Char(string='Actual Severity')
    worst_potential_severity = fields.Char(string='Worst Potential Severity (WPS)')
    treatment_registration = fields.Char(string='Treatment Registration')

    # Event Description
    event_description = fields.Text('Event Description (5W1H)')
    task_activity = fields.Text('Task/Activity at the Time of Incident')
    incident_location_desc = fields.Text('Incident Location Description')
    hospitalization = fields.Char('Hospitalization')
    hospital_name = fields.Char('Name Hospital/Clinic')
    lost_days = fields.Integer('No. of Lost Days')
    # vehicle
    manufacturer = fields.Char('Manufacturer')
    type_function = fields.Char('Type/Function')
    model = fields.Char('Model')
    registration_no = fields.Char('Registration #')
    plate_no = fields.Char('Plate #')
    ncc_fleet_no = fields.Char('NCC Fleet #')
    damage = fields.Text('Damage')
    body_parts_affected = fields.Text('Body Parts Affected')
    cost_sar = fields.Float('Cost (SAR)')
    # Required Report Attachment
    photos = fields.Boolean('Photos')
    sketches = fields.Boolean('Sketches')
    iqama = fields.Boolean('Iqama')
    id_license = fields.Boolean('ID/License')
    medical_reports = fields.Boolean('Medical Reports')
    police_reports = fields.Boolean('Police Reports')
    insurance = fields.Boolean('Insurance')
    event_location_attach = fields.Boolean('Event Location')
    witness_statement = fields.Boolean('Witness Statement')
    hse_lessons_learned = fields.Boolean('HSE Lessons Learned')
    action_implementation = fields.Boolean('Action Implementation')
    others_attach = fields.Boolean('Others')
    # Environmental Condition/Influence during the Incident
    light_illumination = fields.Text('Light/Illumination')
    weather_condition = fields.Text('Weather Condition')
    ground_condition = fields.Text('Ground Condition')
    others = fields.Text('Others Please Specify')
    # incident analysis
    injured_body_parts = fields.Text('Injured Body Parts')
    immediate_causes = fields.Text('Immediate Cause(s)')
    contributory_causes = fields.Text('Contributory Cause(s)')
    lesson_learnt = fields.Text('Lesson Learnt/Potential Improvement (Root Cause)')
    other = fields.Text('Others')
    parts = fields.Char('Left, Right, Front or Back Body Parts')


    hse_ho_review = fields.Text("HSE HO Review")
    review_name = fields.Char("Reviewer Name")
    review_signature = fields.Binary("Reviewer Signature")  # Or use Binary for image
    review_date = fields.Date("Review Date")

    # Comments after review
    completion_comments = fields.Text("Completion Comments")
    project_management = fields.Text("Project Management Comments")
    project_hse_lead = fields.Text("Project HSE Lead Comments")
    regional_manager_operation = fields.Text("Regional Manager - Operation Comments")
    regional_hse = fields.Text("Regional HSE Comments")

    # Senior Management Approval
    senior_management_name = fields.Char("Senior Management Name")
    senior_management_signature = fields.Char("Senior Management Signature")
    senior_management_date = fields.Date("Approval Date")
    # employee details
    name = fields.Char('Name')
    designation = fields.Char('Designation')
    badge_no = fields.Char('Badge No')
    company_joining_date = fields.Date('Company Joining Date')
    safety_induction_date = fields.Date('Safety Induction Date')
    nationality = fields.Char('Nationality')
    project_joining_date = fields.Date('Project Joining Date')
    last_pre_task_briefing = fields.Date('Last Pre-Task Briefing/TBT Attended')
    shift_pattern = fields.Char('Shift Pattern')
    other_trainings = fields.Text('Any Other Trainings')
    hours_worked_day = fields.Float('Hours worked/Day')
    last_medical_check = fields.Date('Last Medical Check')
    ill_health = fields.Text('Ill-Health')
    line_manager_name = fields.Char('Line Manager/Supervisor Name')
    line_manager_badge = fields.Char('Line Manager Badge No.')
    consequence_matrix = fields.Char('Consequence Matrix')
    ncn_date = fields.Date('NCN Date')
    deviations = fields.Text('Deviations')


    # One2many fields
    machinery_ids = fields.One2many('investigation.machinery', 'report_id', 'Machineries/Special Tools')
    witness_ids = fields.One2many('investigation.witness', 'report_id', 'Witnesses')

    recommendation_ids = fields.One2many('investigation.recommendation', 'report_id',
                                         'Recommendations/Corrective Actions')

    people_factor_ids = fields.One2many('investigation.people.factor', 'report_id', 'People Factors')
    process_factor_ids = fields.One2many('investigation.process.factor', 'report_id', 'Process Factors')
    equipment_factor_ids = fields.One2many('investigation.equipment.factor', 'report_id', 'Equipment Factors')
    material_factor_ids = fields.One2many('investigation.material.factor', 'report_id', 'Material Factors')
    workplace_factor_ids = fields.One2many('investigation.workplace.factor', 'report_id',
                                           'Workplace/Infrastructure Factors')
    economic_factor_ids = fields.One2many('investigation.economic.factor', 'report_id', 'Economic Factors')


    investigation_team_ids = fields.One2many('investigation.team', 'report_id', 'Investigation Team')



class InvestigationMachinery(models.Model):
    _name = 'investigation.machinery'
    _description = 'Investigation Machinery'

    report_id = fields.Many2one('investigation.report', 'Report')
    description = fields.Char('Description')
    function = fields.Char('Function')
    damage_percentage = fields.Float('Damage %')
    cost = fields.Monetary(string='Cost', currency_field='currency_id')
    remarks = fields.Text('Remarks')
    currency_id = fields.Many2one('res.currency', string='Currency',
                                  default=lambda self: self.env.company.currency_id)


class InvestigationWitness(models.Model):
    _name = 'investigation.witness'
    _description = 'Investigation Witness'

    report_id = fields.Many2one('investigation.report', 'Report')
    name = fields.Char('Name')
    designation = fields.Char('Designation')
    badge_no = fields.Char('Badge No.')
    contact_no = fields.Char('Contact No.')


class InvestigationEmployee(models.Model):
    _name = 'investigation.employee'
    _description = 'Investigation Employee'



class InvestigationPeopleFactor(models.Model):
    _name = 'investigation.people.factor'
    _description = 'Investigation People Factor'

    report_id = fields.Many2one('investigation.report', 'Report')
    factor = fields.Text('People Factor')
    wps = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], 'WPS')
    why = fields.Text('Why')


class InvestigationProcessFactor(models.Model):
    _name = 'investigation.process.factor'
    _description = 'Investigation Process Factor'

    report_id = fields.Many2one('investigation.report', 'Report')
    factor = fields.Text('Process Factor')
    wps = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], 'WPS')
    why = fields.Text('Why')


class InvestigationEquipmentFactor(models.Model):
    _name = 'investigation.equipment.factor'
    _description = 'Investigation Equipment Factor'

    report_id = fields.Many2one('investigation.report', 'Report')
    factor = fields.Text('Equipment Factor')
    wps = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], 'WPS')
    why = fields.Text('Why')


class InvestigationMaterialFactor(models.Model):
    _name = 'investigation.material.factor'
    _description = 'Investigation Material Factor'

    report_id = fields.Many2one('investigation.report', 'Report')
    factor = fields.Text('Material Factor')
    wps = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], 'WPS')
    why = fields.Text('Why')


class InvestigationWorkplaceFactor(models.Model):
    _name = 'investigation.workplace.factor'
    _description = 'Investigation Workplace Factor'

    report_id = fields.Many2one('investigation.report', 'Report')
    factor = fields.Text('Workplace/Infrastructure Factor')
    wps = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], 'WPS')
    why = fields.Text('Why')


class InvestigationEconomicFactor(models.Model):
    _name = 'investigation.economic.factor'
    _description = 'Investigation Economic Factor'

    report_id = fields.Many2one('investigation.report', 'Report')
    factor = fields.Text('Economic Factor')
    wps = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], 'WPS')
    why = fields.Text('Why')


class InvestigationRecommendation(models.Model):
    _name = 'investigation.recommendation'
    _description = 'Investigation Recommendation'

    report_id = fields.Many2one('investigation.report', 'Report')
    proposed_action = fields.Text('Proposed Action')
    action_influence = fields.Selection([
        ('high', 'High'),
        ('medium', 'Medium'),
        ('low', 'Low')
    ], 'Action Influence')
    control_type = fields.Char(string='Control Type (Controls Hierarchy)')
    responsible_person = fields.Char('Responsible Person')
    target_date = fields.Date('Target Date')
    closure_date = fields.Date('Action Implementation/Closure Date')


class InvestigationTeam(models.Model):
    _name = 'investigation.team'
    _description = 'Investigation Team'

    report_id = fields.Many2one('investigation.report', 'Report')
    name = fields.Char('Name')
    designation = fields.Char('Designation')
    badge_no = fields.Char('Badge No.')
    contact_no = fields.Char('Contact No.')
    signature = fields.Binary('Signature')
    date = fields.Date('Date')




class InvestigationComment(models.Model):
    _name = 'investigation.comment'
    _description = 'Investigation Comment'

class InvestigationCompletion(models.Model):
    _name = 'investigation.completion'
    _description = 'Investigation Completion'


class InvestigationEventDetails(models.Model):
    _name = 'investigation.event.details'
    _description = 'Investigation Event Details'


class InvestigationEnvironment(models.Model):
    _name = 'investigation.environment'
    _description = 'Investigation Environment'

class InvestigationIncidentAnalysis(models.Model):
    _name = 'investigation.incident.analysis'
    _description = 'Investigation Incident Analysis'

class InvestigationVehicle(models.Model):
    _name = 'investigation.vehicle'
    _description = 'Investigation Vehicle'

class InvestigationReportAttachment(models.Model):
    _name = 'investigation.report.attachment'
    _description = 'Investigation Report Attachment'


