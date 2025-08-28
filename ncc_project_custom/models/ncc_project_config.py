# -*- coding: utf-8 -*-
from odoo import api, fields, models, _


class NCCProjectScope(models.Model):
    _name = 'ncc.project.scope'

    name = fields.Char(string="Project Scope")


class NCCProjectRegion(models.Model):
    _name = 'ncc.project.region'

    name = fields.Char(string="Region")