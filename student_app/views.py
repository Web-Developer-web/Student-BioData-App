from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Q
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from .forms import SignUpForm, StudentBiodataForm
from .models import StudentBiodata


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("student_app:student_list")

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(
                request,
                f"Account created for {user.username}. Ask an administrator to grant StudentBiodata permissions in Django Admin.",
            )
            return redirect("student_app:student_list")
    else:
        form = SignUpForm()

    return render(request, "student_app/signup.html", {"form": form})


class CustomLoginView(LoginView):
    template_name = "student_app/login.html"
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy("student_app:login")


class StudentListView(LoginRequiredMixin, ListView):
    model = StudentBiodata
    template_name = "student_app/student_list.html"
    context_object_name = "students"
    paginate_by = 9

    def get_queryset(self):
        queryset = super().get_queryset()
        q = self.request.GET.get("q", "").strip()
        gender = self.request.GET.get("gender", "").strip()
        student_class = self.request.GET.get("class", "").strip()

        if q:
            queryset = queryset.filter(
                Q(student_name__icontains=q)
                | Q(father_name__icontains=q)
                | Q(form_b_or_cnic_no__icontains=q)
                | Q(course__icontains=q)
            )
        if gender:
            queryset = queryset.filter(gender=gender)
        if student_class:
            queryset = queryset.filter(student_class__icontains=student_class)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_count"] = StudentBiodata.objects.count()
        context["search_q"] = self.request.GET.get("q", "")
        context["selected_gender"] = self.request.GET.get("gender", "")
        context["selected_class"] = self.request.GET.get("class", "")
        return context


class StudentDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = StudentBiodata
    template_name = "student_app/student_detail.html"
    context_object_name = "student"
    permission_required = "student_app.view_studentbiodata"


class StudentCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = StudentBiodata
    form_class = StudentBiodataForm
    template_name = "student_app/student_form.html"
    permission_required = "student_app.add_studentbiodata"
    success_url = reverse_lazy("student_app:student_list")

    def form_valid(self, form):
        messages.success(self.request, "Student biodata created.")
        return super().form_valid(form)


class StudentUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = StudentBiodata
    form_class = StudentBiodataForm
    template_name = "student_app/student_form.html"
    permission_required = "student_app.change_studentbiodata"
    success_url = reverse_lazy("student_app:student_list")

    def form_valid(self, form):
        messages.success(self.request, "Student biodata updated.")
        return super().form_valid(form)


class StudentDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = StudentBiodata
    template_name = "student_app/student_confirm_delete.html"
    context_object_name = "student"
    permission_required = "student_app.delete_studentbiodata"
    success_url = reverse_lazy("student_app:student_list")

    def form_valid(self, form):
        messages.success(self.request, "Student biodata deleted.")
        return super().form_valid(form)