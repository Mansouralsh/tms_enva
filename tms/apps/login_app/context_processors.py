
def employee_name(request):
    return {'session_employee_name': request.session.get('employee_name')}




# def permissions_context(request):
#     return {
#         'user_permissions': request.session.get('permissions', [])
#     }


