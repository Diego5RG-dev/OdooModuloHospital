# -*- coding: utf-8 -*-

from odoo import models, fields

class HospitalPaciente(models.Model):
    _name = 'hospital.paciente'
    _description = 'Paciente del Hospital'

    name = fields.Char(string='Nombre y apellidos', required=True)
    sintomas = fields.Text(string='Síntomas')
    # Relación de Diagnosticos
    diagnostico_ids = fields.One2many('hospital.diagnostico', 'paciente_id', string='Historial')

class HospitalMedico(models.Model):
    _name = 'hospital.medico'
    _description = 'Médico del Hospital'

    name = fields.Char(string='Nombre y apellidos', required=True)
    num_colegiado = fields.Char(string='Número de Colegiado', required=True)
    # Relación de pacientes
    diagnostico_ids = fields.One2many('hospital.diagnostico', 'medico_id', string='Atenciones')

class HospitalDiagnostico(models.Model):
    _name = 'hospital.diagnostico'
    _description = 'Registro de Diagnóstico'

    paciente_id = fields.Many2one('hospital.paciente', string='Paciente', required=True)
    medico_id = fields.Many2one('hospital.medico', string='Médico', required=True)
    diagnostico = fields.Text(string='Diagnóstico Detallado', required=True)
    fecha = fields.Date(string='Fecha', default=fields.Date.context_today)

