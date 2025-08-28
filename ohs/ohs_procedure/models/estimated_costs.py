from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class EstimatedCostsBenefits(models.Model):
    _name = 'estimated.costs.benefits'
    _description = 'Estimated Costs and Benefits Form'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'


    project_id = fields.Many2one('project.project', string='Project', required=True)
    operating_area = fields.Char(string='Operating Area')
    department_id = fields.Many2one('hr.department', string='Department')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Section 1: Indicative Project Costs
    personnel_cost = fields.Float(string='Personnel Cost', tracking=True)
    personnel_description = fields.Text(string='Personnel Description')
    personnel_effect_date = fields.Date(string='Personnel Effect Date')

    consulting_cost = fields.Float(string='Consulting Cost')
    consulting_description = fields.Text(string='Consulting Description')
    consulting_effect_date = fields.Date(string='Consulting Effect Date')

    engineering_cost = fields.Float(string='Engineering Cost')
    engineering_description = fields.Text(string='Engineering Description')
    engineering_effect_date = fields.Date(string='Engineering Effect Date')

    contingency_cost = fields.Float(string='Contingency Cost')
    contingency_description = fields.Text(string='Contingency Description')
    contingency_effect_date = fields.Date(string='Contingency Effect Date')

    other_cost = fields.Float(string='Other Cost')
    other_description = fields.Text(string='Other Description')
    other_effect_date = fields.Date(string='Other Effect Date')

    # Section 2: Changes to Structure/Equipment/Process
    change_line_ids = fields.One2many(
        'estimated.costs.change.line',
        'cost_benefit_id',
        string='Change Items'
    )

    # Section 3: Potential Redundancies
    redundancy_line_ids = fields.One2many(
        'estimated.costs.redundancy.line',
        'cost_benefit_id',
        string='Redundancy Items'
    )

    # Section 4: Potential Recruitment Costs
    recruitment_position = fields.Char(string='Position')
    recruitment_description = fields.Text(string='Recruitment Description')
    recruitment_cost = fields.Float(string='Recruitment Cost')
    recruitment_effect_date = fields.Date(string='Recruitment Effect Date')

    # Section 5: Other Anticipated Savings
    saving_line_ids = fields.One2many(
        'estimated.costs.saving.line',
        'cost_benefit_id',
        string='Saving Items'
    )

    # Section 6: Funding for Change
    funding_opex = fields.Boolean(string='OPEX')
    funding_capex = fields.Boolean(string='CAPEX')

    # Computed totals
    total_project_cost = fields.Float(string='Total Project Cost', compute='_compute_totals')
    total_change_cost = fields.Float(string='Total Change Cost', compute='_compute_totals')
    total_change_saving = fields.Float(string='Total Change Saving', compute='_compute_totals')
    total_redundancy_saving = fields.Float(string='Total Redundancy Saving', compute='_compute_totals')
    total_redundancy_cost = fields.Float(string='Total Redundancy Cost', compute='_compute_totals')
    total_saving = fields.Float(string='Total Other Savings', compute='_compute_totals')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    @api.depends(
        'personnel_cost', 'consulting_cost', 'engineering_cost', 'contingency_cost', 'other_cost',
        'change_line_ids.cost', 'change_line_ids.saving',
        'redundancy_line_ids.saving', 'redundancy_line_ids.cost',
        'saving_line_ids.amount'
    )
    def _compute_totals(self):
        for record in self:
            # Section 1 totals
            record.total_project_cost = sum([
                record.personnel_cost,
                record.consulting_cost,
                record.engineering_cost,
                record.contingency_cost,
                record.other_cost
            ])

            # Section 2 totals
            record.total_change_cost = sum(record.change_line_ids.mapped('cost'))
            record.total_change_saving = sum(record.change_line_ids.mapped('saving'))

            # Section 3 totals
            record.total_redundancy_saving = sum(record.redundancy_line_ids.mapped('saving'))
            record.total_redundancy_cost = sum(record.redundancy_line_ids.mapped('cost'))

            # Section 5 totals
            record.total_saving = sum(record.saving_line_ids.mapped('amount'))

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.report_estimated_costs_benefits').report_action(self)

class EstimatedCostsChangeLine(models.Model):
    _name = 'estimated.costs.change.line'
    _description = 'Estimated Costs Change Line'

    cost_benefit_id = fields.Many2one('estimated.costs.benefits', string='Cost Benefit', ondelete='cascade')
    description = fields.Text(string='Description', required=True)
    cost = fields.Float(string='Estimated Cost (+)')
    saving = fields.Float(string='Estimated Saving (-)')
    effect_date = fields.Date(string='Likely Date of Effect')


class EstimatedCostsRedundancyLine(models.Model):
    _name = 'estimated.costs.redundancy.line'
    _description = 'Estimated Costs Redundancy Line'

    cost_benefit_id = fields.Many2one('estimated.costs.benefits', string='Cost Benefit', ondelete='cascade')
    description = fields.Text(string='Description', required=True)
    saving = fields.Float(string='Estimated Saving (-)')
    cost = fields.Float(string='Estimated Cost of Redundancy (+)')


class EstimatedCostsSavingLine(models.Model):
    _name = 'estimated.costs.saving.line'
    _description = 'Estimated Costs Saving Line'

    cost_benefit_id = fields.Many2one('estimated.costs.benefits', string='Cost Benefit', ondelete='cascade')
    description = fields.Text(string='Description', required=True)
    amount = fields.Float(string='Estimated Saving')
    effect_date = fields.Date(string='Likely Date of Effect')