from django.urls import path
from . import views


urlpatterns = [

    path('', views.teacher_list, name='all-teacher'),
    path('add-teacher/', views.add_teacher, name="add-teacher"),
    path('update/<int:id>', views.update_teacher, name="update-teacher"),
    path('delete/<int:id>', views.delete_teacher, name='delete-teacher')

]