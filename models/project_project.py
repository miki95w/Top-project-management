from odoo import models, fields, api

class Project(models.Model):
    _inherit = 'project.project'

    performance_score = fields.Float(compute="_compute_project_score", store=True)

    @api.depends('task_ids.weight_percent', 'task_ids.efficiency', 'task_ids.quality_score')
    def _compute_project_score(self):
        for project in self:
            total = 0
            weight_sum = 0
            for task in project.task_ids:
                score = (task.efficiency + task.quality_score) / 2
                total += score * task.weight_percent
                weight_sum += task.weight_percent
            project.performance_score = total / weight_sum if weight_sum else 0
