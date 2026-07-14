import json

from odoo import http
from odoo.http import request
from .valid_invalid_response import valid_response,invalid_response



class LibraryBooksApi(http.Controller):

    @http.route("/v1/library", methods=["POST"], auth="none", type="http", csrf=False)
    def post_library_book(self):
        try:
            print("DATA =", request.httprequest.data)
            print("BODY =", repr(request.httprequest.data.decode()))

            args = request.httprequest.data.decode()
            vals = json.loads(args)

            res = request.env["library.books"].sudo().create(vals)

            return valid_response("success", status=200)

        except Exception as error:
            print(error)
            return invalid_response(error=str(error), status=400)

    @http.route("/v1/library/<int:library_book_id>",methods=["PUT"],auth="none",csrf=False)
    def put_library_book(self,library_book_id):
        try:

            library_book_id=request.env["library.books"].sudo().search([("id","=",library_book_id)])
            if not library_book_id:
                return invalid_response("This ID doesn't exist",status=400)
            args = request.httprequest.data.decode()
            vals = json.loads(args)
            library_book_id.write(vals)
            return valid_response("Book has been updated successfully",status=200)

        except Exception as error:
            return invalid_response(error=error,status=400)

    @http.route("/v1/library/<int:book_id>",methods=["GET"],auth="none",csrf=False)
    def get_library_book(self,book_id):
        try:
            book_id=request.env["library.books"].sudo().search([("id","=",book_id)])
            if not book_id:
                return invalid_response("This ID doesn't exist",status=400)

            return valid_response({
                "name":book_id.name,
                "isbn":book_id.isbn,
                "author":book_id.author,
                "is_borrow":book_id.is_borrow,
                "student_id":book_id.student_id.name,
            },status=200)

        except Exception as error:
            return invalid_response({
                error },status = 400)


    @http.route("/v1/library/<int:book_id>",methods=["DELETE"],auth="none",csrf=False)
    def delete_library_book(self,book_id):
        try:
            book_id=request.env["library.books"].sudo().search([("id","=",book_id)])
            if not book_id:
                return invalid_response("This ID doesn't exist",status=400)
            return valid_response("Book deleted successfully",status=200)
        except Exception as error:
            return invalid_response({
                error },status = 400)
