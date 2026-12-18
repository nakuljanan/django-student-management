from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('edit/<int:id>/',views.edit_student,name='edit_student'),
    path('delete/<int:id>/',views.delete_student,name='delete_student'),
    path('export/', views.export_students, name='export_students'),
    path('student/<int:id>/',views.student_detail,name='student_detail'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]
