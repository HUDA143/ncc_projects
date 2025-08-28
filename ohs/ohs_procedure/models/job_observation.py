from odoo import models, fields, api,_
from datetime import datetime


class JobObservation(models.Model):
    _name = 'job.observation'
    _description = 'Planned Job Observation Report'
    _order = 'date desc'

    # Header Information
    name = fields.Char(string='Reference', required=True, copy=False, readonly=True,
                       default=lambda self: _('New'))

    @api.model
    def create(self, vals):
        if vals.get('name', _('New')) == _('New'):
            vals['name'] = self.env['ir.sequence'].next_by_code('job.observation') or _('New')
        return super(JobObservation, self).create(vals)

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspector_name = fields.Char(string='Inspector Name', required=True)

    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    # Job Details
    job_task = fields.Text(string='Job/Task')
    date = fields.Date(string='Date', default=fields.Date.context_today)
    time = fields.Float(string='Time', help='Time in hours (24-hour format)')
    observer_name = fields.Char(string='Observer Name')
    observed_person = fields.Char(string='Observed Person')

    # Reason for Observation
    reason_observation = fields.Selection([
        ('1', 'New Worker'),
        ('2', 'Good Performer'),
        ('3', 'Poor Performer'),
        ('4', 'Worker with Known Ability Problem'),
        ('5', 'Risk Takers'),
        ('6', 'Routine Observation'),
        ('7', 'Accident/Incident (Injury)'),
        ('8', 'Incident (Damage)')
    ], string='Reason for Observation')

    # Evaluation Criteria
    safe_steps = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                  string='Safe and Logical Steps Followed')
    safe_steps_comment = fields.Text(string='Safe Steps Comment')

    risk_assessment = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                       string='Risk Assessment and JSP Conducted/Attended')
    risk_assessment_comment = fields.Text(string='Risk Assessment Comment')

    work_permit = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                   string='Work Permit and/or LOTO Applied')
    work_permit_comment = fields.Text(string='Work Permit Comment')

    correct_tools = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                     string='Used Correct Tools')
    correct_tools_comment = fields.Text(string='Correct Tools Comment')

    correct_ppe = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                   string='Used Correct P.P.E.')
    correct_ppe_comment = fields.Text(string='Correct PPE Comment')

    workplace_safe = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                      string='Workplace Safe')
    workplace_safe_comment = fields.Text(string='Workplace Safe Comment')

    considered_workers = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                          string='Considered Other Workers in Area')
    considered_workers_comment = fields.Text(string='Considered Workers Comment')

    work_orderly = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                    string='Work Orderly and Clean Up')
    work_orderly_comment = fields.Text(string='Work Orderly Comment')

    hazards_recognized = fields.Selection([('yes', 'Yes'), ('no', 'No'), ('na', 'N/A')],
                                          string='Hazards Recognized and Corrected')
    hazards_recognized_comment = fields.Text(string='Hazards Recognized Comment')

    # Comments and Findings
    comments_findings = fields.Text(string='Comments and Findings')

    # Recommendations
    recommendation_ids = fields.One2many('job.observation.recommendation', 'observation_id',
                                         string='Recommendations')

    # Review with Employee
    reviewed_with_employee = fields.Text(string='Reviewed with Employee')
    signature_observer = fields.Binary(string='Observer Signature')
    signature_employee = fields.Binary(string='Employee Signature')

    # Root Cause Analysis
    root_cause_ids = fields.One2many('job.observation.root.cause', 'observation_id',
                                     string='Root Causes')

    # Compilation Details
    compiled_by = fields.Char(string='Compiled By')
    compilation_date = fields.Date(string='Compilation Date')
    compilation_signature = fields.Char(string='Compilation Signature')
    manager_name = fields.Char(string='Manager Name')
    date_approved = fields.Date(string='Date Approved')
    manager_signature = fields.Binary(string='Manager Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], string='State', default='draft')

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.job_observation_report').report_action(self)

class JobObservationRecommendation(models.Model):
    _name = 'job.observation.recommendation'
    _description = 'Job Observation Recommendation'

    observation_id = fields.Many2one('job.observation', string='Observation', ondelete='cascade')

    recommendation_type = fields.Selection([
        ('1', 'Write New JSP'),
        ('2', 'Modify Existing JSP/PTW'),
        ('3', 'Modify or Update Risk Assessment'),
        ('4', 'Repair Equipment'),
        ('5', 'Rearrange Equipment/Workplace'),
        ('6', 'Introduce New or Modify OHS Rule'),
        ('7', 'Retrain Worker'),
        ('8', 'Do Ergonomic Study'),
        ('9', 'Other')
    ], string='Recommendation Type')

    other_description = fields.Text(string='Other Description')
    required = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Required')
    person_responsible = fields.Char(string='Person Responsible')
    signature = fields.Binary(string='Signature')
    date = fields.Date(string='Date')


class JobObservationRootCause(models.Model):
    _name = 'job.observation.root.cause'
    _description = 'Job Observation Root Cause'

    observation_id = fields.Many2one('job.observation', string='Observation', ondelete='cascade')

    cause_type = fields.Selection([
        ('inadequate_capability', 'Inadequate Capability'),
        ('lack_knowledge', 'Lack of Knowledge (Competency)'),
        ('stress', 'Stress – Physical or Mental'),
        ('improper_motivation', 'Improper Motivation/Behaviour'),
        ('inadequate_supervision', 'Inadequate Supervision/Leadership'),
        ('inadequate_engineering', 'Inadequate Engineering/Equipment/Safety Devices'),
        ('inadequate_purchasing', 'Inadequate Purchasing'),
        ('inadequate_maintenance', 'Inadequate Maintenance'),
        ('inadequate_tools', 'Inadequate Tools and Other Equipment'),
        ('inadequate_standards', 'Inadequate Work Standards'),
        ('abuse_misuse', 'Abuse or Misuse'),
        ('inadequate_ergonomic', 'Inadequate Ergonomic Design')
    ], string='Root Cause Type')

    selected = fields.Boolean(string='Selected', default=False)
    description = fields.Text(string='Description')
