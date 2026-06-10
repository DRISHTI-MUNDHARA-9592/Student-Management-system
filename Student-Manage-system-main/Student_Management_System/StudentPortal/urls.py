from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.Login, name='Login'),  # Login page
    path('student-info/', views.student_info_view, name='student_info'),
    path("index.html", views.index, name="index"),
    path('view_students/', views.view_students, name='view_students'),
    path('Login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path("data-entry/", views.data_entry_view, name="data_entry"),
    path('data-entry/', views.save_student_details, name='save_student_details'),
    path('student-report/', views.Student_report_view, name="student_report"),
    path('student-operations/', views.Student_operations_view, name="student_operations")
]
