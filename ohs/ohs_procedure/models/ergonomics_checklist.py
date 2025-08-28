from datetime import datetime

from odoo import models, fields, api


class ErgonomicsChecklist(models.Model):
    _name = 'ergonomics.checklist'
    _description = 'General Ergonomics Checklist'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'date_conducted desc'

    name = fields.Char(string='Checklist Name', required=True, tracking=True)
    operating_area = fields.Char(string='Operating Area', tracking=True)
    department = fields.Char(string='Department', tracking=True)
    project_name = fields.Char(string='Project Name', tracking=True)
    contractor_name = fields.Char(string='Contractor Name', tracking=True)
    project_type = fields.Char(string='Project Type', tracking=True)
    contract_no = fields.Char(string='Contract No.', tracking=True)

    equipment_area_checked = fields.Text(string='Equipment / Area Checked')
    section = fields.Char(string='Section')
    date_conducted = fields.Date(string='Date', default=fields.Date.today(), tracking=True)
    conducted_by = fields.Many2one('res.users', string='Conducted By', default=lambda self: self.env.user,
                                   tracking=True)

    # Checklist Items
    checklist_line_ids = fields.One2many('ergonomics.checklist.line', 'checklist_id', string='Checklist Items')

    # Follow-up Actions
    followup_action_ids = fields.One2many('ergonomics.followup.action', 'checklist_id', string='Follow-up Actions')

    # Acknowledgments
    project_manager_id = fields.Many2one('res.users', string='Project Manager')
    site_manager_id = fields.Many2one('res.users', string='Site Manager')
    project_manager_date = fields.Date(string='Project Manager Date')
    site_manager_date = fields.Date(string='Site Manager Date')
    project_manager_signature = fields.Binary(string='Project Manager Signature')
    site_manager_signature = fields.Binary(string='Site Manager Signature')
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



    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('ergonomics.checklist') or 'New'

        # Create default checklist items
        checklist = super(ErgonomicsChecklist, self).create(vals)
        checklist._create_default_checklist_items()
        return checklist

    def _create_default_checklist_items(self):
        """Create default checklist items based on the standard form"""
        default_items = [
            # Section 1: BODILY POSTURE
            {'section': '1', 'name': 'BODILY POSTURE (SITTING, STANDING)', 'is_header': True},
            {'section': '1', 'name': 'Reach Distances Convenient', 'is_header': False},
            {'section': '1', 'name': 'Work Height Correct', 'is_header': False},
            {'section': '1', 'name': 'Body Position Comfortable', 'is_header': False},
            {'section': '1', 'name': 'Pedals, Handles Conveniently Placed', 'is_header': False},
            {'section': '1', 'name': 'Vision Not Impaired', 'is_header': False},
            {'section': '1', 'name': 'Access to Instrument / Workplace Convenient and Safe', 'is_header': False},

            # Section 2: SEATED WORK
            {'section': '2', 'name': 'SEATED WORK', 'is_header': True},
            {'section': '2', 'name': 'Adequate Number', 'is_header': False},
            {'section': '2', 'name': 'Adequate Height', 'is_header': False},
            {'section': '2', 'name': 'Footrest Required', 'is_header': False},
            {'section': '2', 'name': 'Comfortable', 'is_header': False},

            # Section 3: MUSCULAR WORK
            {'section': '3', 'name': 'MUSCULAR WORK / HANDLING OF MATERIAL', 'is_header': True},
            {'section': '3', 'name': 'Static or Dynamic Muscular Effort over too long a period', 'is_header': False},
            {'section': '3', 'name': 'Weight moved not too much', 'is_header': False},
            {'section': '3', 'name': 'Can Mechanical Assistance be Provided', 'is_header': False},
            {'section': '3', 'name': 'Safe Lifting Practices', 'is_header': False},
            {'section': '3', 'name': 'Tiring Work Conditions', 'is_header': False},
            {'section': '3', 'name': 'Adequate Work Breaks', 'is_header': False},

            # Section 4: PERCEPTION / LIGHTING
            {'section': '4', 'name': 'PERCEPTION / LIGHTING', 'is_header': True},
            {'section': '4', 'name': 'Adequate Lighting (day or night)', 'is_header': False},
            {'section': '4', 'name': 'No Irritating Glare / Light Contrast / Reflection in Work Field',
             'is_header': False},
            {'section': '4', 'name': 'Dial Conveniently Placed, Visible, Labelled', 'is_header': False},
            {'section': '4', 'name': 'Dial Readable and Related to Control Lever / Knobs', 'is_header': False},
            {'section': '4', 'name': 'Audible Signals Adequate', 'is_header': False},

            # Section 5: VIGILANCE / CONCENTRATION
            {'section': '5', 'name': 'VIGILANCE / CONCENTRATION', 'is_header': True},
            {'section': '5', 'name': 'Is Vigilance Disturbed by Noise', 'is_header': False},
            {'section': '5', 'name': 'Is Vigilance Disturbed by Other Activities / People in the Work Area',
             'is_header': False},
            {'section': '5', 'name': 'Does Noise interfere with Verbal Communication', 'is_header': False},

            # Section 6: INDOOR CLIMATE
            {'section': '6', 'name': 'INDOOR CLIMATE', 'is_header': True},
            {'section': '6', 'name': 'Is the Air Temperature / Humidity Comfortable in the Work Area',
             'is_header': False},
            {'section': '6', 'name': 'Are there Annoying Draughts', 'is_header': False},
            {'section': '6', 'name': 'Are Heating Appliances Placed / Used Correctly', 'is_header': False},
            {'section': '6', 'name': 'Is the Air Changed Often Enough or Is There a Lack of Fresh Air',
             'is_header': False},

            # Section 7: WORK UNDER HOT CONDITIONS
            {'section': '7', 'name': 'WORK UNDER HOT CONDITIONS', 'is_header': True},
            {'section': '7', 'name': 'Are There Adequate Heat Reflective Shields, Suits, Gloves Used',
             'is_header': False},
            {'section': '7', 'name': 'Are Adequate, Cool Liquids Conveniently Available', 'is_header': False},
            {'section': '7', 'name': 'Have the Employees Been Declared Medically Fit for Hot Work Conditions',
             'is_header': False},
            {'section': '7', 'name': 'Are Adequate Rest Periods Provided', 'is_header': False},
            {'section': '7', 'name': 'Are Workers Aware of Heat Stress Hazards and Treatment', 'is_header': False},

            # Section 8: WORK ENVIRONMENTAL FACTORS
            {'section': '8', 'name': 'WORK ENVIRONMENTAL FACTORS', 'is_header': True},
            {'section': '8', 'name': 'Is the Noise Level in the Area Very High', 'is_header': False},
            {'section': '8', 'name': 'Do Tools / Work Procedures Generate High Noise Levels', 'is_header': False},
            {'section': '8', 'name': 'Can Noise Level be Reduced', 'is_header': False},
            {'section': '8', 'name': 'Are Dust, Fumes, Gases or Vapours in the Air Detectable by Sight or Smell',
             'is_header': False},
            {'section': '8', 'name': 'Does Skin, Eyes or Nose Irritation Occur', 'is_header': False},
            {'section': '8', 'name': 'Can Chemicals be Contacted by Bare Skin During Work Processes',
             'is_header': False},
            {'section': '8', 'name': 'Is the Area Adequately Cleaned', 'is_header': False},
            {'section': '8', 'name': 'Is Ventilation Equipment Installed, Operated and Maintained Correctly',
             'is_header': False},
            {'section': '8', 'name': 'Are Workers Required to use Personal Protective Equipment', 'is_header': False},
            {'section': '8', 'name': 'Is Personal Protective Equipment Selected, Used and Maintained Correctly',
             'is_header': False},

            # Section 9: SKILL / TRAINING / VARIETY
            {'section': '9', 'name': 'SKILL / TRAINING / VARIETY', 'is_header': True},
            {'section': '9', 'name': 'Are Workers Adequately Trained and Inducted for the Task', 'is_header': False},
            {'section': '9', 'name': 'Has Follow-up Training / Induction Been Done', 'is_header': False},
            {'section': '9', 'name': 'Is Adequate Time Allowed for Each Task', 'is_header': False},
            {'section': '9', 'name': 'Can Job Rotation be Done to Decrease Boredom and Prevent Loss of Concentration',
             'is_header': False},
        ]

        for item in default_items:
            self.env['ergonomics.checklist.line'].create({
                'checklist_id': self.id,
                'section': item['section'],
                'name': item['name'],
                'is_header': item['is_header'],
                'sequence': len(default_items)
            })

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_ergonomics_checklist').report_action(self)


