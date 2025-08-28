from odoo import models, fields, api


class MEWPInspection(models.Model):
    _name = 'mewp.inspection'
    _description = 'Mobile Elevated Work Platform Inspection'

    # name = fields.Char(string='Reference', required=True,
    #                    default=lambda self: self.env['ir.sequence'].next_by_code('mewp.inspection'))
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    operator_name = fields.Char(string='Operator Name')
    supervisor_name = fields.Char(string='Supervisor Name')
    load_capacity_m2 = fields.Float(
        string='Load Capacity (m²)',
        help='Maximum load capacity in square meters',
        tracking=True
    )

    # Mandatory Machine Operation Items (1-25)
    lockable_isolator = fields.Selection([('ir', 'IR'), ('p', 'P')], string='1. Lockable isolator')
    battery_condition = fields.Selection([('ir', 'IR'), ('p', 'P')], string='2. Battery in good condition')
    guardrails_condition = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                            string='3. Guardrails/Outriggers/Brakes operational')
    operating_instructions = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                              string='4. Operating instructions & pre-operational safety checkbook provided')
    estop_button = fields.Selection([('ir', 'IR'), ('p', 'P')], string='5. E-Stop button')
    fire_extinguisher = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                         string='6. Serviceable, charged, and current Dry Powder fire extinguisher on equipment')
    tires_condition = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                       string='7. Tires, correctly inflated, and tread serviceable')
    exhaust_system = fields.Selection([('ir', 'IR'), ('p', 'P')], string='8. Exhaust system in good condition')
    control_panel = fields.Selection([('ir', 'IR'), ('p', 'P')], string='9. The control panel gauges all working')
    lifting_hooks = fields.Selection([('ir', 'IR'), ('p', 'P')], string='10. Lifting hooks and D-shackles compliant')
    radiator_cap = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                    string='11. Radiator cap has pressure relief & fuel cap seals')
    fuel_cap = fields.Selection([('ir', 'IR'), ('p', 'P')], string='12. Fuel cap seals')
    safety_decals = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                     string='13. Identification & safety decals intact and legible')
    maintenance_records = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                           string='14. Maintenance inspection records provided')
    hydraulic_pump = fields.Selection([('ir', 'IR'), ('p', 'P')], string='15. Hydraulic Pump operational')
    tow_frame = fields.Selection([('ir', 'IR'), ('p', 'P')], string='16. The tow frame is in good condition')
    push_bar = fields.Selection([('ir', 'IR'), ('p', 'P')], string='17. Push bar in good condition')
    pipework = fields.Selection([('ir', 'IR'), ('p', 'P')], string='18. Pipework and fittings in good condition')
    statutory_inspection = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                            string='19. Statutory electrical & structural inspection')
    reversing_alarm = fields.Selection([('ir', 'IR'), ('p', 'P')],
                                       string='20. Reversing alarm and rotating amber light')
    harness_points = fields.Selection([('ir', 'IR'), ('p', 'P')], string='21. Harness connection points')
    safety_equipment = fields.Selection([('ir', 'IR'), ('p', 'P')], string='22. Harness and safety equipment')
    pivot_points = fields.Selection([('ir', 'IR'), ('p', 'P')], string='23. Pivot/hinges points')
    control_levers = fields.Selection([('ir', 'IR'), ('p', 'P')], string='24. Control levers compliant')
    other_machine = fields.Selection([('ir', 'IR'), ('p', 'P')], string='25. Other')
    other_machine_notes = fields.Char(string='Other Details')

    # Work Environment Inspection Items (26-33)
    operating_surface = fields.Selection([('ir', 'IR'), ('p', 'P')], string='26. Operating Surface')
    working_area = fields.Selection([('ir', 'IR'), ('p', 'P')], string='27. Working Area')
    obstructions_weather = fields.Selection([('ir', 'IR'), ('p', 'P')], string='28. Obstructions / Weather Conditions')
    fall_protection = fields.Selection([('ir', 'IR'), ('p', 'P')], string='29. Fall Protection')
    controls = fields.Selection([('ir', 'IR'), ('p', 'P')], string='30. Controls')
    work_position = fields.Selection([('ir', 'IR'), ('p', 'P')], string='31. Work Position')
    loads = fields.Selection([('ir', 'IR'), ('p', 'P')], string='32. Loads')
    guardrails_outriggers = fields.Selection([('ir', 'IR'), ('p', 'P')], string='33. Guardrails / Outriggers / Brakes')

    # Additional Information
    current_hours = fields.Char(string='CURRENT HOURS')
    registration_no = fields.Char(string='REGISTRATION NO')
    location = fields.Char(string='LOCATION')
    insurance_no = fields.Char(string='INSURANCE NO')
    fuel_level = fields.Char(string='FUEL LEVEL')

    comments = fields.Text(string='Comments')
    reinspection_required = fields.Boolean(string='Is a re-inspection required?')

    operator_signature = fields.Binary(string='Operator Signature')
    operator_signature_date = fields.Date(string='Operator Date')
    supervisor_signature = fields.Binary(string='Supervisor Signature')
    supervisor_signature_date = fields.Date(string='Supervisor Date')

    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')



    def action_pdf_report(self):
        return self.env.ref('ohs_procedure.action_report_mewp_inspection').report_action(self)