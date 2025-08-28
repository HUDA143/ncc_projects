from datetime import datetime

from odoo import models, fields, api


class ManualHandlingAssessment(models.Model):
    _name = 'manual.handling.assessment'
    _description = 'Manual Handling Assessment'
    _rec_name = 'project_name'

    # Header Information
    ohs_forms = fields.Char(string='OHS Forms')
    revision_number = fields.Char(string='Revision Number', default='0')
    revision_date = fields.Char(string='Revision Date', default=lambda self: datetime.now().strftime('%b %Y').upper())
    approved_by = fields.Char(string='Approved By')
    procedure_reference = fields.Char(string='Procedure Reference', default='OHS-PR-09-09-F26 (A)')

    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Assessment Summary
    operations_covered = fields.Text(string='Operations covered by this assessment')
    locations = fields.Text(string='Locations')
    personnel_involved = fields.Text(string='Personnel involved')
    assessment_date = fields.Date(string='Date of assessment', default=fields.Date.today)

    overall_priority = fields.Selection([
        ('nil', 'Nil'),
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], string='Overall priority for remedial action')

    remedial_action = fields.Text(string='Remedial action to be taken')
    action_date = fields.Date(string='Date by which action is to be taken')
    reassessment_date = fields.Date(string='Date for re-assessment')
    assessor_name = fields.Char(string='Assessors Name')

    # Section A - Preliminary
    significant_risk = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                        string='Do the operations involve a significant risk of injury?')
    can_be_avoided = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                      string='Can the operations be avoided/mechanized/automated at reasonable cost?')
    within_guidelines = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                         string='Are the operations clearly within the guidelines?')

    # Section B - Detailed Assessment Risk Factors
    # Tasks
    holding_loads_away = fields.Boolean(string='Holding loads away from trunk')
    holding_loads_away_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                               string='Risk Level')

    twisting = fields.Boolean(string='Twisting')
    twisting_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')], string='Risk Level')

    stooping = fields.Boolean(string='Stooping')
    stooping_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')], string='Risk Level')

    reaching_upward = fields.Boolean(string='Reaching upward')
    reaching_upward_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                            string='Risk Level')

    large_vertical_movement = fields.Boolean(string='Large vertical movement')
    large_vertical_movement_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                    string='Risk Level')

    long_carrying_distance = fields.Boolean(string='Long carrying distance')
    long_carrying_distance_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                   string='Risk Level')

    strenuous_pushing_pulling = fields.Boolean(string='Strenuous pushing or pulling')
    strenuous_pushing_pulling_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                      string='Risk Level')

    unpredictable_movement = fields.Boolean(string='Unpredictable movement of loads')
    unpredictable_movement_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                   string='Risk Level')

    repetitive_handling = fields.Boolean(string='Repetitive handling')
    repetitive_handling_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                string='Risk Level')

    insufficient_rest = fields.Boolean(string='Insufficient rest or recovery')
    insufficient_rest_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                              string='Risk Level')

    work_rate_imposed = fields.Boolean(string='A work rate imposed by a process')
    work_rate_imposed_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                              string='Risk Level')

    # Loads
    heavy_loads = fields.Boolean(string='Heavy')
    heavy_loads_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')], string='Risk Level')

    bulky_unwieldy = fields.Boolean(string='Bulky / unwieldy')
    bulky_unwieldy_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                           string='Risk Level')

    difficult_grasp = fields.Boolean(string='Difficult to grasp')
    difficult_grasp_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                            string='Risk Level')

    unstable_unpredictable = fields.Boolean(string='Unstable / unpredictable')
    unstable_unpredictable_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                   string='Risk Level')

    intrinsically_harmful = fields.Boolean(string='Intrinsically harmful (e.g. sharp / hot)')
    intrinsically_harmful_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                  string='Risk Level')

    # Working Environment
    constrains_posture = fields.Boolean(string='Constrains in posture')
    constrains_posture_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                               string='Risk Level')

    poor_floors = fields.Boolean(string='Poor floors')
    poor_floors_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')], string='Risk Level')

    variations_levels = fields.Boolean(string='Variations in levels')
    variations_levels_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                              string='Risk Level')

    hot_cold_humid = fields.Boolean(string='Hot / cold / humid conditions')
    hot_cold_humid_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                           string='Risk Level')

    strong_air_movements = fields.Boolean(string='Strong air movements')
    strong_air_movements_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                 string='Risk Level')

    poor_lighting = fields.Boolean(string='Poor lighting conditions')
    poor_lighting_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')], string='Risk Level')

    # Individual Capability
    unusual_capability = fields.Boolean(string='Require unusual capability')
    unusual_capability_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                               string='Risk Level')

    health_problem_hazard = fields.Boolean(string='Hazard to those with a health problem')
    health_problem_hazard_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                                  string='Risk Level')

    pregnancy_hazard = fields.Boolean(string='Hazard to those who are pregnant')
    pregnancy_hazard_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                             string='Risk Level')

    special_training = fields.Boolean(string='Call for special information / training')
    special_training_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                             string='Risk Level')

    # Other Factors
    movement_hindered = fields.Boolean(
        string='Is movement or posture hindered by clothing or personal protective equipment')
    movement_hindered_risk = fields.Selection([('low', 'Low'), ('medium', 'Medium'), ('high', 'High')],
                                              string='Risk Level')

    # Section C - Overall Assessment
    overall_risk = fields.Selection([
        ('insignificant', 'Insignificant'),
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], string='Overall assessment of the risk of injury')

    # Section D - Remedial Action
    remedial_step_a = fields.Text(string='Remedial Step A')
    remedial_step_b = fields.Text(string='Remedial Step B')
    remedial_step_c = fields.Text(string='Remedial Step C')
    remedial_step_d = fields.Text(string='Remedial Step D')
    remedial_step_e = fields.Text(string='Remedial Step E')

    # Notes for possible remedial actions
    holding_loads_away_notes = fields.Text(string='Possible Remedial Action Notes')
    twisting_notes = fields.Text(string='Possible Remedial Action Notes')
    stooping_notes = fields.Text(string='Possible Remedial Action Notes')
    reaching_upward_notes = fields.Text(string='Possible Remedial Action Notes')
    large_vertical_movement_notes = fields.Text(string='Possible Remedial Action Notes')
    long_carrying_distance_notes = fields.Text(string='Possible Remedial Action Notes')
    strenuous_pushing_pulling_notes = fields.Text(string='Possible Remedial Action Notes')
    unpredictable_movement_notes = fields.Text(string='Possible Remedial Action Notes')
    repetitive_handling_notes = fields.Text(string='Possible Remedial Action Notes')
    insufficient_rest_notes = fields.Text(string='Possible Remedial Action Notes')
    work_rate_imposed_notes = fields.Text(string='Possible Remedial Action Notes')
    heavy_loads_notes = fields.Text(string='Possible Remedial Action Notes')
    bulky_unwieldy_notes = fields.Text(string='Possible Remedial Action Notes')
    difficult_grasp_notes = fields.Text(string='Possible Remedial Action Notes')
    unstable_unpredictable_notes = fields.Text(string='Possible Remedial Action Notes')
    intrinsically_harmful_notes = fields.Text(string='Possible Remedial Action Notes')
    constrains_posture_notes = fields.Text(string='Possible Remedial Action Notes')
    poor_floors_notes = fields.Text(string='Possible Remedial Action Notes')
    variations_levels_notes = fields.Text(string='Possible Remedial Action Notes')
    hot_cold_humid_notes = fields.Text(string='Possible Remedial Action Notes')
    strong_air_movements_notes = fields.Text(string='Possible Remedial Action Notes')
    poor_lighting_notes = fields.Text(string='Possible Remedial Action Notes')
    unusual_capability_notes = fields.Text(string='Possible Remedial Action Notes')
    health_problem_hazard_notes = fields.Text(string='Possible Remedial Action Notes')
    pregnancy_hazard_notes = fields.Text(string='Possible Remedial Action Notes')
    special_training_notes = fields.Text(string='Possible Remedial Action Notes')
    movement_hindered_notes = fields.Text(string='Possible Remedial Action Notes')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.manual_handling_assessment_report').report_action(self)