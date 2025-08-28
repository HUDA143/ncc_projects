from odoo import models, fields, api
from datetime import datetime


class ErgonomicsStudy(models.Model):
    _name = 'ergonomics.study.office'
    _description = 'Ergonomics Study Offices'
    _order = 'date desc'

    # Header Information
    # name = fields.Char(string='Study Reference', required=True, copy=False,
    #                    readonly=True, default=lambda self: ('New'))
    operating_area = fields.Char(string='Operating Area', tracking=True)
    department = fields.Char(string='Department', tracking=True)
    project_name = fields.Char(string='Project Name', tracking=True)
    contractor_name = fields.Char(string='Contractor Name', tracking=True)
    project_type = fields.Selection([
        ('new', 'New Project'),
        ('renovation', 'Renovation'),
        ('maintenance', 'Maintenance'),
        ('assessment', 'Assessment'),
        ('other', 'Other')
    ], string='Project Type', tracking=True)
    contract_no = fields.Char(string='Contract No.', tracking=True)
    area_inspected = fields.Char(string='Area Inspected', tracking=True)
    conducted_by = fields.Many2one('res.users', string='Conducted By',
                                   default=lambda self: self.env.user, tracking=True)
    date = fields.Date(string='Date', default=fields.Date.today, tracking=True)

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_ergonomics_study_report').report_action(self)


    # 1. LIGHTING ASSESSMENT
    lighting_windows_sufficient = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                   string='Sufficient Windows')
    lighting_daylight_sufficient = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                    string='Daylight Sufficient')
    lighting_glare_present = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                              string='Glare Present')
    lighting_blinds_equipped = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                string='Blinds Equipped')
    lighting_artificial_adequate = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                    string='Artificial Lights Adequate')
    lighting_artificial_bright = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                  string='Artificial Lights Too Bright')
    lighting_positioned_correctly = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                     string='Lights Positioned Correctly')

    # Lighting Comments and Actions
    lighting_comment = fields.Text(string='Lighting Comments')
    lighting_action_by = fields.Many2one('res.users', string='Lighting Action By')
    lighting_action_date = fields.Date(string='Lighting Action Date')

    # 2. VENTILATION ASSESSMENT
    ventilation_well_ventilated = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                   string='Well Ventilated')
    ventilation_windows_clean = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                 string='Windows Clean & Openable')

    # Ventilation Comments and Actions
    ventilation_comment = fields.Text(string='Ventilation Comments')
    ventilation_action_by = fields.Many2one('res.users', string='Ventilation Action By')
    ventilation_action_date = fields.Date(string='Ventilation Action Date')

    # 3. COLD AND HEAT ASSESSMENT
    temperature_hot_summer = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                              string='Excessively Hot in Summer')
    temperature_cold_winter = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                               string='Excessively Cold in Winter')
    temperature_air_conditioner = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                   string='Air Conditioner Available')
    temperature_heater = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                          string='Heater Available')
    temperature_controllable = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                string='Heat/Cold Controllable')
    temperature_fan = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                       string='Fan Available')

    # Temperature Comments and Actions
    temperature_comment = fields.Text(string='Temperature Comments')
    temperature_action_by = fields.Many2one('res.users', string='Temperature Action By')
    temperature_action_date = fields.Date(string='Temperature Action Date')

    # 4. OFFICE EQUIPMENT ASSESSMENT
    equipment_proper_desk = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                             string='Proper Desk Available')
    equipment_comfortable_chairs = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                    string='Comfortable Chairs')
    equipment_chair_height_adjustable = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                         string='Chair Height Adjustable')
    equipment_backrest_adjustable = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                     string='Backrest Adjustable')
    equipment_footrest_available = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                    string='Footrest Available')
    equipment_visitor_chairs = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                string='Visitor Chairs Available')
    equipment_electrical_plugs_safe = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                       string='Electrical Plugs Safe')
    equipment_bending_file = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                              string='Bending Required for Filing')
    equipment_desk_space_sufficient = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                       string='Desk Space Sufficient')
    equipment_move_equipment = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                string='Need to Move Equipment')
    equipment_earth_leakage = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                               string='Earth Leakage Protection')
    equipment_floor_covered = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                               string='Floor Tiled/Carpeted')
    equipment_in_out_baskets = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                string='In/Out Baskets Available')
    equipment_wastepaper_positioned = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                       string='Wastepaper Basket Well Positioned')
    equipment_telephone_cables_safe = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                       string='Telephone Cables Safe')
    equipment_telephone_reach = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                 string='Telephone Within Easy Reach')

    # Equipment Comments and Actions
    equipment_comment = fields.Text(string='Equipment Comments')
    equipment_action_by = fields.Many2one('res.users', string='Equipment Action By')
    equipment_action_date = fields.Date(string='Equipment Action Date')

    # 5. LIFTING ASSESSMENT
    lifting_bend_required = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                             string='Bending Required for Lifting')
    lifting_weight_manageable = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                 string='Weight Easily Manageable')
    lifting_bend_knees = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                          string='Bend Knees When Lifting')
    lifting_stand_close = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                           string='Stand Close to Load')
    lifting_shelves_high = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                            string='Storage Shelves Too High')
    lifting_stepladder_available = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                    string='Stepladder Available')

    # Lifting Comments and Actions
    lifting_comment = fields.Text(string='Lifting Comments')
    lifting_action_by = fields.Many2one('res.users', string='Lifting Action By')
    lifting_action_date = fields.Date(string='Lifting Action Date')

    # 6. NOISE LEVEL ASSESSMENT
    noise_very_noisy = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                        string='Office Very Noisy')
    noise_duration_hours = fields.Float(string='Noise Duration (hours/day)')

    # Noise Comments and Actions
    noise_comment = fields.Text(string='Noise Comments')
    noise_action_by = fields.Many2one('res.users', string='Noise Action By')
    noise_action_date = fields.Date(string='Noise Action Date')

    # 7. FIRE EXTINGUISHER ASSESSMENT
    fire_extinguisher_location = fields.Char(string='Nearest Fire Extinguisher Location')
    fire_extinguisher_liftable = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                  string='Can Lift Fire Extinguisher')
    fire_extinguisher_operation = fields.Selection([('yes', 'Yes'), ('no', 'No')],
                                                   string='Know How to Operate')

    # Fire Extinguisher Comments and Actions
    fire_comment = fields.Text(string='Fire Safety Comments')
    fire_action_by = fields.Many2one('res.users', string='Fire Safety Action By')
    fire_action_date = fields.Date(string='Fire Safety Action Date')

    # # OVERALL ASSESSMENT
    overall_comments = fields.Text(string='Overall Comments')
    inspector_name = fields.Many2one('res.users', string='Inspector Name',
                                     default=lambda self: self.env.user)
    inspector_date = fields.Date(string='Inspector Date', default=fields.Date.today)
    site_manager_name = fields.Many2one('res.users', string='Site Manager Name')
    site_manager_date = fields.Date(string='Site Manager Date')
    manager_signature = fields.Binary(string='Manager Signature')
    inspector_signature = fields.Binary(string='Inspector Signature')


    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')