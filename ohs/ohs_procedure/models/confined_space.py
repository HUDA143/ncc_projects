# models/confined_space.py

from odoo import models, fields, api


class ConfinedSpaceAssessment(models.Model):
    _name = 'confined.space.assessment'
    _description = 'Confined Space Assessment'

    operating_area = fields.Char(string="Operating Area")
    department = fields.Char(string="Department")
    project_name = fields.Char(string="Project Name")
    contractor_name = fields.Char(string="Contractor Name")
    project_type = fields.Char(string="Project Type")
    contract_no = fields.Char(string="Contract No.")

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_confined_space_assessment').report_action(self)

    location = fields.Char(string="LOCATION:")
    assessment_date = fields.Date(string="DATE:", default=fields.Date.today)
    assessor_name = fields.Char(string="ASSESSOR NAME:")
    assessor_signature = fields.Binary(string="SIGNATURE:")

    assessment_line_ids = fields.One2many(
        'confined.space.assessment.line', 'assessment_id', string="Assessment Lines")

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        # Auto-create assessment lines when creating new assessment
        record = super(ConfinedSpaceAssessment, self).create(vals)
        if not record.assessment_line_ids:
            record.assessment_line_ids = [(0, 0, {'description': f'Space {i}'}) for i in range(1, 16)]
        return record

class ConfinedSpaceAssessmentLine(models.Model):
    _name = 'confined.space.assessment.line'
    _description = 'Confined Space Assessment Line'

    assessment_id = fields.Many2one('confined.space.assessment', string="Assessment")
    description = fields.Char(string="DESCRIPTION OF SPACE")

    # Confined Space Criteria
    criteria_a = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO')
    ], string="A - Is the space enclosed or partially enclosed?")

    criteria_b = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO')
    ], string="B - Is it likely to be entered, and is it at normal atmospheric pressure?")

    criteria_c = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO')
    ], string="C - Does the space have a limited or restricted entry or exit?")

    # Criteria D
    criteria_d1 = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO')
    ], string="D1 - Harmful level of atmospheric contaminants?")

    criteria_d2 = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO')
    ], string="D2 - An unsafe oxygen level?")

    criteria_d3 = fields.Selection([
        ('yes', 'YES'),
        ('no', 'NO')
    ], string="D3 - Substance that could cause engulfment?")

    is_confined_space = fields.Boolean(
        string="CONFINED SPACE?",
        compute='_compute_is_confined_space',
        store=True)

    @api.depends('criteria_a', 'criteria_b', 'criteria_c', 'criteria_d1', 'criteria_d2', 'criteria_d3')
    def _compute_is_confined_space(self):
        for line in self:
            line.is_confined_space = (
                    line.criteria_a == 'yes' and
                    line.criteria_b == 'yes' and
                    line.criteria_c == 'yes' and
                    (line.criteria_d1 == 'yes' or line.criteria_d2 == 'yes' or line.criteria_d3 == 'yes')
            )