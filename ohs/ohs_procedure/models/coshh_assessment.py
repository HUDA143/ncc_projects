from datetime import datetime

from odoo import models, fields, api

# models/coshh_assessment.py

from odoo import models, fields, api


class CoshhAssessment(models.Model):
    _name = 'coshh.assessment'
    _description = 'COSHH Assessment'

    name = fields.Char(string='Reference', required=True, copy=False, default='New')
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Section 1: Department
    hcs_user_names = fields.Text(string='Names and designation of HCS user')
    activity_description = fields.Text(string='Description of Activity')

    # Section 2: Hazardous Substance
    substance_name = fields.Char(string='Hazardous Substance')
    exposure_limit = fields.Char(string='Exposure Limit/Toxicity')

    # Class of Hazard checkboxes
    harmful = fields.Boolean(string='Harmful')
    irritant = fields.Boolean(string='Irritant')
    toxic = fields.Boolean(string='Toxic')
    low = fields.Boolean(string='Low')
    medium = fields.Boolean(string='Medium')
    high = fields.Boolean(string='High')
    exceptional = fields.Boolean(string='Exceptional')
    corrosive = fields.Boolean(string='Corrosive')
    highly_flammable = fields.Boolean(string='Highly Flammable')

    # Health Effect checkboxes
    very_toxic = fields.Boolean(string='Very Toxic')
    carcinogen = fields.Boolean(string='Carcinogen')
    explosive = fields.Boolean(string='Explosive')
    teratogen = fields.Boolean(string='Teratogen')
    mutagen = fields.Boolean(string='Mutagen')

    # Hazard Category
    hazard_category = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('exceptional', 'Exceptional')
    ], string='Hazard Category')

    # Section 3: Use of Hazardous Substance
    nature_of_use = fields.Text(string='Nature of Use')

    # Section 4: Exposure Potential
    quantity_used = fields.Selection([
        ('lt10mg', '<10mg'),
        ('10mg_1g', '10mg - 1g'),
        ('1g_100g', '1g - 100g'),
        ('gt100g', '>100g')
    ], string='Quantity used')

    physical_characteristics = fields.Selection([
        ('dense_solid', 'Dense Solid'),
        ('dusty_solid', 'Dusty Solid'),
        ('gas_aerosol', 'Gas/Aerosol'),
        ('non_volatile_liquid', 'Non-volatile Liquid'),
        ('volatile_liquid', 'Volatile Liquid'),
        ('highly_volatile_liquid', 'Highly Volatile liquid')
    ], string='Physical characteristics affecting exposure')

    primary_containment = fields.Selection([
        ('closed_system', 'Closed System (CS)'),
        ('partially_cs', 'Partially CS'),
        ('open_system', 'Open System')
    ], string='Primary containment')

    frequency_of_use = fields.Selection([
        ('occasional', 'Occasional'),
        ('frequent', 'Frequent'),
        ('continuous', 'Continuous')
    ], string='Frequency of use')

    overall_exposure_potential = fields.Selection([
        ('negligible', 'Negligible'),
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], string='Overall Exposure Potential')

    # Section 5: Risk Assessment
    skin_contact = fields.Boolean(string='Skin')
    eyes_contact = fields.Boolean(string='Eyes')
    inhalation = fields.Boolean(string='Inhalation')
    ingestion = fields.Boolean(string='Ingestion')
    other_contact = fields.Char(string='Other route of contact')

    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    risk_health_assessment = fields.Selection([
        ('negligible', 'Negligible'),
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], string='Assessment of risk health')

    # Section 6: Precautions
    hand_protection = fields.Text(string='Hand protection')
    eye_face_protection = fields.Text(string='Eye and Face protection')
    respiratory_protection = fields.Text(string='Respiratory protection')
    specialized_clothing = fields.Text(string='Specialize clothing')
    use_written_protocol = fields.Boolean(string='Use written protocol')
    copy_attached = fields.Boolean(string='Copy attached')
    other_precautions = fields.Text(string='Other precautions')

    special_storage = fields.Text(string='Special storage precautions')
    disposal_procedure = fields.Text(string='Disposal procedure')

    # Section 7: Emergency Procedures
    spillage_procedure = fields.Text(string='In case of spillage')
    other_emergency_procedures = fields.Text(string='Other specified emergency procedures')
    first_aid_standard = fields.Boolean(string='First Aid Standard')
    first_aid_non_standard = fields.Text(string='Non-standard first aid')

    # Section 8: Information and Training
    info_source_msds = fields.Boolean(string='MSDS')
    info_source_other = fields.Text(string='Other source of information')
    training_required = fields.Text(string='Training required')

    # Section 9: Final Assessment
    final_assessment = fields.Selection([
        ('unlikely', 'Unlikely'),
        ('controlled', 'Significant but adequately controlled'),
        ('controls_needed', 'Significant, and controls needed'),
        ('unknown', 'Unknown. Actions Needed')
    ], string='Final Assessment')

    # Section 10: Action to Implement
    monitoring_exposure = fields.Boolean(string='Monitoring of exposure')
    health_surveillance = fields.Boolean(string='Health Surveillance')
    workplace_air_monitoring = fields.Boolean(string='Workplace air monitoring')
    other_actions = fields.Text(string='Other actions')

    # Signatures
    assessor_name = fields.Char(string='Name of Assessor')
    assessor_signature = fields.Binary(string='Signature')
    assessment_date = fields.Date(string='Assessment Date')

    site_manager_name = fields.Char(string='Name of Site/Safety Manager')
    site_manager_signature = fields.Binary(string='Signature')
    review_date = fields.Date(string='Review of Assessment')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('coshh.assessment') or 'New'
        return super(CoshhAssessment, self).create(vals)


    def print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_coshh_assessment').report_action(self)