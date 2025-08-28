# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class TrainingCertificate(models.Model):
    _name = 'training.certificate'

    ncc_project_id = fields.Many2one('ncc.project.data', string="Project")
    pjt_year = fields.Char(string="Year", related='ncc_project_id.pjt_year')
    month_sel = fields.Selection([('January', 'January'), ('February', 'February'), ('March', 'March'), ('April', 'April'),
                                  ('May', 'May'),  ('June', 'June'),  ('July', 'July'), ('August', 'August'),
                                  ('September', 'September'), ('October', 'October'), ('November', 'November'),
                                  ('December', 'December')
                                  ],string="Month")

    iirsm_managing_risk = fields.Float(string="IIRSM - Managing Risk - The Essentials")

    risk_assessor = fields.Float(string="Risk Assessor")
    incidents_investigators = fields.Float(string="Incidents Investigators")
    fire_warden = fields.Float(string="Fire Warden")
    first_aider = fields.Float(string="First Aider")
    ptw_issuer = fields.Float(string="PTW - Issuer")
    ptw_receiver = fields.Float(string="PTW - Receiver")
    emergency_coordinator = fields.Float(string="Emergency Coordinator")
    work_height = fields.Float(string="Work & Height")
    work_height_emergency = fields.Float(string="Working at Height and Emergency Rescue")
    rigger1 = fields.Float(string="Rigger - 1")
    rigger2 = fields.Float(string="Rigger - 2")
    rigger3 = fields.Float(string="Rigger - 3")
    scaffolding_inspector = fields.Float(string="Scaffolding Inspector")
    scaffolding_supervisor = fields.Float(string="Scaffolding Supervisor")
    scaffolder_erectors = fields.Float(string="Scaffolder/Erectors")
    loto = fields.Float(string="Loto")
    hazcom = fields.Float(string="Hazcom")


    def create_iirsm_managing_risk(self,month_month, project_id, iirsm_managing_risk):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'IIRSM - Managing Risk - The Essentials'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: iirsm_managing_risk})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "IIRSM - Managing Risk - The Essentials",
                    month_month: iirsm_managing_risk}
            self.env['ncc.project.dashboard'].create(vals)

    def create_risk_assessor(self,month_month, project_id, risk_assessor):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Risk Assessor'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: risk_assessor})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Risk Assessor",
                    month_month: risk_assessor}
            self.env['ncc.project.dashboard'].create(vals)

    def create_incidents_investigators(self,month_month, project_id, incidents_investigators):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Incident Investigators'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: incidents_investigators})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Incident Investigators",
                    month_month: incidents_investigators}
            self.env['ncc.project.dashboard'].create(vals)

    def create_fire_warden(self,month_month, project_id, fire_warden):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Fire Warden'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: fire_warden})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Fire Warden",
                    month_month: fire_warden}
            self.env['ncc.project.dashboard'].create(vals)

    def create_first_aider(self,month_month, project_id, first_aider):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'First Aider'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: first_aider})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "First Aider",
                    month_month: first_aider}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ptw_issuer(self,month_month, project_id, ptw_issuer):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'PTW - Issuer'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: ptw_issuer})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "PTW - Issuer",
                    month_month: ptw_issuer}
            self.env['ncc.project.dashboard'].create(vals)

    def create_ptw_receiver(self,month_month, project_id, ptw_receiver):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'PTW - Receiver'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: ptw_receiver})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "PTW - Receiver",
                    month_month: ptw_receiver}
            self.env['ncc.project.dashboard'].create(vals)

    def create_emergency_coordinator(self,month_month, project_id, emergency_coordinator):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Emergency Coordinator'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: emergency_coordinator})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Emergency Coordinator",
                    month_month: emergency_coordinator}
            self.env['ncc.project.dashboard'].create(vals)

    def create_work_height(self,month_month, project_id, work_height):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Work & Height'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: work_height})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Work & Height",
                    month_month: work_height}
            self.env['ncc.project.dashboard'].create(vals)

    def create_work_height_emergency(self,month_month, project_id, work_height_emergency):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Working at Height and Emergency Rescue'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: work_height_emergency})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Working at Height and Emergency Rescue",
                    month_month: work_height_emergency}
            self.env['ncc.project.dashboard'].create(vals)

    def create_rigger1(self,month_month, project_id, rigger1):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Rigger - 1'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: rigger1})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Rigger - 1",
                    month_month: rigger1}
            self.env['ncc.project.dashboard'].create(vals)

    def create_rigger2(self,month_month, project_id, rigger2):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Rigger - 2'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: rigger2})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Rigger - 2",
                    month_month: rigger2}
            self.env['ncc.project.dashboard'].create(vals)

    def create_rigger3(self,month_month, project_id, rigger3):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Rigger - 3'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: rigger3})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Rigger - 3",
                    month_month: rigger3}
            self.env['ncc.project.dashboard'].create(vals)

    def create_scaffolding_inspector(self,month_month, project_id, scaffolding_inspector):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Scaffolding Inspector'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: scaffolding_inspector})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Scaffolding Inspector",
                    month_month: scaffolding_inspector}
            self.env['ncc.project.dashboard'].create(vals)

    def create_scaffolding_supervisor(self,month_month, project_id, scaffolding_supervisor):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Scaffolding Supervisor'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: scaffolding_supervisor})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Scaffolding Supervisor",
                    month_month: scaffolding_supervisor}
            self.env['ncc.project.dashboard'].create(vals)

    def create_scaffolder_erectors(self,month_month, project_id, scaffolder_erectors):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Scaffolder/Erectorsr'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: scaffolder_erectors})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Scaffolder/Erectors",
                    month_month: scaffolder_erectors}
            self.env['ncc.project.dashboard'].create(vals)

    def create_loto(self,month_month, project_id, loto):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Loto'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: loto})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Loto",
                    month_month: loto}
            self.env['ncc.project.dashboard'].create(vals)

    def create_hazcom(self,month_month, project_id, hazcom):
        dash = self.env['ncc.project.dashboard'].search(
            [('ncc_project_id', '=', project_id.id), ('dash_main_title', '=', 'Training & Certifcation'),
             ('dashboard_title', '=', 'Hazcom'), ('pjt_year', '=', self.pjt_year),
             ])
        if dash:
            dash.write({month_month: hazcom})
        else:
            vals = {'ncc_project_id': project_id.id,
                    'dash_main_title': 'Training & Certifcation',
                    'dashboard_title': "Hazcom",
                    month_month: hazcom}
            self.env['ncc.project.dashboard'].create(vals)


    def create_training_certificate(self, month_month):
        for rec in self:
            rec.create_iirsm_managing_risk(month_month, rec.ncc_project_id, rec.iirsm_managing_risk)
            rec.create_risk_assessor(month_month, rec.ncc_project_id, rec.risk_assessor)
            rec.create_incidents_investigators(month_month, rec.ncc_project_id, rec.incidents_investigators)
            rec.create_fire_warden(month_month, rec.ncc_project_id, rec.fire_warden)
            rec.create_first_aider(month_month, rec.ncc_project_id, rec.first_aider)
            rec.create_ptw_issuer(month_month, rec.ncc_project_id, rec.ptw_issuer)
            rec.create_ptw_receiver(month_month, rec.ncc_project_id, rec.ptw_receiver)
            rec.create_emergency_coordinator(month_month, rec.ncc_project_id, rec.emergency_coordinator)
            rec.create_work_height(month_month, rec.ncc_project_id, rec.work_height)
            rec.create_work_height_emergency(month_month, rec.ncc_project_id, rec.work_height_emergency)
            rec.create_rigger1(month_month, rec.ncc_project_id, rec.rigger1)
            rec.create_rigger2(month_month, rec.ncc_project_id, rec.rigger2)
            rec.create_rigger3(month_month, rec.ncc_project_id, rec.rigger3)
            rec.create_scaffolding_inspector(month_month, rec.ncc_project_id, rec.scaffolding_inspector)
            rec.create_scaffolding_supervisor(month_month, rec.ncc_project_id, rec.scaffolding_supervisor)
            rec.create_scaffolder_erectors(month_month, rec.ncc_project_id, rec.scaffolder_erectors)
            rec.create_loto(month_month, rec.ncc_project_id, rec.loto)
            rec.create_hazcom(month_month, rec.ncc_project_id, rec.hazcom)

    def create_update_training_certificate(self):
        for res in self:
            if res.month_sel == 'January':
                month_month = 'january_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'February':
                month_month = 'february_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'March':
                month_month = 'march_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'April':
                month_month = 'april_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'May':
                month_month = 'may_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'June':
                month_month = 'june_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'July':
                month_month = 'july_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'August':
                month_month = 'august_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'September':
                month_month = 'september_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'October':
                month_month = 'october_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'November':
                month_month = 'november_month'
                res.create_training_certificate(month_month)
            elif res.month_sel == 'December':
                month_month = 'december_month'
                res.create_training_certificate(month_month)

