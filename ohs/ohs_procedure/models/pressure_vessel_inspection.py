from odoo import models, fields, api


class PressureVesselInspection(models.Model):
    _name = 'pressure.vessel.inspection'
    _description = 'Pressure Vessel (Gas & Air) Inspection'
    _rec_name = 'vessel_id'

    # Header Information
    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name')
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')

    # Vessel Information
    vessel_id = fields.Char(string='Pressure Vessel ID NO', required=True)
    content_gas_air = fields.Selection([
        ('oxygen', 'Oxygen'),
        ('acetylene', 'Acetylene'),
        ('nitrogen', 'Nitrogen'),
        ('argon', 'Argon'),
        ('co2', 'CO2'),
        ('compressed_air', 'Compressed Air'),
        ('other', 'Other')
    ], string='Content (GAS/AIR)', required=True)
    content_other = fields.Char(string='Other Content')
    color_code = fields.Char(string='Pressure Vessel Color Code')

    # Monthly Inspection Results
    jan_result = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
        ('c', 'C'),
        # Cylinders
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'),
        # Regulators
        ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        # Flash Back Arrestor
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'),
        # Goggles
        ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        # Hoses
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        # Torches, Nozzles, and Flame Lighters
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        # Cylinder Trolley
        ('ct', 'CT')
    ], string='JAN', default='ok')

    feb_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='FEB', default='ok')

    mar_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='MAR', default='ok')

    apr_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='APR', default='ok')

    may_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='MAY', default='ok')

    jun_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='JUN', default='ok')

    jul_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='JUL', default='ok')

    aug_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='AUG', default='ok')

    sep_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='SEP', default='ok')

    oct_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='OCT', default='ok')

    nov_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='NOV', default='ok')

    dec_result = fields.Selection([
        ('ok', 'OK'), ('not', 'NOT'), ('elm', 'ELM'), ('rep', 'REP'), ('na', 'N/A'), ('c', 'C'),
        ('c1', 'C1'), ('c2', 'C2'), ('c3', 'C3'), ('c4', 'C4'), ('r1', 'R1'), ('r2', 'R2'), ('r3', 'R3'), ('r4', 'R4'),
        ('f1', 'F1'), ('f2', 'F2'), ('f3', 'F3'), ('g1', 'G1'), ('g2', 'G2'), ('g3', 'G3'),
        ('h1', 'H1'), ('h2', 'H2'), ('h3', 'H3'), ('h4', 'H4'), ('h5', 'H5'), ('h6', 'H6'),
        ('t1', 'T1'), ('t2', 'T2'), ('t3', 'T3'), ('t4', 'T4'), ('t5', 'T5'), ('t6', 'T6'), ('t7', 'T7'), ('t8', 'T8'),
        ('ct', 'CT')
    ], string='DEC', default='ok')

    # Inspector Information per month
    jan_date = fields.Date(string='Jan Inspection Date')
    jan_inspector = fields.Char(string='Jan Inspector Name')
    jan_signature = fields.Binary(string='Jan Inspector Signature')

    feb_date = fields.Date(string='Feb Inspection Date')
    feb_inspector = fields.Char(string='Feb Inspector Name')
    feb_signature = fields.Binary(string='Feb Inspector Signature')

    mar_date = fields.Date(string='Mar Inspection Date')
    mar_inspector = fields.Char(string='Mar Inspector Name')
    mar_signature = fields.Binary(string='Mar Inspector Signature')

    apr_date = fields.Date(string='Apr Inspection Date')
    apr_inspector = fields.Char(string='Apr Inspector Name')
    apr_signature = fields.Binary(string='Apr Inspector Signature')

    may_date = fields.Date(string='May Inspection Date')
    may_inspector = fields.Char(string='May Inspector Name')
    may_signature = fields.Binary(string='May Inspector Signature')

    jun_date = fields.Date(string='Jun Inspection Date')
    jun_inspector = fields.Char(string='Jun Inspector Name')
    jun_signature = fields.Binary(string='Jun Inspector Signature')

    jul_date = fields.Date(string='Jul Inspection Date')
    jul_inspector = fields.Char(string='Jul Inspector Name')
    jul_signature = fields.Binary(string='Jul Inspector Signature')

    aug_date = fields.Date(string='Aug Inspection Date')
    aug_inspector = fields.Char(string='Aug Inspector Name')
    aug_signature = fields.Binary(string='Aug Inspector Signature')

    sep_date = fields.Date(string='Sep Inspection Date')
    sep_inspector = fields.Char(string='Sep Inspector Name')
    sep_signature = fields.Binary(string='Sep Inspector Signature')

    oct_date = fields.Date(string='Oct Inspection Date')
    oct_inspector = fields.Char(string='Oct Inspector Name')
    oct_signature = fields.Binary(string='Oct Inspector Signature')

    nov_date = fields.Date(string='Nov Inspection Date')
    nov_inspector = fields.Char(string='Nov Inspector Name')
    nov_signature = fields.Binary(string='Nov Inspector Signature')

    dec_date = fields.Date(string='Dec Inspection Date')
    dec_inspector = fields.Char(string='Dec Inspector Name')
    dec_signature = fields.Binary(string='Dec Inspector Signature')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')

    # Correction Reports
    correction_report_ids = fields.One2many('pressure.vessel.correction.report', 'inspection_id',
                                            string='Correction Reports')

    year = fields.Integer(string='Year', default=lambda self: fields.Date.context_today(self).year)

    _sql_constraints = [
        ('unique_vessel_year', 'unique(vessel_id, year)', 'Vessel can only have one inspection per year!')
    ]

    def action_print_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_pressure_vessel_inspection').report_action(self)


class PressureVesselCorrectionReport(models.Model):
    _name = 'pressure.vessel.correction.report'
    _description = 'Pressure Vessel Correction Report'

    inspection_id = fields.Many2one('pressure.vessel.inspection', string='Inspection', ondelete='cascade')

    # Inspection Report Details
    inspection_report_date = fields.Date(string='Inspection Report Date')
    inspected_by = fields.Char(string='Inspected by')
    inspector_signature = fields.Binary(string='Inspector Signature')

    # Correction Report Details
    correction_report_date = fields.Date(string='Correction Report Date')
    corrected_by = fields.Char(string='Corrected by')
    corrector_signature = fields.Binary(string='Corrector Signature')

    # Before/After Photos
    before_photo = fields.Binary(string='Before Photo')
    after_photo = fields.Binary(string='After Photo')

    # Safety Observations and Actions
    safety_observation = fields.Text(string='Safety Observation')
    action_taken = fields.Text(string='Action Taken')

    sequence = fields.Integer(string='Sequence', default=1)