from datetime import datetime

from odoo import models, fields, api


class ErgonomicsStudy(models.Model):
    _name = 'ergonomics.study.stationary.machines'
    _description = 'Ergonomics Study for Stationary Machines'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Inspection Details
    area_inspected = fields.Char(string='Area Inspected')
    conducted_by = fields.Char(string='Conducted By')
    inspection_date = fields.Date(string='Date', default=fields.Date.today)
    machine_type = fields.Char(string='Type of Machine Observed')

    # Assessment Questions - Lighting
    lighting_adequate = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is the lighting adequate?')
    lighting_adequate_comment = fields.Text(string='Comment/Action')
    lighting_adequate_action_by = fields.Char(string='Action By')
    lighting_adequate_action_date = fields.Date(string='Action Date')

    glare_present = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is there any glare?')
    glare_present_comment = fields.Text(string='Comment/Action')
    glare_present_action_by = fields.Char(string='Action By')
    glare_present_action_date = fields.Date(string='Action Date')

    lighting_too_bright = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is the lighting too bright?')
    lighting_too_bright_comment = fields.Text(string='Comment/Action')
    lighting_too_bright_action_by = fields.Char(string='Action By')
    lighting_too_bright_action_date = fields.Date(string='Action Date')

    lights_positioned = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Are the lights correctly positioned?')
    lights_positioned_comment = fields.Text(string='Comment/Action')
    lights_positioned_action_by = fields.Char(string='Action By')
    lights_positioned_action_date = fields.Date(string='Action Date')

    # Assessment Questions - Environment
    machine_travelling_way = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                              string='Is the machine situated on a travelling way?')
    machine_travelling_way_comment = fields.Text(string='Comment/Action')
    machine_travelling_way_action_by = fields.Char(string='Action By')
    machine_travelling_way_action_date = fields.Date(string='Action Date')

    distraction_possible = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Can there be distraction?')
    distraction_possible_comment = fields.Text(string='Comment/Action')
    distraction_possible_action_by = fields.Char(string='Action By')
    distraction_possible_action_date = fields.Date(string='Action Date')

    temperature_issue = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                         string='Is it too cold/hot at the working place?')
    temperature_issue_comment = fields.Text(string='Comment/Action')
    temperature_issue_action_by = fields.Char(string='Action By')
    temperature_issue_action_date = fields.Date(string='Action Date')

    ventilation_adequate = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is there enough ventilation?')
    ventilation_adequate_comment = fields.Text(string='Comment/Action')
    ventilation_adequate_action_by = fields.Char(string='Action By')
    ventilation_adequate_action_date = fields.Date(string='Action Date')

    fumes_removed = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Are the fumes adequately removed?')
    fumes_removed_comment = fields.Text(string='Comment/Action')
    fumes_removed_action_by = fields.Char(string='Action By')
    fumes_removed_action_date = fields.Date(string='Action Date')

    machine_noisy = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is the machine excessively noisy?')
    machine_noisy_comment = fields.Text(string='Comment/Action')
    machine_noisy_action_by = fields.Char(string='Action By')
    machine_noisy_action_date = fields.Date(string='Action Date')

    noise_duration = fields.Char(string='If so, for what part of the day?')
    noise_controlled = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Can the noise be controlled?')
    noise_zoned = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is this machine zoned into a noise area?')
    ear_protection_period = fields.Char(string='If so for what period - wear ear protection?')

    # Assessment Questions - Operational Position
    equipment_height = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is the equipment at the right height?')
    equipment_height_comment = fields.Text(string='Comment/Action')
    equipment_height_action_by = fields.Char(string='Action By')
    equipment_height_action_date = fields.Date(string='Action Date')

    operator_stand = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                      string='Is it best for the operator to stand during operating?')
    operator_stand_comment = fields.Text(string='Comment/Action')
    operator_stand_action_by = fields.Char(string='Action By')
    operator_stand_action_date = fields.Date(string='Action Date')

    seating_available = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                         string='Is there suitable and comfortable seating available?')
    seating_available_comment = fields.Text(string='Comment/Action')
    seating_available_action_by = fields.Char(string='Action By')
    seating_available_action_date = fields.Date(string='Action Date')

    floor_level = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                   string='Is the floor a common level around the machine?')
    floor_level_comment = fields.Text(string='Comment/Action')
    floor_level_action_by = fields.Char(string='Action By')
    floor_level_action_date = fields.Date(string='Action Date')

    operator_slip = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Can the operator slip on the floor?')
    operator_slip_comment = fields.Text(string='Comment/Action')
    operator_slip_action_by = fields.Char(string='Action By')
    operator_slip_action_date = fields.Date(string='Action Date')

    rear_visibility = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                       string='Can the man see those working at the rear of the machine?')
    rear_visibility_comment = fields.Text(string='Comment/Action')
    rear_visibility_action_by = fields.Char(string='Action By')
    rear_visibility_action_date = fields.Date(string='Action Date')

    help_out_of_way = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Is all help out of the way?')
    help_out_of_way_comment = fields.Text(string='Comment/Action')
    help_out_of_way_action_by = fields.Char(string='Action By')
    help_out_of_way_action_date = fields.Date(string='Action Date')

    # Assessment Questions - Controls
    switches_marked = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Are the switches clearly marked?')
    switches_marked_comment = fields.Text(string='Comment/Action')
    switches_marked_action_by = fields.Char(string='Action By')
    switches_marked_action_date = fields.Date(string='Action Date')

    switches_reach = fields.Selection([('yes', 'Yes'), ('no', 'No')], string='Are they all placed within easy reach?')
    switches_reach_comment = fields.Text(string='Comment/Action')
    switches_reach_action_by = fields.Char(string='Action By')
    switches_reach_action_date = fields.Date(string='Action Date')

    emergency_stop = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                      string='Is the machine equipped with emergency stop switch?')
    emergency_stop_comment = fields.Text(string='Comment/Action')
    emergency_stop_action_by = fields.Char(string='Action By')
    emergency_stop_action_date = fields.Date(string='Action Date')

    emergency_stop_feet = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                           string='Can the emergency stop switch be switched off with the feet or knee?')
    emergency_stop_feet_comment = fields.Text(string='Comment/Action')
    emergency_stop_feet_action_by = fields.Char(string='Action By')
    emergency_stop_feet_action_date = fields.Date(string='Action Date')

    levers_marked = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                     string='Are all levers marked as to their function?')
    levers_marked_comment = fields.Text(string='Comment/Action')
    levers_marked_action_by = fields.Char(string='Action By')
    levers_marked_action_date = fields.Date(string='Action Date')

    knobs_suitable = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                      string='Do they have knobs suitable for firm grip?')
    knobs_suitable_comment = fields.Text(string='Comment/Action')
    knobs_suitable_action_by = fields.Char(string='Action By')
    knobs_suitable_action_date = fields.Date(string='Action Date')

    levers_accidental = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                         string='Can these levers be moved accidentally?')
    levers_accidental_comment = fields.Text(string='Comment/Action')
    levers_accidental_action_by = fields.Char(string='Action By')
    levers_accidental_action_date = fields.Date(string='Action Date')

    foot_pedals = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                   string='Are foot pedals well placed to prevent accidental activation?')
    foot_pedals_comment = fields.Text(string='Comment/Action')
    foot_pedals_action_by = fields.Char(string='Action By')
    foot_pedals_action_date = fields.Date(string='Action Date')

    # Other Areas and Comments
    other_consideration_1 = fields.Text(string='Other Consideration 1')
    other_consideration_2 = fields.Text(string='Other Consideration 2')
    other_consideration_3 = fields.Text(string='Other Consideration 3')
    other_consideration_4 = fields.Text(string='Other Consideration 4')
    other_consideration_5 = fields.Text(string='Other Consideration 5')

    general_comments = fields.Text(string='General Comments')

    # Signatures
    inspector_name = fields.Char(string='Inspector Name')
    inspector_date = fields.Date(string='Inspector Date')
    inspector_signature = fields.Binary(string='Inspector Signature')

    site_manager_name = fields.Char(string='Site Manager Name')
    site_manager_date = fields.Date(string='Site Manager Date')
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

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_ergonomics_study_stationary_machine_report').report_action(self)