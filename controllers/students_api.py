from PIL.ImageChops import offset

from odoo import http
from odoo.http import request
import json
from urllib.parse import parse_qs
import requests
from .valid_invalid_response import valid_response,invalid_response

class StudentsApi(http.Controller):



    @http.route("/v1/student",methods=["POST"],type="http",auth="none",csrf=False)
    def post_student(self):
        args=request.httprequest.data.decode()
        vals=json.loads(args)
        try:
         res=request.env['students'].sudo().create(vals)
         print(vals)

         if res:
          return request.make_json_response({
                "message":"Student has been created successfully",
             },status=200)
        except Exception as error:
            return request.make_json_response({
                "message":"Error"
            },status=400)


    @http.route("/v1/student/json",methods=["POST"],type="json",auth="none",csrf=False)
    def post_student_json(self):
        args=request.httprequest.data.decode()
        vals=json.loads(args)
        res=request.env["students"].sudo().create(vals)
        try:
          if res:
            return [{
                "message": "Student has been created successfully",
                "name":res.name,
              }]

        except Exception as error:
            return[{
                "message":"Error"
            }]

    @http.route("/v1/student/<int:student_id>",methods=["PUT"],type="http",auth="none",csrf=False)
    def update_student(self,student_id):
      try:
        student_id=request.env["students"].sudo().search([("id","=",student_id)])
        if not student_id:
            return request.make_json_response({
                "message": "ID doesn't exist",
            }, status=400)
        print(student_id)
        args=request.httprequest.data.decode()
        vals=json.loads(args)
        print(vals)
        student_id.write(vals)
        print(student_id.phone_number)
        return request.make_json_response({
            "message":"Student has been updated successfully",
            "id":student_id.id,
            "name":student_id.name,
         },status=200)
      except Exception as error:
          return request.make_json_response({
              "message":error,
          },status=400)

    @http.route("/v1/student/json/<int:student_id>",methods=["PUT"],type="json",auth="none",csrf=False)
    def update_student_json(self,student_id):
        try:
            student_id=request.env["students"].sudo().search([("id","=",student_id)])
            if not student_id:
                return({
                    "message":"ID does not exist"
                 })
            args=request.httprequest.data.decode()
            vals=json.loads(args)
            print(vals)
            student_id.write(vals)
            return{
                "message": "Student has been updated successfully",
                "id": student_id.id,
                "name": student_id.name,
            }
        except Exception as error:
            return{
                "message":error
            }


    @http.route("/v1/student/<int:student_id>",methods=["GET"],type="http",auth="none",csrf=False)
    def get_student(self,student_id):
        try:
            student_id=request.env["students"].sudo().search([("id","=",student_id)])
            if not student_id:
              return request.make_json_response({
                    "message": "ID does not exist"
               }, status=400)
            return valid_response({
                    "id":student_id.id,
                    "name":student_id.name,
                    "age":student_id.age,
                    "phone number":student_id.phone_number,
                    "email":student_id.email,
                    "birth date":student_id.birth_date,
                    "class":student_id.class_id,
                },status=200)


        except Exception as error:
            return invalid_response({
                error,
            },status=400)



    @http.route("/v1/student/<int:student_id>",methods=["DELETE"],type="http",auth="none",csrf=False)
    def delete_student(self,student_id):
        try:
            student_id=request.env["students"].sudo().search([("id","=",student_id)])
            if not student_id:
                return request.make_json_response({
                    "message":"ID does not exist",
                },status=400)
            student_id.unlink()
            return request.make_json_response({
                "message":"Student deleted successfully"
            },status=200)
        except Exception as error:
            return request.make_json_response({
                "message":error,
            },status=400)

    @http.route("/v1/students",methods=["GET"],type="http",auth="none",csrf=False)
    def get_student_list(self):
        try:
            params=parse_qs(request.httprequest.query_string.decode('utf-8'))
            print(params)
            student_domain=[]
            page=offset=None
            limit=5

            if params.get('limit'):
                limit=int(params.get('limit')[0])
            if params.get('page'):
                page=int(params.get('page')[0])
            print(limit)
            print(page)
            if params.get('limit'):
                print(params.get("limit"))
            if params.get('page'):
                print(params.get('page'))
            if params.get('gender'):
                student_domain+=[('gender','=',params.get('gender')[0])]
            print(student_domain)

            student_ids=request.env["students"].sudo().search(student_domain,offset=offset,limit=limit,order='id desc')
            student_count=request.env["students"].sudo().search_count(student_domain)
            print(student_ids)
            print(student_count)
            if not student_ids:
                return request.make_json_response({
                    "error":"There are no records",
                },status=400)
            return valid_response([{
                "id": student_id.id,
                "name": student_id.name,
                "age": student_id.age,
                "gender":student_id.gender,
                "phone_number": student_id.phone_number,
                "email": student_id.email,
                "birth_date": student_id.birth_date,
                "class": student_id.class_id.name,
            }for student_id in student_ids],status=200)

        except Exception as error:
            return invalid_response({
                error,
            },status=400)

