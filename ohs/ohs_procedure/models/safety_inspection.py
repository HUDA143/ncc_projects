from datetime import datetime

from odoo import models, fields, api

class OHSInspectionStandard(models.Model):
    _name = 'ohs.inspection.standard'
    _description = 'OHS Inspection Standard'

    standard_text = fields.Text(string='Standard', required=True)
    compliant = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No')
    ], string='Compliant')
    comments = fields.Text(string='Comments')
    has_hazard = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No')
    ], string='Hazard')
    inspection_id = fields.Many2one('ohs.inspection', string='Inspection')


class OHSInspectionCorrectiveAction(models.Model):
    _name = 'ohs.inspection.corrective.action'
    _description = 'OHS Inspection Corrective Action'

    deviation_no = fields.Char(string='No')
    corrective_action = fields.Text(string='Deviation Corrective Action')
    action_by = fields.Char(string='Action By')
    closeout_date = fields.Date(string='Closeout Date')
    inspection_id = fields.Many2one('ohs.inspection', string='Inspection')


class OHSInspectionCorrectionReport(models.Model):
    _name = 'ohs.inspection.correction.report'
    _description = 'OHS Inspection Correction Report'

    inspection_report_date = fields.Date(string='Inspection Report Date')
    inspected_by = fields.Char(string='Inspected By')
    inspector_signature = fields.Char(string='Inspector Signature')
    correction_report_date = fields.Date(string='Correction Report Date')
    corrected_by = fields.Char(string='Corrected By')
    corrector_signature = fields.Char(string='Corrector Signature')

    safety_observation_1 = fields.Text(string='Safety Observation 1')
    action_taken_1 = fields.Text(string='Action Taken 1')

    safety_observation_2 = fields.Text(string='Safety Observation 2')
    action_taken_2 = fields.Text(string='Action Taken 2')

    safety_observation_3 = fields.Text(string='Safety Observation 3')
    action_taken_3 = fields.Text(string='Action Taken 3')

    before_notes = fields.Text(string='Before Notes')
    after_notes = fields.Text(string='After Notes')

    inspection_id = fields.Many2one('ohs.inspection', string='Inspection')


class OHSInspection(models.Model):
    _name = 'ohs.inspection'
    _description = 'OHS Monthly Safety Inspection'
    _order = 'inspection_date desc'

    name = fields.Char(string='Reference', default='New', readonly=True)
    location = fields.Char(string='Location', required=True)
    inspector_name = fields.Char(string='Inspector Name', required=True)
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.context_today, required=True)

    operating_area = fields.Char(string='Operating Area', required=True)
    department = fields.Char(string='Department', required=True)
    project_name = fields.Char(string='Project Name')
    project_type = fields.Selection([
        ('construction', 'Construction'),
        ('maintenance', 'Maintenance'),
        ('operation', 'Operation'),
        ('inspection', 'Inspection')
    ], string='Project Type', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    contract_no = fields.Char(string='Contract No.')
    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    # Standards
    standard_ids = fields.One2many('ohs.inspection.standard', 'inspection_id', string='Standards')

    # Hazard Report Section
    has_hazard = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No')
    ], string='Contains Hazard to Employee Safety?')

    report_method = fields.Selection([
        ('writing', 'In Writing'),
        ('verbal', 'Verbally')
    ], string='Report Method')

    reported_to = fields.Char(string='Reported To (Manager)')
    report_date = fields.Date(string='Date Reported')

    # Signatures
    ohs_representative_signature = fields.Char(string='OHS Representative Signature')
    manager_signature = fields.Char(string='Manager/Supervisor Signature')
    manager_signature_date = fields.Date(string='Manager Signature Date')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    corrective_action_ids = fields.One2many('ohs.inspection.corrective.action', 'inspection_id',
                                            string='Corrective Actions')

    correction_report_ids = fields.One2many('ohs.inspection.correction.report', 'inspection_id',
                                            string='Correction Reports')

    @api.model
    def _get_default_standards(self):
        """Get default 36 standards"""
        default_standards = [
            'Structure, furniture, and equipment in good and safe condition',
            'Floors - clean and free of dirt or other dangers.',
            'Good Lighting, natural or artificial.',
            'Ventilation adequate and checked.',
            'Rest room facilities - toilets, wash basins, clean and hygienic.',
            'Kitchen, lunchroom clean. No food in unauthorized areas.',
            'Pollution of air, water, ground.',
            'Hazardous waste disposal in responsible manner.',
            'Areas demarcated to standard.',
            'Stacking - stable, neat, and safe.',
            'Areas inside and outside of buildings are neat and tidy. General housekeeping.',
            'Scrap and refuse bins enough, correctly placed, color coded or labeled.',
            'Color coding of pipes and plant in order.',
            'Machine and Electrical guards in place.',
            'All equipment / hazardous areas can be isolated / locked out and procedure displayed where applicable.',
            'Switches, isolators and valves labeled, outlets marked.',
            'Ladders, scaffolds, walkways and handrails in good condition',
            'Lifting gear in good condition.',
            'Gas cylinders and pressure vessels in order.',
            'Hazardous substances handled / stored using correct procedures. MSDS available.',
            'Portable electric equipment in good condition. No cords over floors.',
            'General electrical installations / flameproof equipment is safe.',
            'Hand tools in good condition and properly stored.',
            'Ergonomics: conditions safe and comfortable.',
            'Appropriate protective clothing / equipment available, properly utilized and in good condition.',
            'Safety signs and notices in place.',
            'Fire Extinguishers in position',
            'Location of Fire Extinguishers clearly visible, demarcated, and unobstructed.',
            'Fire Extinguishing Equipment maintained / inspected.',
            'Flammable materials stored correctly.',
            'Alarm System working, employees aware of system.',
            'Emergency plan available and understood by staff.',
            'Injuries / Accidents which occurred since previous inspection recorded.',
            'Names of First Aiders displayed and First Aid Boxes in place.',
            'Safe Work Procedures available and used.',
            'Safety display board up to date.'
        ]
        return default_standards

    def action_load_default_standards(self):
        """Load default 36 standards"""
        self.standard_ids.unlink()
        default_standards = self._get_default_standards()

        for i, standard_text in enumerate(default_standards, 1):
            self.env['ohs.inspection.standard'].create({
                'standard_text': standard_text,
                'inspection_id': self.id,
            })

    def action_print_report(self):
        """Print the inspection report."""
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_ohs_inspection').report_action(self)