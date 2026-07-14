from odoo.tests.common import TransactionCase
from odoo import fields


class TestStudents(TransactionCase):

    def setUp(self,*args,**kwargs):
        super(TestStudents,self).setUp()

        self.student_01_record=self.env['students'].create({
            'name':'Sanaa Samy',
            'age':14,
            'gender':'female',
            'email':'sanaa@gmail.com',


        })

    def test_01_student_values(self):
        student_id=self.student_01_record
        self.assertRecordValues(student_id,[{
            'name': 'Sanaa Samy',
            'age': 14,
            'gender': 'female',
            'email': 'sanaa@gmail.com',

        }])





