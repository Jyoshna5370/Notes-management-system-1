

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Django
    path('django/', views.django_notes, name='django_notes'),
    path('django/add/', views.add_django, name='add_django'),
    path('django/edit/<int:id>/', views.edit_django, name='edit_django'),
    path('django/delete/<int:id>/', views.delete_django, name='delete_django'),

    # SQL
    path('sql/', views.sql_notes, name='sql_notes'),
    path('sql/add/', views.add_sql, name='add_sql'),
    path('sql/edit/<int:id>/', views.edit_sql, name='edit_sql'),
    path('sql/delete/<int:id>/', views.delete_sql, name='delete_sql'),

    # Python
    path('python/', views.python_notes, name='python_notes'),
    path('python/add/', views.add_python, name='add_python'),
    path('python/edit/<int:id>/', views.edit_python, name='edit_python'),
    path('python/delete/<int:id>/', views.delete_python, name='delete_python'),
]
