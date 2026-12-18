from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="form.html", extra_context={"heading": "Login"}), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("jobs/", views.job_list, name="job_list"),
    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),
    path("jobs/<int:pk>/apply/", views.apply_job, name="apply_job"),
    path("profile/", views.candidate_profile, name="candidate_profile"),
    path("my-applications/", views.my_applications, name="my_applications"),
    path("employer/company/", views.company_create, name="company_create"),
    path("employer/", views.employer_dashboard, name="employer_dashboard"),
    path("employer/jobs/new/", views.job_create, name="job_create"),
    path("employer/applications/", views.employer_applications, name="employer_applications"),
    path("employer/applications/<int:pk>/status/", views.update_application_status, name="update_application_status"),
]
