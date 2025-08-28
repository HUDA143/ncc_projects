# -*- coding: utf-8 -*-
# from odoo import http


# class OhsProcedure(http.Controller):
#     @http.route('/ohs_procedure/ohs_procedure', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ohs_procedure/ohs_procedure/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ohs_procedure.listing', {
#             'root': '/ohs_procedure/ohs_procedure',
#             'objects': http.request.env['ohs_procedure.ohs_procedure'].search([]),
#         })

#     @http.route('/ohs_procedure/ohs_procedure/objects/<model("ohs_procedure.ohs_procedure"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ohs_procedure.object', {
#             'object': obj
#         })