class ErgonomicsChecklistLine(models.Model):
    _name = 'ergonomics.checklist.line'
    _description = 'Ergonomics Checklist Line'
    _order = 'sequence, id'

    checklist_id = fields.Many2one('ergonomics.checklist', string='Checklist', required=True, ondelete='cascade')
    section = fields.Char(string='Section')
    name = fields.Char(string='Item', required=True)
    is_header = fields.Boolean(string='Is Header', default=False)
    sequence = fields.Integer(string='Sequence', default=10)

    # Checkbox columns - representing the empty columns in the original form
    check_1 = fields.Boolean(string='Check 1')
    check_2 = fields.Boolean(string='Check 2')
    check_3 = fields.Boolean(string='Check 3')

    notes = fields.Text(string='Notes')
    action_required = fields.Text(string='Action Required')


class ErgonomicsFollowupAction(models.Model):
    _name = 'ergonomics.followup.action'
    _description = 'Ergonomics Follow-up Action'

    checklist_id = fields.Many2one('ergonomics.checklist', string='Checklist', required=True, ondelete='cascade')
    identified_problem = fields.Text(string='Identified Problem', required=True)
    action_required = fields.Text(string='Action Required', required=True)
    date_completed = fields.Date(string='Date Completed')
    responsible_person = fields.Many2one('res.users', string='Responsible Person')
    status = fields.Selection([
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='pending')