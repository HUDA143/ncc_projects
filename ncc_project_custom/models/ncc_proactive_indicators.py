# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class ProactiveIndicators(models.Model):
    _name = 'proactive.indicators'

    ncc_project_id = fields.Many2one('ncc.project.data', string="project")
    pjt_year = fields.Char(string="Year", related='ncc_project_id.pjt_year')
    month_sel = fields.Selection([('January', 'January'), ('February', 'February'), ('March', 'March'), ('April', 'April'),
                                  ('May', 'May'),  ('June', 'June'),  ('July', 'July'), ('August', 'August'),
                                  ('September', 'September'), ('October', 'October'), ('November', 'November'),
                                  ('December', 'December')
                                  ],string="Month")

    @api.depends('best_practice','satisfactory','requires_improvement')
    def compute_safety_inductions(self):
        for rec in self:
            rec.safety_inductions = rec.best_practice + rec.satisfactory + rec.requires_improvement

    @api.depends('task_best_practice', 'task_satisfactory', 'task_req_improvement')
    def compute_specific_training(self):
        for rec in self:
            rec.task_specific_training = rec.task_best_practice + rec.task_satisfactory + rec.task_req_improvement

    @api.depends('pre_task_best_practice', 'pre_task_satisfactory', 'pre_task_req_improvement')
    def compute_pre_task_meeting(self):
        for rec in self:
            rec.pre_task_meeting = rec.pre_task_best_practice + rec.pre_task_satisfactory + rec.pre_task_req_improvement

    @api.depends('ohs_best_practice', 'ohs_satisfactory', 'ohs_req_improvement')
    def compute_ohs_meeting(self):
        for rec in self:
            rec.ohs_meeting = rec.ohs_best_practice + rec.ohs_satisfactory + rec.ohs_req_improvement

    @api.depends('ohs_insp_best_practice', 'ohs_insp_satisfactory', 'ohs_insp_req_improvement')
    def compute_ohs_inspections(self):
        for rec in self:
            rec.ohs_meeting = rec.ohs_insp_best_practice + rec.ohs_insp_satisfactory + rec.ohs_insp_req_improvement

    @api.depends('ohs_insp_best_practice', 'ohs_insp_satisfactory', 'ohs_insp_req_improvement')
    def compute_ohs_inspections(self):
        for rec in self:
            rec.ohs_inspections = rec.ohs_insp_best_practice + rec.ohs_insp_satisfactory + rec.ohs_insp_req_improvement

    @api.depends('observ_best_practice', 'observ_satisfactory', 'observ_req_improvement')
    def compute_observations_total(self):
        for rec in self:
            rec.observations_total = rec.observ_best_practice + rec.observ_satisfactory + rec.observ_req_improvement

    @api.depends('observ_open', 'observ_close')
    def compute_observations_status(self):
        for rec in self:
            rec.observations_status = rec.observ_close + rec.observ_open

    @api.depends('stop_work_wps3', 'stop_work_wps4', 'stop_work_wps5')
    def compute_stop_work(self):
        for rec in self:
            rec.stop_work_total = rec.stop_work_wps3 + rec.stop_work_wps4 + rec.stop_work_wps5

    @api.depends('change_work_wps1', 'change_work_wps2', 'change_work_wps3', 'change_work_wps4', 'change_work_wps5')
    def compute_change_work(self):
        for rec in self:
            rec.change_work_total = rec.change_work_wps1 + rec.change_work_wps2 + rec.change_work_wps3 + rec.change_work_wps4 + rec.change_work_wps5

    @api.depends('stop_work_status_wps3', 'stop_work_status_wps4', 'stop_work_status_wps5')
    def compute_stop_work_status(self):
        for rec in self:
            rec.stop_work_status_total = rec.stop_work_status_wps3 + rec.stop_work_status_wps4 + rec.stop_work_status_wps5

    @api.depends('change_work_status_wps1', 'change_work_status_wps2', 'change_work_status_wps3', 'change_work_status_wps4', 'change_work_status_wps5')
    def compute_change_work_status(self):
        for rec in self:
            rec.change_work_status_total = rec.change_work_status_wps1 + rec.change_work_status_wps2 + rec.change_work_status_wps3 + rec.change_work_status_wps4 + rec.change_work_status_wps5

    @api.depends('review_best_practice', 'review_satisfactory', 'review_req_improvement')
    def compute_ms_review_update(self):
        for rec in self:
            rec.ms_review_update = rec.review_best_practice + rec.review_satisfactory + rec.review_req_improvement

    @api.depends('subcon_best_practice', 'subcon_satisfactory', 'subcon_req_improvement')
    def compute_subcon_vendor_prequalif(self):
        for rec in self:
            rec.subcon_vendor_prequalif = rec.subcon_best_practice + rec.subcon_satisfactory + rec.subcon_req_improvement

    @api.depends('subcon_ohs_best_practice', 'subcon_ohs_satisfactory', 'subcon_ohs_req_improvement')
    def compute_subcon_ohs_performance(self):
        for rec in self:
            rec.subcon_ohs_performance = rec.subcon_ohs_best_practice + rec.subcon_ohs_satisfactory + rec.subcon_ohs_req_improvement

    @api.depends('vehicle_total', 'equipment_total')
    def compute_vehicle_equipment(self):
        for rec in self:
            rec.vehicle_equipment = rec.vehicle_total + rec.equipment_total

    safety_inductions = fields.Float(string="Safety Inductions - Total", compute="compute_safety_inductions", store=True)
    best_practice = fields.Float(string="Best Practice")
    satisfactory = fields.Float(string="Satisfactory")
    requires_improvement = fields.Float(string="Requires Improvement")

    task_specific_training = fields.Float(string="Task Specific Trainings - Total", compute="compute_specific_training", store=True)
    task_best_practice = fields.Float(string="Best Practice")
    task_satisfactory = fields.Float(string="Satisfactory")
    task_req_improvement = fields.Float(string="Requires Improvement")

    pre_task_meeting = fields.Float(string="Pre-Task Meeting - Total", compute="compute_pre_task_meeting", store=True)
    pre_task_best_practice = fields.Float(string="Pre-Task")
    pre_task_satisfactory = fields.Float(string="Satisfactory")
    pre_task_req_improvement = fields.Float(string="Requires Improvement")

    ohs_meeting = fields.Float(string="OHS Meetings Total", compute="compute_ohs_meeting", store=True)
    ohs_best_practice = fields.Float(string="Best Practice")
    ohs_satisfactory = fields.Float(string="Satisfactory")
    ohs_req_improvement = fields.Float(string="Requires Improvement")

    ohs_inspections = fields.Float(string="OHS Inspections - Total", compute="compute_ohs_inspections", store=True)
    ohs_insp_best_practice = fields.Float(string="Best Practice")
    ohs_insp_satisfactory = fields.Float(string="Satisfactory")
    ohs_insp_req_improvement = fields.Float(string="Requires Improvement")

    leadership_site_visit = fields.Float(string="Leadership Site Visits (PM/CM)")
    leadership_site_target = fields.Float(string="Target")
    leadership_site_archieved = fields.Float(string="Achieved")

    ohs_audits = fields.Float(string="OHS Audits - Total ")
    ohs_internal = fields.Float(string="Internal")
    ohs_audits_best_practice = fields.Float(string="Best Practice")
    ohs_audits_satisfactory = fields.Float(string="Satisfactory")
    ohs_audits_req_improvement = fields.Float(string="Requires Improvement")
    major_non_conformity = fields.Float(string="Major - Nonconformity")
    minor_non_conformity = fields.Float(string="Minor - Nonconformity")
    oppor_improvement = fields.Float(string="Opportunity for Improvement")

    ohs_external = fields.Float(string="External")
    major_nonconformity = fields.Float(string="Major - Nonconformity")
    minor_nonconformity = fields.Float(string="Minor - Nonconformity")
    ext_oppor_improvement = fields.Float(string="Opportunity for Improvement")

    observations_total = fields.Float(string="Observations - Total", compute="compute_observations_total", store=True)
    observ_best_practice = fields.Float(string="Best Practice")
    observ_satisfactory = fields.Float(string="Satisfactory")
    observ_req_improvement = fields.Float(string="Requires Improvement")
    observ_wps1 = fields.Float(string="WPS 1")
    observ_wps2 = fields.Float(string="WPS 2")
    observ_wps3 = fields.Float(string="WPS 3")
    observ_wps4 = fields.Float(string="WPS 4")
    observ_wps5 = fields.Float(string="WPS 5")

    observations_status = fields.Float(string="Observations - Status", compute="compute_observations_status", store=True)
    observ_open = fields.Float(string="Open")
    observ_close = fields.Float(string="Close")

    stop_work_total = fields.Float(string="Stop Work - Total", compute="compute_stop_work", store=True)
    stop_work_wps3 = fields.Float(string="WPS 3")
    stop_work_wps4 = fields.Float(string="WPS 4")
    stop_work_wps5 = fields.Float(string="WPS 5")

    change_work_total = fields.Float(string="Change Work - Total", compute="compute_change_work", store=True)
    change_work_wps1 = fields.Float(string="WPS 1")
    change_work_wps2 = fields.Float(string="WPS 2")
    change_work_wps3 = fields.Float(string="WPS 3")
    change_work_wps4 = fields.Float(string="WPS 4")
    change_work_wps5 = fields.Float(string="WPS 5")

    stop_work_status_total = fields.Float(string="Stop Work Compliance Action Status - Total", compute="compute_stop_work_status", store=True)
    stop_work_status_wps3 = fields.Float(string="WPS 3")
    stop_work_status_wps4 = fields.Float(string="WPS 4")
    stop_work_status_wps5 = fields.Float(string="WPS 5")

    change_work_status_total = fields.Float(string="Change Work Compliance Action Status - Total", compute="compute_change_work_status", store=True)
    change_work_status_wps1 = fields.Float(string="WPS 1")
    change_work_status_wps2 = fields.Float(string="WPS 2")
    change_work_status_wps3 = fields.Float(string="WPS 3")
    change_work_status_wps4 = fields.Float(string="WPS 4")
    change_work_status_wps5 = fields.Float(string="WPS 5")

    ms_review_update = fields.Float(string="RA/MS Review and Update", compute="compute_ms_review_update", store=True)
    review_best_practice = fields.Float(string="Best Practice")
    review_satisfactory = fields.Float(string="Satisfactory")
    review_req_improvement = fields.Float(string="Requires Improvement")

    subcon_vendor_prequalif = fields.Float(string="Subcon/Vendor Prequalifications", compute="compute_subcon_vendor_prequalif", store=True)
    subcon_best_practice = fields.Float(string="Best Practice")
    subcon_satisfactory = fields.Float(string="Satisfactory")
    subcon_req_improvement = fields.Float(string="Requires Improvement")

    subcon_ohs_performance = fields.Float(string="Subcon OHS Performance", compute="compute_subcon_ohs_performance", store=True)
    subcon_ohs_best_practice = fields.Float(string="Best Practice")
    subcon_ohs_satisfactory = fields.Float(string="Satisfactory")
    subcon_ohs_req_improvement = fields.Float(string="Requires Improvement")

    vehicle_equipment = fields.Float(string="Vehicles and Equipment", compute="compute_vehicle_equipment", store=True)
    vehicle_total = fields.Float(string="Vehicle - Total")
    equipment_total = fields.Float(string="Equipment - Total")
    vehicle_recognitions = fields.Float(string="Recognitions")
    mock_drills = fields.Float(string="Mock Drills")
    safety_initiatives = fields.Float(string="Safety Initiatives")
    campaigns = fields.Float(string="Campaigns")
    client_recognitions = fields.Float(string="Client Recognitions")

    def create_safety_inductions(self, month_month, project_id, safety_inductions):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dash_sub_title', '=', 'Safety Inductions - Total'),
             ('dashboard_title', '=', 'Safety Inductions - Total'), ('pjt_year', '=', self.pjt_year)])
        if dash:
            dash.write({month_month: safety_inductions})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Safety Inductions - Total",
                    'dash_sub_title': 'Safety Inductions - Total',
                    month_month: safety_inductions}
            self.env['ncc.project.dashboard'].create(vals)

    def create_best_practice(self, month_month, project_id, best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Safety Inductions - Total')])
        if dash:
            dash.write({month_month: best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'Safety Inductions - Total',
                    month_month: best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_satisfactory(self, month_month, project_id, satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Safety Inductions - Total')])
        if dash:
            dash.write({month_month: satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'Safety Inductions - Total',
                    month_month: satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_requires_improvement(self,month_month, project_id, requires_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Safety Inductions - Total')])
        if dash:
            dash.write({month_month: requires_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'Safety Inductions - Total',
                    month_month: requires_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_task_specific_training(self,month_month, project_id, task_specific_training):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Task Specific Trainings - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Task Specific Trainings - Total')])
        if dash:
            dash.write({month_month: task_specific_training})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Task Specific Trainings - Total",
                    'dash_sub_title': 'Task Specific Trainings - Total',
                    month_month: task_specific_training}
            self.env['ncc.project.dashboard'].create(vals)

    def create_task_best_practice(self,month_month, project_id, task_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Task Specific Trainings - Total')])
        if dash:
            dash.write({month_month: task_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'Task Specific Trainings - Total',
                    month_month: task_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_task_satisfactory(self,month_month, project_id, task_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Task Specific Trainings - Total')])
        if dash:
            dash.write({month_month: task_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'Task Specific Trainings - Total',
                    month_month: task_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_task_req_improvement(self,month_month, project_id, task_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Task Specific Trainings - Total')])
        if dash:
            dash.write({month_month: task_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'Task Specific Trainings - Total',
                    month_month: task_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_pre_task_meeting(self,month_month, project_id, pre_task_meeting):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Pre-Task Meeting - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Pre-Task Meeting - Total')])
        if dash:
            dash.write({month_month: pre_task_meeting})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Pre-Task Meeting - Total",
                    'dash_sub_title': 'Pre-Task Meeting - Total',
                    month_month: pre_task_meeting}
            self.env['ncc.project.dashboard'].create(vals)

    def create_pre_task_best_practice(self, month_month, project_id, pre_task_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Pre-Task Meeting - Total')])
        if dash:
            dash.write({month_month: pre_task_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'Pre-Task Meeting - Total',
                    month_month: pre_task_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_pre_task_satisfactory(self, month_month, project_id, pre_task_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Pre-Task Meeting - Total')])
        if dash:
            dash.write({month_month: pre_task_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'Pre-Task Meeting - Total',
                    month_month: pre_task_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_pre_task_req_improvement(self, month_month, project_id, pre_task_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Pre-Task Meeting - Total')])
        if dash:
            dash.write({month_month: pre_task_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'Pre-Task Meeting - Total',
                    month_month: pre_task_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_meeting(self, month_month, project_id, ohs_meeting):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'OHS Meetings Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Meetings Total')])
        if dash:
            dash.write({month_month: ohs_meeting})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "OHS Meetings Total",
                    'dash_sub_title': 'OHS Meetings Total',
                    month_month: ohs_meeting}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_best_practice(self, month_month, project_id, ohs_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Meetings Total')])
        if dash:
            dash.write({month_month: ohs_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'OHS Meetings Total',
                    month_month: ohs_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_satisfactory(self, month_month, project_id, ohs_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Meetings Total')])
        if dash:
            dash.write({month_month: ohs_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'OHS Meetings Total',
                    month_month: ohs_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_req_improvement(self, month_month, project_id, ohs_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Meetings Total')])
        if dash:
            dash.write({month_month: ohs_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'OHS Meetings Total',
                    month_month: ohs_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_inspections(self, month_month, project_id, ohs_inspections):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'OHS Inspections - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Inspections - Total')])
        if dash:
            dash.write({month_month: ohs_inspections})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "OHS Inspections - Total",
                    'dash_sub_title': 'OHS Inspections - Total',
                    month_month: ohs_inspections}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_insp_best_practice(self, month_month, project_id, ohs_insp_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Inspections - Total')])
        if dash:
            dash.write({month_month: ohs_insp_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'OHS Inspections - Total',
                    month_month: ohs_insp_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_insp_satisfactory(self, month_month, project_id, ohs_insp_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Inspections - Total')])
        if dash:
            dash.write({month_month: ohs_insp_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'OHS Inspections - Total',
                    month_month: ohs_insp_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_insp_req_improvement(self, month_month, project_id, ohs_insp_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Inspections - Total')])
        if dash:
            dash.write({month_month: ohs_insp_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'OHS Inspections - Total',
                    month_month: ohs_insp_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_leadership_site_visit(self, month_month, project_id, leadership_site_visit):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Leadership Site Visits (PM/CM)'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Leadership Site Visits (PM/CM)')])
        if dash:
            dash.write({month_month: leadership_site_visit})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Leadership Site Visits (PM/CM)",
                    'dash_sub_title': 'Leadership Site Visits (PM/CM)',
                    month_month: leadership_site_visit}
            self.env['ncc.project.dashboard'].create(vals)

    def create_leadership_site_target(self, month_month, project_id, leadership_site_target):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Target'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Leadership Site Visits (PM/CM)')])
        if dash:
            dash.write({month_month: leadership_site_target})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Target",
                    'dash_sub_title': 'Leadership Site Visits (PM/CM)',
                    month_month: leadership_site_target}
            self.env['ncc.project.dashboard'].create(vals)

    def create_leadership_site_archieved(self, month_month, project_id, leadership_site_archieved):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Achieved'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Leadership Site Visits (PM/CM)')])
        if dash:
            dash.write({month_month: leadership_site_archieved})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Achieved",
                    'dash_sub_title': 'Leadership Site Visits (PM/CM)',
                    month_month: leadership_site_archieved}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_audits(self, month_month, project_id, ohs_audits):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'OHS Audits - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: ohs_audits})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "OHS Audits - Total ",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: ohs_audits}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_internal(self, month_month, project_id, ohs_internal):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Internal '), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: ohs_internal})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Internal",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: ohs_internal}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_audits_best_practice(self, month_month, project_id, ohs_audits_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice '), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: ohs_audits_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: ohs_audits_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_audits_satisfactory(self, month_month, project_id, ohs_audits_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: ohs_audits_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: ohs_audits_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_audits_req_improvement(self, month_month, project_id, ohs_audits_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: ohs_audits_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: ohs_audits_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_major_non_conformity(self, month_month, project_id, major_non_conformity):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Major - Nonconformity'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: major_non_conformity})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Minor - Nonconformity",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: major_non_conformity}
            self.env['ncc.project.dashboard'].create(vals)

    def create_minor_non_conformity(self, month_month, project_id, minor_non_conformity):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Minor - Nonconformity'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: minor_non_conformity})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Minor - Nonconformity",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: minor_non_conformity}
            self.env['ncc.project.dashboard'].create(vals)

    def create_oppor_improvement(self, month_month, project_id, oppor_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Opportunity for Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: oppor_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Opportunity for Improvement",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: oppor_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ohs_external(self, month_month, project_id, ohs_external):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'External'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: ohs_external})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "External",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: ohs_external}
            self.env['ncc.project.dashboard'].create(vals)

    def create_major_nonconformity(self, month_month, project_id, major_nonconformity):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Major - Nonconformity'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: major_nonconformity})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Major - Nonconformity",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: major_nonconformity}
            self.env['ncc.project.dashboard'].create(vals)

    def create_minor_nonconformity(self, month_month, project_id, minor_nonconformity):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Minor - Nonconformity'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: minor_nonconformity})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Minor - Nonconformity",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: minor_nonconformity}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ext_oppor_improvement(self, month_month, project_id, ext_oppor_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Opportunity for Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'OHS Audits - Total')])
        if dash:
            dash.write({month_month: ext_oppor_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Opportunity for Improvement",
                    'dash_sub_title': 'OHS Audits - Total',
                    month_month: ext_oppor_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observations_total(self, month_month, project_id, observations_total):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Observations - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observations_total})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Observations - Total",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observations_total}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_best_practice(self, month_month, project_id, observ_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_satisfactory(self, month_month, project_id, observ_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_req_improvement(self, month_month, project_id, observ_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_wps1(self, month_month, project_id, observ_wps1):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 1'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_wps1})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 1",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_wps1}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_wps2(self, month_month, project_id, observ_wps2):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 2'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_wps2})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 2",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_wps2}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_wps3(self, month_month, project_id, observ_wps3):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 3'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_wps3})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 3",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_wps3}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_wps4(self, month_month, project_id, observ_wps4):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 4'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_wps4})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 4",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_wps4}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_wps5(self, month_month, project_id, observ_wps5):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 5'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Total')])
        if dash:
            dash.write({month_month: observ_wps5})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 5",
                    'dash_sub_title': 'Observations - Total',
                    month_month: observ_wps5}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observations_status(self, month_month, project_id, observations_status):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Observations - Status'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Status')])
        if dash:
            dash.write({month_month: observations_status})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Observations - Status",
                    'dash_sub_title': 'Observations - Status',
                    month_month: observations_status}
            self.env['ncc.project.dashboard'].create(vals)

    def create_observ_open(self, month_month, project_id, observ_open):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Open'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Status')])
        if dash:
            dash.write({month_month: observ_open})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Open",
                    'dash_sub_title': 'Observations - Status',
                    month_month: observ_open}
            self.env['ncc.project.dashboard'].create(vals)

    # def create_observ_open(self, month_month, project_id, observ_close):
    #     dash = self.env['ncc.project.dashboard'].search(
    #         [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
    #          ('dashboard_title', '=', 'Close'), ('pjt_year', '=', self.pjt_year),
    #          ('dash_sub_title', '=', 'Observations - Status')])
    #     if dash:
    #         dash.write({month_month: observ_close})
    #     else:
    #         vals = {'ncc_project_id': project_id.id,
    #                 'dash_main_title': 'Proactive Indicators',
    #                 'dashboard_title': "Close",
    #                 'dash_sub_title': 'Observations - Status',
    #                 month_month: observ_close}
    #         self.env['ncc.project.dashboard'].create(vals)

    def create_observ_close(self, month_month, project_id, observ_close):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Close'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Observations - Status')])
        if dash:
            dash.write({month_month: observ_close})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Close",
                    'dash_sub_title': 'Observations - Status',
                    month_month: observ_close}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_total(self, month_month, project_id, stop_work_total):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Stop Work - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work - Total')])
        if dash:
            dash.write({month_month: stop_work_total})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Stop Work - Total",
                    'dash_sub_title': 'Stop Work - Total',
                    month_month: stop_work_total}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_wps3(self, month_month, project_id, stop_work_wps3):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 3'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work - Total')])
        if dash:
            dash.write({month_month: stop_work_wps3})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 3",
                    'dash_sub_title': 'Stop Work - Total',
                    month_month: stop_work_wps3}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_wps4(self, month_month, project_id, stop_work_wps4):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 4'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work - Total')])
        if dash:
            dash.write({month_month: stop_work_wps4})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 4",
                    'dash_sub_title': 'Stop Work - Total',
                    month_month: stop_work_wps4}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_wps5(self, month_month, project_id, stop_work_wps5):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 5'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work - Total')])
        if dash:
            dash.write({month_month: stop_work_wps5})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 5",
                    'dash_sub_title': 'Stop Work - Total',
                    month_month: stop_work_wps5}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_total(self, month_month, project_id, change_work_total):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Change Work - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work - Total')])
        if dash:
            dash.write({month_month: change_work_total})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Change Work - Total",
                    'dash_sub_title': 'Change Work - Total',
                    month_month: change_work_total}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_wps1(self, month_month, project_id, change_work_wps1):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 1'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work - Total')])
        if dash:
            dash.write({month_month: change_work_wps1})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 1",
                    'dash_sub_title': 'Change Work - Total',
                    month_month: change_work_wps1}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_wps2(self, month_month, project_id, change_work_wps2):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 2'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work - Total')])
        if dash:
            dash.write({month_month: change_work_wps2})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 2",
                    'dash_sub_title': 'Change Work - Total',
                    month_month: change_work_wps2}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_wps3(self, month_month, project_id, change_work_wps3):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 3'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work - Total')])
        if dash:
            dash.write({month_month: change_work_wps3})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 3",
                    'dash_sub_title': 'Change Work - Total',
                    month_month: change_work_wps3}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_wps4(self, month_month, project_id, change_work_wps4):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 4'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work - Total')])
        if dash:
            dash.write({month_month: change_work_wps4})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 4",
                    'dash_sub_title': 'Change Work - Total',
                    month_month: change_work_wps4}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_wps5(self, month_month, project_id, change_work_wps5):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 5'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work - Total')])
        if dash:
            dash.write({month_month: change_work_wps5})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 5",
                    'dash_sub_title': 'Change Work - Total',
                    month_month: change_work_wps5}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_status_total(self, month_month, project_id, stop_work_status_total):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Stop Work Compliance Action Status - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: stop_work_status_total})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Stop Work Compliance Action Status - Total",
                    'dash_sub_title': 'Stop Work Compliance Action Status - Total',
                    month_month: stop_work_status_total}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_status_wps3(self, month_month, project_id, stop_work_status_wps3):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 3'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: stop_work_status_wps3})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 3",
                    'dash_sub_title': 'Stop Work Compliance Action Status - Total',
                    month_month: stop_work_status_wps3}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_status_wps4(self, month_month, project_id, stop_work_status_wps4):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 4'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: stop_work_status_wps4})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 4",
                    'dash_sub_title': 'Stop Work Compliance Action Status - Total',
                    month_month: stop_work_status_wps4}
            self.env['ncc.project.dashboard'].create(vals)

    def create_stop_work_status_wps5(self, month_month, project_id, stop_work_status_wps5):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 5'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Stop Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: stop_work_status_wps5})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 5",
                    'dash_sub_title': 'Stop Work Compliance Action Status - Total',
                    month_month: stop_work_status_wps5}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_status_total(self, month_month, project_id, change_work_status_total):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Change Work Compliance Action Status - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: change_work_status_total})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Change Work Compliance Action Status - Total",
                    'dash_sub_title': 'Change Work Compliance Action Status - Total',
                    month_month: change_work_status_total}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_status_wps1(self, month_month, project_id, change_work_status_wps1):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 1'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: change_work_status_wps1})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 1",
                    'dash_sub_title': 'Change Work Compliance Action Status - Total',
                    month_month: change_work_status_wps1}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_status_wps2(self, month_month, project_id, change_work_status_wps2):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 2'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: change_work_status_wps2})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 2",
                    'dash_sub_title': 'Change Work Compliance Action Status - Total',
                    month_month: change_work_status_wps2}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_status_wps3(self, month_month, project_id, change_work_status_wps3):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 3'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: change_work_status_wps3})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 3",
                    'dash_sub_title': 'Change Work Compliance Action Status - Total',
                    month_month: change_work_status_wps3}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_status_wps4(self, month_month, project_id, change_work_status_wps4):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 4'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: change_work_status_wps4})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 4",
                    'dash_sub_title': 'Change Work Compliance Action Status - Total',
                    month_month: change_work_status_wps4}
            self.env['ncc.project.dashboard'].create(vals)

    def create_change_work_status_wps5(self, month_month, project_id, change_work_status_wps5):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'WPS 5'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Change Work Compliance Action Status - Total')])
        if dash:
            dash.write({month_month: change_work_status_wps5})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "WPS 5",
                    'dash_sub_title': 'Change Work Compliance Action Status - Total',
                    month_month: change_work_status_wps5}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ms_review_update(self, month_month, project_id, ms_review_update):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'RA/MS Review and Update'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'RA/MS Review and Update')])
        if dash:
            dash.write({month_month: ms_review_update})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "RA/MS Review and Update",
                    'dash_sub_title': 'RA/MS Review and Update',
                    month_month: ms_review_update}
            self.env['ncc.project.dashboard'].create(vals)

    def create_review_best_practice(self, month_month, project_id, review_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'RA/MS Review and Update')])
        if dash:
            dash.write({month_month: review_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'RA/MS Review and Update',
                    month_month: review_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_review_satisfactory(self, month_month, project_id, review_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'RA/MS Review and Update')])
        if dash:
            dash.write({month_month: review_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'RA/MS Review and Update',
                    month_month: review_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_review_req_improvement(self, month_month, project_id, review_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'RA/MS Review and Update')])
        if dash:
            dash.write({month_month: review_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'RA/MS Review and Update',
                    month_month: review_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_vendor_prequalif(self, month_month, project_id, subcon_vendor_prequalif):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Subcon/Vendor Prequalifications'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon/Vendor Prequalifications')])
        if dash:
            dash.write({month_month: subcon_vendor_prequalif})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Subcon/Vendor Prequalifications",
                    'dash_sub_title': 'Subcon/Vendor Prequalifications',
                    month_month: subcon_vendor_prequalif}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_best_practice(self, month_month, project_id, subcon_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon/Vendor Prequalifications')])
        if dash:
            dash.write({month_month: subcon_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'Subcon/Vendor Prequalifications',
                    month_month: subcon_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_satisfactory(self, month_month, project_id, subcon_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon/Vendor Prequalifications')])
        if dash:
            dash.write({month_month: subcon_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'Subcon/Vendor Prequalifications',
                    month_month: subcon_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_req_improvement(self, month_month, project_id, subcon_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon/Vendor Prequalifications')])
        if dash:
            dash.write({month_month: subcon_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'Subcon/Vendor Prequalifications',
                    month_month: subcon_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_ohs_performance(self, month_month, project_id, subcon_ohs_performance):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Subcon OHS Performance'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon OHS Performance')])
        if dash:
            dash.write({month_month: subcon_ohs_performance})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Subcon OHS Performance",
                    'dash_sub_title': 'Subcon OHS Performance',
                    month_month: subcon_ohs_performance}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_ohs_best_practice(self, month_month, project_id, subcon_ohs_best_practice):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Best Practice'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon OHS Performance')])
        if dash:
            dash.write({month_month: subcon_ohs_best_practice})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Best Practice",
                    'dash_sub_title': 'Subcon OHS Performance',
                    month_month: subcon_ohs_best_practice}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_ohs_satisfactory(self, month_month, project_id, subcon_ohs_satisfactory):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Satisfactory'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon OHS Performance')])
        if dash:
            dash.write({month_month: subcon_ohs_satisfactory})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Satisfactory",
                    'dash_sub_title': 'Subcon OHS Performance',
                    month_month: subcon_ohs_satisfactory}
            self.env['ncc.project.dashboard'].create(vals)

    def create_subcon_ohs_req_improvement(self, month_month, project_id, subcon_ohs_req_improvement):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Requires Improvement'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Subcon OHS Performance')])
        if dash:
            dash.write({month_month: subcon_ohs_req_improvement})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Requires Improvement",
                    'dash_sub_title': 'Subcon OHS Performance',
                    month_month: subcon_ohs_req_improvement}
            self.env['ncc.project.dashboard'].create(vals)

    def create_vehicle_equipment(self, month_month, project_id, vehicle_equipment):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Vehicles and Equipment'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: vehicle_equipment})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Vehicles and Equipment",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: vehicle_equipment}
            self.env['ncc.project.dashboard'].create(vals)

    def create_vehicle_total(self, month_month, project_id, vehicle_total):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Vehicle - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: vehicle_total})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Vehicle - Total",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: vehicle_total}
            self.env['ncc.project.dashboard'].create(vals)

    def create_equipment_total(self, month_month, project_id, equipment_total):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Equipment - Total'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: equipment_total})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Equipment - Total",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: equipment_total}
            self.env['ncc.project.dashboard'].create(vals)

    def create_vehicle_recognitions(self, month_month, project_id, vehicle_recognitions):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Recognitions'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: vehicle_recognitions})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Recognitions",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: vehicle_recognitions}
            self.env['ncc.project.dashboard'].create(vals)

    def create_mock_drills(self, month_month, project_id, mock_drills):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Mock Drills'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: mock_drills})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Mock Drills",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: mock_drills}
            self.env['ncc.project.dashboard'].create(vals)

    def create_safety_initiatives(self, month_month, project_id, safety_initiatives):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Safety Initiatives'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: safety_initiatives})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Safety Initiatives",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: safety_initiatives}
            self.env['ncc.project.dashboard'].create(vals)

    def create_campaigns(self, month_month, project_id, campaigns):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Campaigns'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: campaigns})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Campaigns",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: campaigns}
            self.env['ncc.project.dashboard'].create(vals)

    def create_client_recognitions(self, month_month, project_id, client_recognitions):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Proactive Indicators'),
             ('dashboard_title', '=', 'Client Recognitions'), ('pjt_year', '=', self.pjt_year),
             ('dash_sub_title', '=', 'Vehicles and Equipment')])
        if dash:
            dash.write({month_month: client_recognitions})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Proactive Indicators',
                    'dashboard_title': "Client Recognitions",
                    'dash_sub_title': 'Vehicles and Equipment',
                    month_month: client_recognitions}
            self.env['ncc.project.dashboard'].create(vals)

    def create_proactive_indicator(self,month_month):
        for res in self:
            res.create_safety_inductions(month_month, res.ncc_project_id, res.safety_inductions)
            res.create_best_practice(month_month, res.ncc_project_id, res.best_practice)
            res.create_satisfactory(month_month, res.ncc_project_id, res.satisfactory)
            res.create_requires_improvement(month_month, res.ncc_project_id, res.requires_improvement)

            res.create_task_specific_training(month_month, res.ncc_project_id, res.task_specific_training)
            res.create_task_best_practice(month_month, res.ncc_project_id, res.task_best_practice)
            res.create_task_satisfactory(month_month, res.ncc_project_id, res.task_satisfactory)
            res.create_task_req_improvement(month_month, res.ncc_project_id, res.task_req_improvement)

            res.create_pre_task_meeting(month_month, res.ncc_project_id, res.pre_task_meeting)
            res.create_pre_task_best_practice(month_month, res.ncc_project_id, res.pre_task_best_practice)
            res.create_pre_task_satisfactory(month_month, res.ncc_project_id, res.pre_task_satisfactory)
            res.create_pre_task_req_improvement(month_month, res.ncc_project_id, res.pre_task_req_improvement)

            res.create_ohs_meeting(month_month, res.ncc_project_id, res.ohs_meeting)
            res.create_ohs_best_practice(month_month, res.ncc_project_id, res.ohs_best_practice)
            res.create_ohs_satisfactory(month_month, res.ncc_project_id, res.ohs_satisfactory)
            res.create_pre_task_req_improvement(month_month, res.ncc_project_id, res.pre_task_req_improvement)

            res.create_ohs_inspections(month_month, res.ncc_project_id, res.ohs_inspections)
            res.create_ohs_insp_best_practice(month_month, res.ncc_project_id, res.ohs_insp_best_practice)
            res.create_ohs_insp_satisfactory(month_month, res.ncc_project_id, res.ohs_insp_satisfactory)
            res.create_ohs_insp_req_improvement(month_month, res.ncc_project_id, res.ohs_insp_req_improvement)

            res.create_leadership_site_visit(month_month, res.ncc_project_id, res.leadership_site_visit)
            res.create_leadership_site_target(month_month, res.ncc_project_id, res.leadership_site_target)
            res.create_leadership_site_archieved(month_month, res.ncc_project_id, res.leadership_site_archieved)

            res.create_ohs_audits(month_month, res.ncc_project_id, res.ohs_audits)
            res.create_ohs_internal(month_month, res.ncc_project_id, res.ohs_internal)
            res.create_ohs_audits_best_practice(month_month, res.ncc_project_id, res.ohs_audits_best_practice)
            res.create_ohs_audits_satisfactory(month_month, res.ncc_project_id, res.ohs_audits_satisfactory)
            res.create_ohs_audits_req_improvement(month_month, res.ncc_project_id, res.ohs_audits_req_improvement)
            res.create_major_non_conformity(month_month, res.ncc_project_id, res.major_non_conformity)
            res.create_minor_non_conformity(month_month, res.ncc_project_id, res.minor_non_conformity)
            res.create_oppor_improvement(month_month, res.ncc_project_id, res.oppor_improvement)

            res.create_ohs_external(month_month, res.ncc_project_id, res.ohs_external)
            res.create_major_nonconformity(month_month, res.ncc_project_id, res.major_nonconformity)
            res.create_minor_nonconformity(month_month, res.ncc_project_id, res.minor_nonconformity)
            res.create_ext_oppor_improvement(month_month, res.ncc_project_id, res.ext_oppor_improvement)

            res.create_observations_total(month_month, res.ncc_project_id, res.observations_total)
            res.create_observ_best_practice(month_month, res.ncc_project_id, res.observ_best_practice)
            res.create_observ_satisfactory(month_month, res.ncc_project_id, res.observ_satisfactory)
            res.create_observ_req_improvement(month_month, res.ncc_project_id, res.observ_req_improvement)
            res.create_observ_wps1(month_month, res.ncc_project_id, res.observ_wps1)
            res.create_observ_wps2(month_month, res.ncc_project_id, res.observ_wps2)
            res.create_observ_wps3(month_month, res.ncc_project_id, res.observ_wps3)
            res.create_observ_wps4(month_month, res.ncc_project_id, res.observ_wps4)
            res.create_observ_wps5(month_month, res.ncc_project_id, res.observ_wps5)

            res.create_observations_status(month_month, res.ncc_project_id, res.observations_status)
            res.create_observ_open(month_month, res.ncc_project_id, res.observ_open)
            res.create_observ_close(month_month, res.ncc_project_id, res.observ_close)

            res.create_stop_work_total(month_month, res.ncc_project_id, res.stop_work_total)
            res.create_stop_work_wps3(month_month, res.ncc_project_id, res.stop_work_wps3)
            res.create_stop_work_wps4(month_month, res.ncc_project_id, res.stop_work_wps4)
            res.create_stop_work_wps5(month_month, res.ncc_project_id, res.stop_work_wps5)

            res.create_change_work_total(month_month, res.ncc_project_id, res.change_work_total)
            res.create_change_work_wps1(month_month, res.ncc_project_id, res.change_work_wps1)
            res.create_change_work_wps2(month_month, res.ncc_project_id, res.change_work_wps2)
            res.create_change_work_wps3(month_month, res.ncc_project_id, res.change_work_wps3)
            res.create_change_work_wps4(month_month, res.ncc_project_id, res.change_work_wps4)
            res.create_change_work_wps5(month_month, res.ncc_project_id, res.change_work_wps5)

            res.create_stop_work_status_total(month_month, res.ncc_project_id, res.stop_work_status_total)
            res.create_stop_work_status_wps3(month_month, res.ncc_project_id, res.stop_work_status_wps3)
            res.create_stop_work_status_wps4(month_month, res.ncc_project_id, res.stop_work_status_wps4)
            res.create_stop_work_status_wps5(month_month, res.ncc_project_id, res.stop_work_status_wps5)

            res.create_change_work_status_total(month_month, res.ncc_project_id, res.change_work_total)
            res.create_change_work_status_wps1(month_month, res.ncc_project_id, res.change_work_status_wps1)
            res.create_change_work_status_wps2(month_month, res.ncc_project_id, res.change_work_status_wps2)
            res.create_change_work_status_wps3(month_month, res.ncc_project_id, res.change_work_status_wps3)
            res.create_change_work_status_wps4(month_month, res.ncc_project_id, res.change_work_status_wps4)
            res.create_change_work_status_wps5(month_month, res.ncc_project_id, res.change_work_status_wps5)

            res.create_ms_review_update(month_month, res.ncc_project_id, res.ms_review_update)
            res.create_review_best_practice(month_month, res.ncc_project_id, res.review_best_practice)
            res.create_review_satisfactory(month_month, res.ncc_project_id, res.review_satisfactory)
            res.create_review_req_improvement(month_month, res.ncc_project_id, res.review_req_improvement)

            res.create_subcon_vendor_prequalif(month_month, res.ncc_project_id, res.subcon_vendor_prequalif)
            res.create_subcon_best_practice(month_month, res.ncc_project_id, res.subcon_best_practice)
            res.create_subcon_satisfactory(month_month, res.ncc_project_id, res.subcon_satisfactory)
            res.create_subcon_req_improvement(month_month, res.ncc_project_id, res.subcon_req_improvement)

            res.create_subcon_ohs_performance(month_month, res.ncc_project_id, res.subcon_ohs_performance)
            res.create_subcon_ohs_best_practice(month_month, res.ncc_project_id, res.subcon_ohs_best_practice)
            res.create_subcon_ohs_satisfactory(month_month, res.ncc_project_id, res.subcon_ohs_satisfactory)
            res.create_subcon_ohs_req_improvement(month_month, res.ncc_project_id, res.subcon_ohs_req_improvement)

            res.create_vehicle_equipment(month_month, res.ncc_project_id, res.vehicle_equipment)
            res.create_vehicle_total(month_month, res.ncc_project_id, res.vehicle_total)
            res.create_equipment_total(month_month, res.ncc_project_id, res.equipment_total)
            res.create_vehicle_recognitions(month_month, res.ncc_project_id, res.vehicle_recognitions)
            res.create_mock_drills(month_month, res.ncc_project_id, res.mock_drills)
            res.create_safety_initiatives(month_month, res.ncc_project_id, res.safety_initiatives)
            res.create_campaigns(month_month, res.ncc_project_id, res.campaigns)
            res.create_client_recognitions(month_month, res.ncc_project_id, res.client_recognitions)

    def create_update_proactive_dashboard(self):
        for res in self:
            if res.month_sel == 'January':
                month_month = 'january_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'February':
                month_month = 'february_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'March':
                month_month = 'march_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'April':
                month_month = 'april_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'May':
                month_month = 'may_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'June':
                month_month = 'june_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'July':
                month_month = 'july_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'August':
                month_month = 'august_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'September':
                month_month = 'september_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'October':
                month_month = 'october_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'November':
                month_month = 'november_month'
                res.create_proactive_indicator(month_month)
            elif res.month_sel == 'December':
                month_month = 'december_month'
                res.create_proactive_indicator(month_month)
                # res.create_safety_inductions(month_month,res.ncc_project_id,res.safety_inductions)
                # res.create_best_practice(month_month, res.ncc_project_id, res.best_practice)
                # res.create_satisfactory(month_month, res.ncc_project_id, res.satisfactory)
                # res.create_requires_improvement(month_month, res.ncc_project_id, res.requires_improvement)
                #
                # res.create_task_specific_training(month_month, res.ncc_project_id, res.task_specific_training)
                # res.create_task_best_practice(month_month, res.ncc_project_id, res.task_best_practice)
                # res.create_task_satisfactory(month_month, res.ncc_project_id, res.task_satisfactory)
                # res.create_task_req_improvement(month_month, res.ncc_project_id, res.task_req_improvement)
                #
                # res.create_pre_task_meeting(month_month, res.ncc_project_id, res.pre_task_meeting)
                # res.create_pre_task_best_practice(month_month, res.ncc_project_id, res.pre_task_best_practice)
                # res.create_pre_task_satisfactory(month_month, res.ncc_project_id, res.pre_task_satisfactory)
                # res.create_pre_task_req_improvement(month_month, res.ncc_project_id, res.pre_task_req_improvement)
                #
                # res.create_ohs_meeting(month_month, res.ncc_project_id, res.ohs_meeting)
                # res.create_ohs_best_practice(month_month, res.ncc_project_id, res.ohs_best_practice)
                # res.create_ohs_satisfactory(month_month, res.ncc_project_id, res.ohs_satisfactory)
                # res.create_pre_task_req_improvement(month_month, res.ncc_project_id, res.pre_task_req_improvement)
                #
                # res.create_ohs_inspections(month_month, res.ncc_project_id, res.ohs_inspections)
                # res.create_ohs_insp_best_practice(month_month, res.ncc_project_id, res.ohs_insp_best_practice)
                # res.create_ohs_insp_satisfactory(month_month, res.ncc_project_id, res.ohs_insp_satisfactory)
                # res.create_ohs_insp_req_improvement(month_month, res.ncc_project_id, res.ohs_insp_req_improvement)
                #
                # res.create_leadership_site_visit(month_month, res.ncc_project_id, res.leadership_site_visit)
                # res.create_leadership_site_target(month_month, res.ncc_project_id, res.leadership_site_target)
                # res.create_leadership_site_archieved(month_month, res.ncc_project_id, res.leadership_site_archieved)
                #
                # res.create_ohs_audits(month_month, res.ncc_project_id, res.ohs_audits)
                # res.create_ohs_internal(month_month, res.ncc_project_id, res.ohs_internal)
                # res.create_ohs_audits_best_practice(month_month, res.ncc_project_id, res.ohs_audits_best_practice)
                # res.create_ohs_audits_satisfactory(month_month, res.ncc_project_id, res.ohs_audits_satisfactory)
                # res.create_ohs_audits_req_improvement(month_month, res.ncc_project_id, res.ohs_audits_req_improvement)
                # res.create_major_non_conformity(month_month, res.ncc_project_id, res.major_non_conformity)
                # res.create_minor_non_conformity(month_month, res.ncc_project_id, res.minor_non_conformity)
                # res.create_oppor_improvement(month_month, res.ncc_project_id, res.oppor_improvement)
                #
                # res.create_ohs_external(month_month, res.ncc_project_id, res.ohs_external)
                # res.create_major_nonconformity(month_month, res.ncc_project_id, res.major_nonconformity)
                # res.create_minor_nonconformity(month_month, res.ncc_project_id, res.minor_nonconformity)
                # res.create_ext_oppor_improvement(month_month, res.ncc_project_id, res.ext_oppor_improvement)
                #
                # res.create_observations_total(month_month, res.ncc_project_id, res.observations_total)
                # res.create_observ_best_practice(month_month, res.ncc_project_id, res.observ_best_practice)
                # res.create_observ_satisfactory(month_month, res.ncc_project_id, res.observ_satisfactory)
                # res.create_observ_req_improvement(month_month, res.ncc_project_id, res.observ_req_improvement)
                # res.create_observ_wps1(month_month, res.ncc_project_id, res.observ_wps1)
                # res.create_observ_wps2(month_month, res.ncc_project_id, res.observ_wps2)
                # res.create_observ_wps3(month_month, res.ncc_project_id, res.observ_wps3)
                # res.create_observ_wps4(month_month, res.ncc_project_id, res.observ_wps4)
                # res.create_observ_wps5(month_month, res.ncc_project_id, res.observ_wps5)
                #
                # res.create_observations_status(month_month, res.ncc_project_id, res.observations_status)
                # res.create_observ_open(month_month, res.ncc_project_id, res.observ_open)
                # res.create_observ_close(month_month, res.ncc_project_id, res.observ_close)
                #
                # res.create_stop_work_total(month_month, res.ncc_project_id, res.stop_work_total)
                # res.create_stop_work_wps3(month_month, res.ncc_project_id, res.stop_work_wps3)
                # res.create_stop_work_wps4(month_month, res.ncc_project_id, res.stop_work_wps4)
                # res.create_stop_work_wps5(month_month, res.ncc_project_id, res.stop_work_wps5)
                #
                # res.create_change_work_total(month_month, res.ncc_project_id, res.change_work_total)
                # res.create_change_work_wps1(month_month, res.ncc_project_id, res.change_work_wps1)
                # res.create_change_work_wps2(month_month, res.ncc_project_id, res.change_work_wps2)
                # res.create_change_work_wps3(month_month, res.ncc_project_id, res.change_work_wps3)
                # res.create_change_work_wps4(month_month, res.ncc_project_id, res.change_work_wps4)
                # res.create_change_work_wps5(month_month, res.ncc_project_id, res.change_work_wps5)
                #
                # res.create_stop_work_status_total(month_month, res.ncc_project_id, res.stop_work_status_total)
                # res.create_stop_work_status_wps3(month_month, res.ncc_project_id, res.stop_work_status_wps3)
                # res.create_stop_work_status_wps4(month_month, res.ncc_project_id, res.stop_work_status_wps4)
                # res.create_stop_work_status_wps5(month_month, res.ncc_project_id, res.stop_work_status_wps5)
                #
                # res.create_change_work_status_total(month_month, res.ncc_project_id, res.change_work_total)
                # res.create_change_work_status_wps1(month_month, res.ncc_project_id, res.change_work_status_wps1)
                # res.create_change_work_status_wps2(month_month, res.ncc_project_id, res.change_work_status_wps2)
                # res.create_change_work_status_wps3(month_month, res.ncc_project_id, res.change_work_status_wps3)
                # res.create_change_work_status_wps4(month_month, res.ncc_project_id, res.change_work_status_wps4)
                # res.create_change_work_status_wps5(month_month, res.ncc_project_id, res.change_work_status_wps5)
                #
                # res.create_ms_review_update(month_month, res.ncc_project_id, res.ms_review_update)
                # res.create_review_best_practice(month_month, res.ncc_project_id, res.review_best_practice)
                # res.create_review_satisfactory(month_month, res.ncc_project_id, res.review_satisfactory)
                # res.create_review_req_improvement(month_month, res.ncc_project_id, res.review_req_improvement)
                #
                # res.create_subcon_vendor_prequalif(month_month, res.ncc_project_id, res.subcon_vendor_prequalif)
                # res.create_subcon_best_practice(month_month, res.ncc_project_id, res.subcon_best_practice)
                # res.create_subcon_satisfactory(month_month, res.ncc_project_id, res.subcon_satisfactory)
                # res.create_subcon_req_improvement(month_month, res.ncc_project_id, res.subcon_req_improvement)
                #
                # res.create_subcon_ohs_performance(month_month, res.ncc_project_id, res.subcon_ohs_performance)
                # res.create_subcon_ohs_best_practice(month_month, res.ncc_project_id, res.subcon_ohs_best_practice)
                # res.create_subcon_ohs_satisfactory(month_month, res.ncc_project_id, res.subcon_ohs_satisfactory)
                # res.create_subcon_ohs_req_improvement(month_month, res.ncc_project_id, res.subcon_ohs_req_improvement)
                #
                # res.create_vehicle_equipment(month_month, res.ncc_project_id, res.vehicle_equipment)
                # res.create_vehicle_total(month_month, res.ncc_project_id, res.vehicle_total)
                # res.create_equipment_total(month_month, res.ncc_project_id, res.equipment_total)
                # res.create_vehicle_recognitions(month_month, res.ncc_project_id, res.vehicle_recognitions)
                # res.create_mock_drills(month_month, res.ncc_project_id, res.mock_drills)
                # res.create_safety_initiatives(month_month, res.ncc_project_id, res.safety_initiatives)
                # res.create_campaigns(month_month, res.ncc_project_id, res.campaigns)
                # res.create_client_recognitions(month_month, res.ncc_project_id, res.client_recognitions)

