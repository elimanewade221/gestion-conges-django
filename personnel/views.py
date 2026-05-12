from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Employee, LeaveRequest, Service
from .forms import LeaveRequestForm, EmployeeForm, ServiceForm


def is_rh(user):
    return user.groups.filter(name='RH').exists() or user.is_superuser


def is_manager(user):
    return user.groups.filter(name__in=['Manager', 'RH']).exists() or user.is_superuser


class RHRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return is_rh(self.request.user)


class ManagerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return is_manager(self.request.user)


# --- HOME ---
@login_required
def home_view(request):
    user = request.user
    context = {'user': user}
    if hasattr(user, 'employee'):
        emp = user.employee
        context['my_leaves'] = emp.leave_requests.all()[:5]
        context['leave_balance'] = emp.leave_balance
    if is_rh(user):
        context['pending_leaves'] = LeaveRequest.objects.filter(status='pending')
    if is_manager(user):
        context['team_count'] = Employee.objects.count()
    return render(request, 'personnel/home.html', context)


# --- LEAVE REQUESTS ---
class LeaveListView(LoginRequiredMixin, ListView):
    model = LeaveRequest
    template_name = 'personnel/leave_list.html'
    context_object_name = 'leaves'
    paginate_by = 10

    def get_queryset(self):
        user = self.request.user
        if is_rh(user):
            return LeaveRequest.objects.all()
        if hasattr(user, 'employee'):
            return user.employee.leave_requests.all()
        return LeaveRequest.objects.none()


class LeaveDetailView(LoginRequiredMixin, DetailView):
    model = LeaveRequest
    template_name = 'personnel/leave_detail.html'
    context_object_name = 'leave'


class LeaveCreateView(LoginRequiredMixin, CreateView):
    model = LeaveRequest
    form_class = LeaveRequestForm
    template_name = 'personnel/leave_form.html'
    success_url = reverse_lazy('leave_list')

    def form_valid(self, form):
        form.instance.employee = self.request.user.employee
        messages.success(self.request, 'Demande de congé soumise.')
        return super().form_valid(form)


class LeaveUpdateView(LoginRequiredMixin, UpdateView):
    model = LeaveRequest
    form_class = LeaveRequestForm
    template_name = 'personnel/leave_form.html'
    success_url = reverse_lazy('leave_list')

    def get_queryset(self):
        return self.request.user.employee.leave_requests.filter(status='pending')


class LeaveDeleteView(LoginRequiredMixin, DeleteView):
    model = LeaveRequest
    template_name = 'personnel/leave_confirm_delete.html'
    success_url = reverse_lazy('leave_list')

    def get_queryset(self):
        return self.request.user.employee.leave_requests.filter(status='pending')


@login_required
def leave_validate(request, pk):
    if not is_rh(request.user):
        messages.error(request, 'Accès refusé.')
        return redirect('leave_list')
    leave = get_object_or_404(LeaveRequest, pk=pk)
    action = request.POST.get('action')
    if action == 'approve':
        leave.status = 'approved'
        leave.validated_by = request.user
        if leave.leave_type == 'annual':
            emp = leave.employee
            emp.leave_balance = max(0, emp.leave_balance - leave.duration)
            emp.save()
        messages.success(request, 'Congé approuvé.')
    elif action == 'reject':
        leave.status = 'rejected'
        leave.validated_by = request.user
        messages.warning(request, 'Congé refusé.')
    leave.save()
    return redirect('leave_list')


# --- EMPLOYEES ---
class EmployeeListView(ManagerRequiredMixin, ListView):
    model = Employee
    template_name = 'personnel/employee_list.html'
    context_object_name = 'employees'
    paginate_by = 10


class EmployeeDetailView(LoginRequiredMixin, DetailView):
    model = Employee
    template_name = 'personnel/employee_detail.html'
    context_object_name = 'employee'


class EmployeeCreateView(RHRequiredMixin, CreateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'personnel/employee_form.html'
    success_url = reverse_lazy('employee_list')

    def form_valid(self, form):
        messages.success(self.request, 'Employé créé.')
        return super().form_valid(form)


class EmployeeUpdateView(RHRequiredMixin, UpdateView):
    model = Employee
    form_class = EmployeeForm
    template_name = 'personnel/employee_form.html'
    success_url = reverse_lazy('employee_list')


# --- SERVICES ---
class ServiceListView(ManagerRequiredMixin, ListView):
    model = Service
    template_name = 'personnel/service_list.html'
    context_object_name = 'services'


class ServiceCreateView(RHRequiredMixin, CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'personnel/service_form.html'
    success_url = reverse_lazy('service_list')


class ServiceUpdateView(RHRequiredMixin, UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = 'personnel/service_form.html'
    success_url = reverse_lazy('service_list')
