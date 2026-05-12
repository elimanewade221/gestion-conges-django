from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),

    # Congés
    path('conges/', views.LeaveListView.as_view(), name='leave_list'),
    path('conges/nouveau/', views.LeaveCreateView.as_view(), name='leave_create'),
    path('conges/<int:pk>/', views.LeaveDetailView.as_view(), name='leave_detail'),
    path('conges/<int:pk>/modifier/', views.LeaveUpdateView.as_view(), name='leave_update'),
    path('conges/<int:pk>/supprimer/', views.LeaveDeleteView.as_view(), name='leave_delete'),
    path('conges/<int:pk>/valider/', views.leave_validate, name='leave_validate'),

    # Employés
    path('employes/', views.EmployeeListView.as_view(), name='employee_list'),
    path('employes/nouveau/', views.EmployeeCreateView.as_view(), name='employee_create'),
    path('employes/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee_detail'),
    path('employes/<int:pk>/modifier/', views.EmployeeUpdateView.as_view(), name='employee_update'),

    # Services
    path('services/', views.ServiceListView.as_view(), name='service_list'),
    path('services/nouveau/', views.ServiceCreateView.as_view(), name='service_create'),
    path('services/<int:pk>/modifier/', views.ServiceUpdateView.as_view(), name='service_update'),
]
