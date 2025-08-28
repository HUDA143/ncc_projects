# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class GeneralStatus(models.Model):
    _name = 'general.status'

    ncc_project_id = fields.Many2one('ncc.project.data', string="project")
    pjt_year = fields.Char(string="Year", related='ncc_project_id.pjt_year')
    month_sel = fields.Selection([('January', 'January'), ('February', 'February'), ('March', 'March'), ('April', 'April'),
                                  ('May', 'May'),  ('June', 'June'),  ('July', 'July'), ('August', 'August'),
                                  ('September', 'September'), ('October', 'October'), ('November', 'November'),
                                  ('December', 'December')
                                  ], string="Month")

    incidents_investigated = fields.Float(string="Incidents Investigated", compute="compute_incidents_investigated", store=True)
    inv_best_practice = fields.Float(string="Best Practice")
    inv_satisfactory = fields.Float(string="Satisfactory")
    inv_requires_improvement = fields.Float(string="Requires Improvement")
    completed_actions = fields.Float(string="Completed Actions", compute="compute_completed_actions", store=True)
    com_best_practice = fields.Float(string="Best Practice")
    com_satisfactory = fields.Float(string="Satisfactory")
    com_requires_improvement = fields.Float(string="Requires Improvement")
    hse_alerts = fields.Float(string="HSE Alerts")
    suggested_feedback = fields.Float(string="Suggestions/Feedback", compute="compute_suggested_feedback", store=True)
    sugg_best_practice = fields.Float(string="Best Practice")
    sugg_satisfactory = fields.Float(string="Satisfactory")
    sugg_requires_improvement = fields.Float(string="Requires Improvement")
    approx_cost_incident = fields.Float(string="Approx Cost of Every Incident ")

    @api.depends('inv_best_practice', 'inv_satisfactory', 'inv_requires_improvement')
    def compute_incidents_investigated(self):
        for rec in self:
            rec.incidents_investigated = rec.inv_best_practice + rec.inv_satisfactory + rec.inv_requires_improvement

    @api.depends('com_best_practice', 'com_satisfactory', 'com_requires_improvement')
    def compute_completed_actions(self):
        for rec in self:
            rec.completed_actions = rec.com_best_practice + rec.com_satisfactory + rec.com_requires_improvement

    @api.depends('sugg_best_practice', 'sugg_satisfactory', 'sugg_requires_improvement')
    def compute_suggested_feedback(self):
        for rec in self:
            rec.suggested_feedback = rec.sugg_best_practice + rec.sugg_satisfactory + rec.sugg_requires_improvement

    def create_incidents_investigated(self, month_month, project_id, incidents_investigated):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Incidents Investigated'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Incidents Investigated')])
         if dash:
             dash.write({month_month: incidents_investigated})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Incidents Investigated",
                     'dash_sub_title': 'Incidents Investigated',
                     month_month: incidents_investigated}
             self.env['ncc.project.dashboard'].create(vals)

    def create_inv_best_practice(self, month_month, project_id, inv_best_practice):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Incidents Investigated')])
         if dash:
             dash.write({month_month: inv_best_practice})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Best Practice",
                     'dash_sub_title': 'Incidents Investigated',
                     month_month: inv_best_practice}
             self.env['ncc.project.dashboard'].create(vals)

    def create_inv_satisfactory(self, month_month, project_id, inv_satisfactory):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Incidents Investigated')])
         if dash:
             dash.write({month_month: inv_satisfactory})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Satisfactory",
                     'dash_sub_title': 'Incidents Investigated',
                     month_month: inv_satisfactory}
             self.env['ncc.project.dashboard'].create(vals)

    def create_inv_requires_improvement(self, month_month, project_id, inv_requires_improvement):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Incidents Investigated')])
         if dash:
             dash.write({month_month: inv_requires_improvement})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Requires Improvement",
                     'dash_sub_title': 'Incidents Investigated',
                     month_month: inv_requires_improvement}
             self.env['ncc.project.dashboard'].create(vals)

    def create_completed_actions(self, month_month, project_id, completed_actions):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Completed Actions'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Completed Actions')])
         if dash:
             dash.write({month_month: completed_actions})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Completed Actions",
                     'dash_sub_title': 'Completed Actions',
                     month_month: completed_actions}
             self.env['ncc.project.dashboard'].create(vals)

    def create_com_best_practice(self, month_month, project_id, com_best_practice):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Completed Actions')])
         if dash:
             dash.write({month_month: com_best_practice})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Best Practice",
                     'dash_sub_title': 'Completed Actions',
                     month_month: com_best_practice}
             self.env['ncc.project.dashboard'].create(vals)

    def create_com_satisfactory(self, month_month, project_id, com_satisfactory):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Completed Actions')])
         if dash:
             dash.write({month_month: com_satisfactory})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Satisfactory",
                     'dash_sub_title': 'Completed Actions',
                     month_month: com_satisfactory}
             self.env['ncc.project.dashboard'].create(vals)

    def create_com_requires_improvement(self, month_month, project_id, com_requires_improvement):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Completed Actions')])
         if dash:
             dash.write({month_month: com_requires_improvement})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Requires Improvement",
                     'dash_sub_title': 'Completed Actions',
                     month_month: com_requires_improvement}
             self.env['ncc.project.dashboard'].create(vals)

    def create_hse_alerts(self, month_month, project_id, hse_alerts):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'HSE Alerts'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'HSE Alerts')])
         if dash:
             dash.write({month_month: hse_alerts})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "HSE Alerts",
                     'dash_sub_title': 'HSE Alerts',
                     month_month: hse_alerts}
             self.env['ncc.project.dashboard'].create(vals)

    def create_suggested_feedback(self, month_month, project_id, suggested_feedback):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Suggestions/Feedback'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Suggestions/Feedback')])
         if dash:
             dash.write({month_month: suggested_feedback})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Suggestions/Feedback",
                     'dash_sub_title': 'Suggestions/Feedback',
                     month_month: suggested_feedback}
             self.env['ncc.project.dashboard'].create(vals)

    def create_sugg_best_practice(self, month_month, project_id, sugg_best_practice):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Suggestions/Feedback')])
         if dash:
             dash.write({month_month: sugg_best_practice})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Best Practice",
                     'dash_sub_title': 'Suggestions/Feedback',
                     month_month: sugg_best_practice}
             self.env['ncc.project.dashboard'].create(vals)

    def create_sugg_satisfactory(self, month_month, project_id, sugg_satisfactory):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Suggestions/Feedback')])
         if dash:
             dash.write({month_month: sugg_satisfactory})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Satisfactory",
                     'dash_sub_title': 'Suggestions/Feedback',
                     month_month: sugg_satisfactory}
             self.env['ncc.project.dashboard'].create(vals)

    def create_sugg_requires_improvementy(self, month_month, project_id, sugg_requires_improvement):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Suggestions/Feedback')])
         if dash:
             dash.write({month_month: sugg_requires_improvement})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Requires Improvement",
                     'dash_sub_title': 'Suggestions/Feedback',
                     month_month: sugg_requires_improvement}
             self.env['ncc.project.dashboard'].create(vals)

    def create_approx_cost_incident(self, month_month, project_id, approx_cost_incident):
         dash = self.env['ncc.project.dashboard'].search(
             [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'General Status'),
              ('dashboard_title', '=', 'Approx Cost of Every Incident '), ('pjt_year', '=', self.pjt_year),
              ('dash_sub_title', '=', 'Approx Cost of Every Incident ')])
         if dash:
             dash.write({month_month: approx_cost_incident})
         else:
             vals = {'ncc_project_id': project_id.id,
                     'dash_main_title': 'General Status',
                     'dashboard_title': "Approx Cost of Every Incident ",
                     'dash_sub_title': 'Approx Cost of Every Incident ',
                     month_month: approx_cost_incident}
             self.env['ncc.project.dashboard'].create(vals)


    def create_general_status(self,month_month):
        for res in self:
            res.create_incidents_investigated(month_month, res.ncc_project_id, res.incidents_investigated)
            res.create_incidents_investigated(month_month, res.ncc_project_id, res.inv_best_practice)
            res.create_inv_satisfactory(month_month, res.ncc_project_id, res.inv_satisfactory)
            res.create_inv_requires_improvement(month_month, res.ncc_project_id, res.inv_requires_improvement)

            res.create_completed_actions(month_month, res.ncc_project_id, res.completed_actions)
            res.create_com_best_practice(month_month, res.ncc_project_id, res.com_best_practice)
            res.create_com_satisfactory(month_month, res.ncc_project_id, res.com_satisfactory)
            res.create_com_requires_improvement(month_month, res.ncc_project_id, res.com_requires_improvement)

            res.create_hse_alerts(month_month, res.ncc_project_id, res.hse_alerts)

            res.create_suggested_feedback(month_month, res.ncc_project_id, res.suggested_feedback)
            res.create_sugg_best_practice(month_month, res.ncc_project_id, res.sugg_best_practice)
            res.create_sugg_satisfactory(month_month, res.ncc_project_id, res.sugg_satisfactory)

            res.create_approx_cost_incident(month_month, res.ncc_project_id, res.approx_cost_incident)


    def create_update_general_status(self):
        for res in self:
            if res.month_sel == 'January':
                month_month = 'january_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'February':
                month_month = 'february_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'March':
                month_month = 'march_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'April':
                month_month = 'april_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'May':
                month_month = 'may_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'June':
                month_month = 'june_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'July':
                month_month = 'july_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'August':
                month_month = 'august_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'September':
                month_month = 'september_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'October':
                month_month = 'october_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'November':
                month_month = 'november_month'
                res.create_general_status(month_month)
            elif res.month_sel == 'December':
                month_month = 'december_month'
                res.create_general_status(month_month)
