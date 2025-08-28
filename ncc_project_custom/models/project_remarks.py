# -*- coding: utf-8 -*-
from odoo import api, fields, models, _

class ProjectRemarks(models.Model):
    _name = 'project.remarks'

    ncc_project_id = fields.Many2one('ncc.project.data', string="project")
    pjt_year = fields.Char(string="Year", related='ncc_project_id.pjt_year')
    month_sel = fields.Selection([('January', 'January'), ('February', 'February'), ('March', 'March'), ('April', 'April'),
                                  ('May', 'May'),  ('June', 'June'),  ('July', 'July'), ('August', 'August'),
                                  ('September', 'September'), ('October', 'October'), ('November', 'November'),
                                  ('December', 'December')],string="Month")
    remarks = fields.Html(string="Remarks")