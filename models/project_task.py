from odoo import models, fields, api
from datetime import date

class ProjectTask(models.Model):
    _inherit = 'project.task'

    weight_percent = fields.Float("Weight %")
    quality_score = fields.Float("Quality Score")
    approved = fields.Boolean("Approved by PM")

    planned_hours = fields.Float("Planned Hours")
    efficiency = fields.Float(compute="_compute_efficiency", store=True)
    on_time = fields.Boolean(compute="_compute_on_time", store=True)

    @api.depends('planned_hours', 'effective_hours')
    def _compute_efficiency(self):
        for task in self:
            if task.planned_hours > 0:
                task.efficiency = (task.planned_hours / task.effective_hours) * 100 if task.effective_hours else 0
            else:
                task.efficiency = 0

    @api.depends('date_deadline', 'stage_id')
    def _compute_on_time(self):
        today = date.today()
        for task in self:
            if task.date_deadline:
                task.on_time = today <= task.date_deadline
            else:
                task.on_time = False
