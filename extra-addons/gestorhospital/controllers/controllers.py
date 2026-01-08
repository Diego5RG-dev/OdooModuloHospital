# -*- coding: utf-8 -*-
# from odoo import http


# class Gestorhospital(http.Controller):
#     @http.route('/gestorhospital/gestorhospital', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gestorhospital/gestorhospital/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gestorhospital.listing', {
#             'root': '/gestorhospital/gestorhospital',
#             'objects': http.request.env['gestorhospital.gestorhospital'].search([]),
#         })

#     @http.route('/gestorhospital/gestorhospital/objects/<model("gestorhospital.gestorhospital"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gestorhospital.object', {
#             'object': obj
#         })

