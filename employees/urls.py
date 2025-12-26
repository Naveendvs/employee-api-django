from django.urls import path
from .views import EmployeeListCreateAPIView, EmployeeDetailAPIView
from .views import employee_page

urlpatterns = [
    path('employees/', EmployeeListCreateAPIView.as_view()),
    path('employees/<int:pk>/', EmployeeDetailAPIView.as_view()),
    path('employees-page/', employee_page),
]
