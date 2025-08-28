from odoo import models, fields, api


class MobileCompressorInspection(models.Model):
    _name = 'mobile.compressor.inspection'
    _description = 'Mobile Compressor Daily Inspection'
    _rec_name = 'compressor_number'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Operator Information
    operator_name = fields.Char(string='Operator Name', required=True)
    compressor_number = fields.Char(string='Compressor Number', required=True)
    inspection_date = fields.Date(string='Date', default=fields.Date.context_today, required=True)
    week_ending = fields.Date(string='Week Ending')
    hour_meter_reading = fields.Float(string='Hour Meter Reading')
    compressor_type = fields.Char(string='Type')

    # Daily Inspection Items
    # External Inspection
    tyre_pressure_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    tyre_pressure_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    tyre_pressure_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    tyre_pressure_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    tyre_pressure_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    tyre_pressure_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    tyre_pressure_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    tyre_pressure_comment = fields.Text(string='Comment')

    # Wheel nuts inspection
    wheel_nuts_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    wheel_nuts_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    wheel_nuts_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    wheel_nuts_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    wheel_nuts_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    wheel_nuts_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    wheel_nuts_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    wheel_nuts_comment = fields.Text(string='Comment')

    # Grease nipples inspection
    grease_nipples_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    grease_nipples_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    grease_nipples_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    grease_nipples_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    grease_nipples_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    grease_nipples_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    grease_nipples_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    grease_nipples_comment = fields.Text(string='Comment')

    # Oil leaks inspection
    oil_leaks_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    oil_leaks_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    oil_leaks_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    oil_leaks_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    oil_leaks_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    oil_leaks_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    oil_leaks_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    oil_leaks_comment = fields.Text(string='Comment')

    # Doors/covers inspection
    doors_covers_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    doors_covers_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    doors_covers_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    doors_covers_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    doors_covers_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    doors_covers_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    doors_covers_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    doors_covers_comment = fields.Text(string='Comment')

    # Gauges inspection
    gauges_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    gauges_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    gauges_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    gauges_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    gauges_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    gauges_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    gauges_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    gauges_comment = fields.Text(string='Comment')

    # Ignition inspection
    ignition_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    ignition_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    ignition_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    ignition_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    ignition_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    ignition_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    ignition_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    ignition_comment = fields.Text(string='Comment')

    # Air couplings inspection
    air_couplings_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    air_couplings_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    air_couplings_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    air_couplings_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    air_couplings_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    air_couplings_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    air_couplings_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    air_couplings_comment = fields.Text(string='Comment')

    # Hose damage inspection
    hose_damage_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    hose_damage_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    hose_damage_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    hose_damage_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    hose_damage_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    hose_damage_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    hose_damage_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    hose_damage_comment = fields.Text(string='Comment')

    # Battery terminal inspection
    battery_terminal_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    battery_terminal_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    battery_terminal_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    battery_terminal_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    battery_terminal_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    battery_terminal_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    battery_terminal_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    battery_terminal_comment = fields.Text(string='Comment')

    # Other inspection
    other_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    other_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    other_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    other_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    other_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    other_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    other_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    other_comment = fields.Text(string='Comment')

    # Fluid Levels
    # Diesel level
    diesel_level_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    diesel_level_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    diesel_level_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    diesel_level_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    diesel_level_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    diesel_level_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    diesel_level_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    diesel_level_comment = fields.Text(string='Comment')

    # Transmission fluid level
    transmission_fluid_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    transmission_fluid_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    transmission_fluid_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    transmission_fluid_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    transmission_fluid_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    transmission_fluid_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    transmission_fluid_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    transmission_fluid_comment = fields.Text(string='Comment')

    # Engine oil level
    engine_oil_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    engine_oil_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    engine_oil_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    engine_oil_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    engine_oil_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    engine_oil_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    engine_oil_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    engine_oil_comment = fields.Text(string='Comment')

    # Breaker oil bottle level
    breaker_oil_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    breaker_oil_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    breaker_oil_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    breaker_oil_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    breaker_oil_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    breaker_oil_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    breaker_oil_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    breaker_oil_comment = fields.Text(string='Comment')

    # Battery water level
    battery_water_sun = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sun')
    battery_water_mon = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Mon')
    battery_water_tue = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Tue')
    battery_water_wed = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Wed')
    battery_water_thu = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Thu')
    battery_water_fri = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Fri')
    battery_water_sat = fields.Selection([('OK', 'OK'), ('DEF', 'DEF'), ('N/A', 'N/A')], string='Sat')
    battery_water_comment = fields.Text(string='Comment')

    # Fit for use
    fit_for_use_sun = fields.Selection([('YES', 'YES'), ('NO', 'NO')], string='Sun')
    fit_for_use_mon = fields.Selection([('YES', 'YES'), ('NO', 'NO')], string='Mon')
    fit_for_use_tue = fields.Selection([('YES', 'YES'), ('NO', 'NO')], string='Tue')
    fit_for_use_wed = fields.Selection([('YES', 'YES'), ('NO', 'NO')], string='Wed')
    fit_for_use_thu = fields.Selection([('YES', 'YES'), ('NO', 'NO')], string='Thu')
    fit_for_use_fri = fields.Selection([('YES', 'YES'), ('NO', 'NO')], string='Fri')
    fit_for_use_sat = fields.Selection([('YES', 'YES'), ('NO', 'NO')], string='Sat')

    # Signatures
    operator_signature = fields.Binary(string='Operator Signature')
    supervisor_signature = fields.Binary(string='Supervisor Signature')

    # Spot Check
    spot_check_name = fields.Char(string='Checked by Name')
    spot_check_designation = fields.Char(string='Designation')
    spot_check_date = fields.Date(string='Spot Check Date')
    spot_check_signature = fields.Binary(string='Spot Check Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    @api.model
    def create(self, vals):
        # Auto-generate sequence or add any validation logic here
        return super(MobileCompressorInspection, self).create(vals)

    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_mobile_compressor_inspection').report_action(self)