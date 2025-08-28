# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class ReactiveIndicators(models.Model):
    _name = 'reactive.indicators'

    ncc_project_id = fields.Many2one('ncc.project.data', string="project")
    pjt_year = fields.Char(string="Year", related='ncc_project_id.pjt_year')
    month_sel = fields.Selection([('January', 'January'), ('February', 'February'), ('March', 'March'), ('April', 'April'),
                                  ('May', 'May'),  ('June', 'June'),  ('July', 'July'), ('August', 'August'),
                                  ('September', 'September'), ('October', 'October'), ('November', 'November'),
                                  ('December', 'December')
                                  ],string="Month")

    environmental_incidents = fields.Float(string="Enviromental Incidents")
    nearmiss = fields.Float(string="Nearmiss")
    dangerous_occur = fields.Float(string="Dangerous Occurrences")
    mvi = fields.Float(string="MVI")
    property_damage = fields.Float(string="Property Damage")
    first_aid_cases = fields.Float(string="First Aid Cases")
    medical_treatment_cases = fields.Float(string="Medical Treatment Case")
    restricted_workday_cases = fields.Float(string="Restricted Work Day Case")
    lost_workday = fields.Float(string="Lost Work Days")
    owr_lti = fields.Float(string="OWR - LTI")
    wr_lti = fields.Float(string="WR - LTI")
    fatal = fields.Float(string="Fatal ")

    def create_environmental_incidents(self,month_month, project_id, environmental_incidents):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Enviromental Incidents'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: environmental_incidents})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Enviromental Incidents",
                    month_month: environmental_incidents}
            self.env['ncc.project.dashboard'].create(vals)

    def create_environmental_incidents(self,month_month, project_id, environmental_incidents):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Enviromental Incidents'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: environmental_incidents})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Enviromental Incidents",
                    month_month: environmental_incidents}
            self.env['ncc.project.dashboard'].create(vals)

    def create_nearmiss(self,month_month, project_id, nearmiss):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Nearmiss'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: nearmiss})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Nearmiss",
                    month_month: nearmiss}
            self.env['ncc.project.dashboard'].create(vals)

    def create_dangerous_occur(self,month_month, project_id, dangerous_occur):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Dangerous Occurrences'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: dangerous_occur})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Dangerous Occurrences",
                    month_month: dangerous_occur}
            self.env['ncc.project.dashboard'].create(vals)

    def create_dangerous_occur(self,month_month, project_id, dangerous_occur):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Dangerous Occurrences'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: dangerous_occur})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Dangerous Occurrences",
                    month_month: dangerous_occur}
            self.env['ncc.project.dashboard'].create(vals)

    def create_mvi(self,month_month, project_id, mvi):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'MVI'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: mvi})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "MVI",
                    month_month: mvi}
            self.env['ncc.project.dashboard'].create(vals)

    def create_property_damage(self,month_month, project_id, property_damage):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Property Damage'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: property_damage})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Property Damage",
                    month_month: property_damage}
            self.env['ncc.project.dashboard'].create(vals)

    def create_first_aid_cases(self,month_month, project_id, first_aid_cases):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'First Aid Cases'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: first_aid_cases})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "First Aid Cases",
                    month_month: first_aid_cases}
            self.env['ncc.project.dashboard'].create(vals)

    def create_medical_treatment_cases(self,month_month, project_id, medical_treatment_cases):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Medical Treatment Case'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: medical_treatment_cases})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Medical Treatment Case",
                    month_month: medical_treatment_cases}
            self.env['ncc.project.dashboard'].create(vals)

    def create_restricted_workday_cases(self,month_month, project_id, restricted_workday_cases):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Restricted Work Day Case'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: restricted_workday_cases})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Restricted Work Day Case",
                    month_month: restricted_workday_cases}
            self.env['ncc.project.dashboard'].create(vals)

    def create_lost_workday(self,month_month, project_id, lost_workday):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Lost Work Days'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: lost_workday})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Lost Work Days",
                    month_month: lost_workday}
            self.env['ncc.project.dashboard'].create(vals)

    def create_owr_lti(self,month_month, project_id, owr_lti):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'OWR - LTI'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: owr_lti})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "OWR - LTI",
                    month_month: owr_lti}
            self.env['ncc.project.dashboard'].create(vals)

    def create_wr_lti(self,month_month, project_id, wr_lti):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'WR - LTI'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: wr_lti})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "WR - LTI",
                    month_month: wr_lti}
            self.env['ncc.project.dashboard'].create(vals)

    def create_fatal(self,month_month, project_id, fatal):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Reactive Indicators'),
             ('dashboard_title', '=', 'Fatal'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: fatal})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Reactive Indicators',
                    'dashboard_title': "Fatal",
                    month_month: fatal}
            self.env['ncc.project.dashboard'].create(vals)




    def create_reactive_indicator(self, month_month):
        for rec in self:
            rec.create_environmental_incidents(month_month, rec.ncc_project_id, rec.environmental_incidents)
            rec.create_nearmiss(month_month, rec.ncc_project_id, rec.nearmiss)
            rec.create_dangerous_occur(month_month, rec.ncc_project_id, rec.dangerous_occur)
            rec.create_mvi(month_month, rec.ncc_project_id, rec.mvi)
            rec.create_property_damage(month_month, rec.ncc_project_id, rec.property_damage)
            rec.create_first_aid_cases(month_month, rec.ncc_project_id, rec.first_aid_cases)
            rec.create_medical_treatment_cases(month_month, rec.ncc_project_id, rec.medical_treatment_cases)
            rec.create_restricted_workday_cases(month_month, rec.ncc_project_id, rec.restricted_workday_cases)
            rec.create_lost_workday(month_month, rec.ncc_project_id, rec.lost_workday)
            rec.create_owr_lti(month_month, rec.ncc_project_id, rec.owr_lti)
            rec.create_wr_lti(month_month, rec.ncc_project_id, rec.wr_lti)
            rec.create_fatal(month_month, rec.ncc_project_id, rec.fatal)

    def create_update_reactive_dashboard(self):
        for res in self:
            if res.month_sel == 'January':
                month_month = 'january_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'February':
                month_month = 'february_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'March':
                month_month = 'march_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'April':
                month_month = 'april_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'May':
                month_month = 'may_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'June':
                month_month = 'june_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'July':
                month_month = 'july_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'August':
                month_month = 'august_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'September':
                month_month = 'september_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'October':
                month_month = 'october_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'November':
                month_month = 'november_month'
                res.create_reactive_indicator(month_month)
            elif res.month_sel == 'December':
                month_month = 'december_month'
                res.create_reactive_indicator(month_month)