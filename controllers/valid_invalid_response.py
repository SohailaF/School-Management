from odoo import http
from odoo.http import request


def valid_response(data,status):
    response_body={
        "data":data,
        "message":"success",
    }

    return request.make_json_response(response_body,status=status)

def invalid_response(error,status):
    response_body={
        "error":error,
    }
    return request.make_json_response(response_body,status=status)