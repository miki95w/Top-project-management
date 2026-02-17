{
    'name': 'TopTech Project Performance',
    'version': '1.0',
    'summary': 'Project KPI & Performance Engine',
    'description': 'Adds task weight, efficiency and scoring to projects',
    'category': 'Project',
    'author': 'Top Technologies',
    'depends': ['project', 'hr_timesheet', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_task_views.xml',
        'views/project_project_views.xml',
        'views/menus.xml',
    ],
    'installable': True,
    'application': True,
}

