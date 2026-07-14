{
    'name':'School Manager Pro',
    'version':'1.0',
    'category':'Services',
    'depends':['base','mail'],
     'author':"Sohaila Fetiany",
     'description':"School Manager Pro App",
    'data':[

        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'views/students_view.xml',
        'views/teachers_view.xml',
        'views/class_view.xml',
        'views/subjects_view.xml',
        'views/library_base_view.xml',
        'views/library_books_view.xml',
        'views/library_students.xml',
        'views/excellent_students_inherited_view.xml',
        'views/school_base_menus.xml',
        'wizard/student_transfer_wizard_view.xml',

    ],
    'license':"LGPL-3",
    'installable':True,
    'application':True,


}