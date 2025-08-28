# models/electrical_inspection.py

from odoo import models, fields, api


class ElectricalInspection(models.Model):
    _name = 'electrical.inspection'
    _description = 'Portable Electrical Equipment Inspection'



    operating_area = fields.Char(string='Operating Area')
    department = fields.Char(string='Department')
    project_name = fields.Char(string='Project Name', required=True)
    contractor_name = fields.Char(string='Contractor Name')
    project_type = fields.Char(string='Project Type')
    contract_no = fields.Char(string='Contract No.')
    inspection_date = fields.Date(string='Inspection Date', default=fields.Date.today)
    equipment_type = fields.Selection([
        ('computer', 'Computer (Laptop/Desktop)'),
        ('drill', 'Drill Machine'),
        ('grinder', 'Electrical Grinding Machine'),
        ('wood_cutter', 'Electrical Wood Cutting Machine'),
        ('jig_saw', 'Handheld Jig Saw'),
        ('screw_gun', 'Screw Gun'),
        ('power_panel', 'Temporary Electrical Power Panel Board'),
    ], string='Equipment Type', required=True)

    # Common fields for all equipment types
    id_no = fields.Char(string='ID Number')
    location = fields.Char(string='Location/Department/Company')
    safe_guard = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Safe Guard')
    condition_of_body = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Condition of Body (casing, fittings, handle)')
    double_insulation = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Double Insulation of Equipment & Cord')
    fittings_cord = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Fittings of Cord-Equipment & Plug/Socket (sheath)')
    switches_condition = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Availability/Conditions of Switches')
    ergonomically_comfortable = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Ergonomically Comfortable for the User')
    earth_provision = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Provision of Earth Wire/Grounding')
    other_comments = fields.Text(string='Other (specify)')
    status = fields.Selection([
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ], string='Accepted/Rejected')

    # Equipment-specific fields
    equipment_nameplate = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Equipment Nameplate and Voltage Rating is Readable')
    availability_conditions = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Availability/Conditions of Blade, Drill Bit, Key')
    loto_applied = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='LOTO is Applied')
    electrical_signages = fields.Selection([
        ('ok', 'OK'),
        ('not', 'NOT'),
        ('elm', 'ELM'),
        ('rep', 'REP'),
        ('na', 'N/A'),
    ], string='Availability of Electrical Signages')

    # Safety personnel information
    safety_officer_id = fields.Many2one('res.users', string='Safety Officer')
    safety_officer_signature = fields.Binary(string='Safety Officer Signature')
    site_manager_id = fields.Many2one('res.users', string='Site Manager')
    site_manager_signature = fields.Binary(string='Site Manager Signature')

    # Correction report fields
    correction_report_ids = fields.One2many('electrical.inspection.correction', 'inspection_id',
                                            string='Correction Reports')

    # Comments
    comments = fields.Text(string='Comments')

    # Before/After photos
    before_photo = fields.Binary(string='Before Photo')
    after_photo = fields.Binary(string='After Photo')

    image_1 = fields.Binary(attachment=True)

    image_2 = fields.Binary(attachment=True)

    image_3 = fields.Binary(attachment=True)

    image_4 = fields.Binary(attachment=True)
    general_comments_1 = fields.Text(string='General Comments')


    def action_pdf_report(self):
        self.ensure_one()
        return self.env.ref('ohs_procedure.action_report_electrical_inspection').report_action(self)


class ElectricalInspectionCorrection(models.Model):
    _name = 'electrical.inspection.correction'
    _description = 'Inspection Correction Report'

    inspection_id = fields.Many2one('electrical.inspection', string='Inspection')
    safety_observation = fields.Text(string='Safety Observation')
    action_taken = fields.Text(string='Action Taken')
    before_photo = fields.Binary(string='Before Photo')
    after_photo = fields.Binary(string='After Photo')
    corrected_by = fields.Many2one('res.users', string='Corrected By')
    correction_date = fields.Date(string='Correction Date')

