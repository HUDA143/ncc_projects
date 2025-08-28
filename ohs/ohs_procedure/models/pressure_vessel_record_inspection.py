from odoo import models, fields, api


class PressureVesselInspection(models.Model):
    _name = 'pressure.vessel.record.inspection'
    _description = 'Pressure Vessel Record of Inspection'
    _rec_name = 'project_name'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Manufacturer's Particulars
    country_of_origin = fields.Char(string='Country of Origin')
    manufacturer_serial_number = fields.Char(string="Manufacturer's Serial Number")
    year_of_manufacture = fields.Integer(string='Year of Manufacture')
    capacity = fields.Float(string='Capacity (m³)')
    standard_design = fields.Char(string='Name, number, and date of the standard design')
    mpop = fields.Float(string='Maximum Permissible Operating Pressure (MPOP)')
    design_gauge_pressure = fields.Float(string='Design Gauge Pressure')
    inspection_test_date = fields.Date(string='Inspection/Test Date')
    operating_temperature = fields.Float(string='Operating Temperature')
    approved_inspection_authority = fields.Boolean(string='Mark of an approved inspection authority')

    # Inspection Items
    clean_free_carbonized = fields.Boolean(string='Clean and free of carbonized oil and other matter')
    chemically_reactive_matters = fields.Boolean(string='Chemically reactive matters')
    internal_surfaces_seams = fields.Boolean(string='Internal surfaces and all seams')
    plates_cleaned = fields.Boolean(string='External and internal plates: cleaned')
    plates_hammer_tested = fields.Boolean(string='All plates are hammer tested')
    welds_checked = fields.Boolean(string='All welds checked')
    corrosion_internal_external = fields.Boolean(string='Corrosion, internal and external')
    internal_pitting = fields.Boolean(string='Internal pitting')
    oil_deposits = fields.Boolean(string='Oil deposits')
    red_mark_dial = fields.Boolean(string='Red mark on dial (MPOP)')
    safety_valve_set = fields.Boolean(string='Safety valve set, locked or sealed')
    drain_cock = fields.Boolean(string='Drain cock')
    stop_valve = fields.Boolean(string='Stop valve')
    automatic_controls = fields.Boolean(
        string='Automatic controls, indicators, and appearances are in good condition and efficiency tested')
    door_interlocks = fields.Boolean(string='Door interlocks')
    hydraulic_test = fields.Boolean(string='Hydraulic test to (1,25 X MPOP)/non-flammable gas (1,1 x MPOP)')
    leaks_detected = fields.Boolean(string='Leaks detected')
    other_defects_detected = fields.Boolean(string='Other defects detected')
    access_exit_safe = fields.Boolean(string='Access/exit safely and unobstructed')

    # Remarks
    remarks_repairs_modifications = fields.Text(string='Remarks / Repairs / Modifications')
    others = fields.Text(string='Others')

    # Certification
    certification_text = fields.Text(string='Certification Text',
                                     default='I certify that this pressure vessel has been inspected and tested in accordance with legal requirements and has been informed of all weaknesses and defects.')
    competent_person_signature = fields.Char(string='Competent Person Signature')
    competent_person_name = fields.Char(string='Competent Person Name')
    competent_person_date = fields.Date(string='Date of Test and Inspection (Competent Person)')

    approved_inspector_signature = fields.Char(string='Approved Inspector Signature')
    approved_inspector_name = fields.Char(string='Approved Inspector Name')
    approved_inspector_date = fields.Date(string='Date of Test and Inspection (Approved Inspector)')

    # Type of Test
    periodic_test = fields.Boolean(string='Periodic Test')
    commissioning_test = fields.Boolean(string='Commissioning Test')
    modification_repair_test = fields.Boolean(string='Modification/Repair/Out of Use Test')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    # System Status
    system_may_be_used = fields.Boolean(string='System May Be Used')

    @api.model
    def default_get(self, fields_list):
        defaults = super().default_get(fields_list)
        defaults['inspection_test_date'] = fields.Date.today()
        return defaults

    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_pressure_vessel_record_report').report_action(self)