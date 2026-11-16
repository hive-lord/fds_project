from django.contrib import admin
from django.urls import path
from dashboard import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('records/new/', views.record_form, name='record_create'),
    path('records/<int:pk>/edit/', views.record_form, name='record_edit'),
    path('records/<int:pk>/delete/', views.delete_record, name='record_delete'),
    path('import/', views.import_json, name='import_json'),
    path('export/', views.export_json, name='export_json'),
]
