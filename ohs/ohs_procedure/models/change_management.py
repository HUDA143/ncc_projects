# models/change_management.py

from odoo import models, fields, api


class ChangeManagement(models.Model):
    _name = 'change.management'
    _description = 'Management of Change Form'

    operating_area = fields.Char(string="Operating Area")
    department = fields.Char(string="Department")
    project_name = fields.Char(string="Project Name")
    contractor_name = fields.Char(string="Contractor Name")
    project_type = fields.Char(string="Project Type")
    contract_no = fields.Char(string="Contract No.")

    # Initiator Section
    initiator_name = fields.Char(string="Initiator's Name")
    initiator_position = fields.Char(string="Position")
    initiator_department = fields.Char(string="Department")
    initiator_contact = fields.Char(string="Contact Number")
    initiator_email = fields.Char(string="Email Address")
    initiator_signature = fields.Binary(string="Signature")
    date_submitted = fields.Date(string="Date Submitted")
    date_accepted = fields.Date(string="Date Accepted")

    # Type of Change
    change_type_equipment = fields.Boolean(string="Equipment")
    change_type_plant = fields.Boolean(string="Plant/Facility")
    change_type_process = fields.Boolean(string="Process Technology")
    change_type_standards = fields.Boolean(string="Standards or Codes changed")
    change_type_chemical = fields.Boolean(string="Chemical")
    change_type_legal = fields.Boolean(string="Legal Requirement")
    change_type_training = fields.Boolean(string="Training")
    change_type_health = fields.Boolean(string="Health & Safety")
    change_type_org = fields.Boolean(string="Organizational")
    change_type_other = fields.Boolean(string="Other")
    change_type_other_desc = fields.Char(string="Other Description")

    # Change Status
    is_temporary = fields.Boolean(string="Temporary")
    temp_expiry_date = fields.Date(string="Expiration Date")
    is_permanent = fields.Boolean(string="Permanent")

    # Part 1 - Case for Change
    proposed_change_title = fields.Text(string="1. Proposed Change Title")
    document_name_number = fields.Char(string="Document Name & Number")
    proposed_change = fields.Text(string="2. What is the Proposed Change?")
    justification = fields.Text(string="3. Background/Justification of Change")
    potential_hazards = fields.Text(string="4. Potential Hazards/Risks")
    expected_achievements = fields.Text(string="5. What is the change expected to achieve?")
    impact_analysis = fields.Text(string="6. How will the proposed change impact?")
    estimated_timeframes = fields.Text(string="7. Estimated time frames")
    expected_benefits = fields.Text(string="8. Expected Benefits/Savings")
    estimated_costs = fields.Float(string="9. Estimated costs (SR)", default=0.0)
    is_budgeted = fields.Boolean(string="10. Budgeted")

    # Approvals
    requested_by_name = fields.Char(string="Requested By - Name")
    requested_by_position = fields.Char(string="Requested By - Position")
    requested_by_signature = fields.Binary(string="Requested By - Signature")
    endorsed_by_name = fields.Char(string="Endorsed By - Name")
    endorsed_by_position = fields.Char(string="Endorsed By - Position")
    endorsed_by_signature = fields.Binary(string="Endorsed By - Signature")
    project_leader_name = fields.Char(string="Project/Team Leader - Name")
    project_leader_position = fields.Char(string="Project/Team Leader - Position")
    project_leader_signature = fields.Binary(string="Project/Team Leader - Signature")

    # Part 2 - Plan
    stage1_approach = fields.Text(string="STAGE 1: Approach")
    stage1_deliverable = fields.Text(string="STAGE 1: Deliverable")
    stage1_awareness = fields.Text(string="STAGE 1: Awareness")
    stage1_outcome = fields.Text(string="STAGE 1: Outcome")
    stage1_timeframe = fields.Text(string="STAGE 1: Timeframe")
    stage1_adverse_effects = fields.Text(string="STAGE 1: Adverse Effects & Mitigation")

    # Consultation Process
    consultation_approach1 = fields.Char(string="Approach 1")
    consultation_audience1 = fields.Char(string="Audience 1")
    consultation_timeline1 = fields.Char(string="Timeline 1")
    consultation_approach2 = fields.Char(string="Approach 2")
    consultation_audience2 = fields.Char(string="Audience 2")
    consultation_timeline2 = fields.Char(string="Timeline 2")
    consultation_approach3 = fields.Char(string="Approach 3")
    consultation_audience3 = fields.Char(string="Audience 3")
    consultation_timeline3 = fields.Char(string="Timeline 3")

    # Training
    training_requirements = fields.Text(string="Training Requirements")
    proposed_org_structure = fields.Text(string="Proposed Organizational Structure")

    # Part 3 - Evaluation
    change_implemented_by = fields.Char(string="Change Implemented By", default="SEPDC - WOA")
    change_implemented_date = fields.Date(string="Date")
    change_register_no = fields.Char(string="Change Register No")
    implemented_as_proposed = fields.Boolean(string="Implemented as per proposal?")
    implementation_differences = fields.Text(string="If no, describe differences")
    unforeseen_hazards = fields.Boolean(string="Unforeseen hazards/impacts?")
    hazards_description = fields.Text(string="Describe hazards")
    risk_assessment_done = fields.Boolean(string="Risk Assessment done/updated?")
    risk_assessment_no = fields.Char(string="Risk Assessment No")

    # Part 4 - Change Records
    recorded_in_register = fields.Boolean(string="Recorded in change register?")
    documents_updated = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No'),
        ('na', 'N/A')
    ], string="Documents updated?")
    drawings_updated = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No'),
        ('na', 'N/A')
    ], string="Drawings updated?")
    which_drawings = fields.Text(string="Which drawings?")
    parties_informed = fields.Boolean(string="Parties informed?")
    pre_startup_completed = fields.Boolean(string="Pre-Startup Safety Review Completed?")
    pre_startup_no = fields.Char(string="Pre-Startup Safety Review Number")
    startup_authorized = fields.Boolean(string="Authorization for Startup?")
    startup_authorized_by = fields.Char(string="Authorized by")
    change_accepted = fields.Boolean(string="Change Accepted?")
    rejection_comments = fields.Text(string="Rejection comments")

    # Part 5 - Closure
    reviewer1_name = fields.Char(string="Reviewer 1 Name")
    reviewer1_position = fields.Char(string="Reviewer 1 Position")
    reviewer1_signature = fields.Binary(string="Reviewer 1 Signature")
    reviewer1_date = fields.Date(string="Reviewer 1 Date")
    reviewer2_name = fields.Char(string="Reviewer 2 Name")
    reviewer2_position = fields.Char(string="Reviewer 2 Position")
    reviewer2_signature = fields.Binary(string="Reviewer 2 Signature")
    reviewer2_date = fields.Date(string="Reviewer 2 Date")
    project_leader_close_name = fields.Char(string="Project Leader Name")
    project_leader_close_position = fields.Char(string="Project Leader Position")
    project_leader_close_signature = fields.Binary(string="Project Leader Signature")
    project_leader_close_date = fields.Date(string="Project Leader Date")
    manager_name = fields.Char(string="Manager Name")
    manager_position = fields.Char(string="Manager Position")
    manager_signature = fields.Binary(string="Manager Signature")
    manager_date = fields.Date(string="Manager Date")

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    def action_pdf_report(self):
            self.ensure_one()
            return self.env.ref('ohs_procedure.action_report_change_management').report_action(self)

