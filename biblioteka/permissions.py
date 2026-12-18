from rest_framework.permissions import BasePermission, SAFE_METHODS


class BookAPIPermission(BasePermission):
    message = "Nie masz uprawnień do wykonania tej operacji."

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        permissions = {
            "POST": "biblioteka.add_book",
            "PUT": "biblioteka.change_book",
            "PATCH": "biblioteka.change_book",
            "DELETE": "biblioteka.delete_book",
        }

        required_permission = permissions.get(
            request.method,
        )

        if required_permission is None:
            return False

        return request.user.has_perm(
            required_permission,
        )