from rest_framework import viewsets
from rest_framework.permissions import BasePermission

class ChekRolePermission(BasePermission):
    def has_permission(self, request, view,):
        return request.user.role == 'клиент'

class DolorPermission(BasePermission):
    def has_permission(self, request, view,):
        return request.user.role == 'преподаватель'

class ColorPermission(BasePermission):
    def has_permission(self, request, view,):
        return request.user.role == 'администратор'

