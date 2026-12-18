from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import RegisterForm, CompanyForm, JobForm, ApplicationForm, CandidateProfileForm
from .models import Company, Job, Application, CandidateProfile

def home(request):
    jobs = Job.objects.filter(is_active=True, company__is_verified=True).select_related("company")[:6]
    return render(request, "home.html", {"jobs": jobs})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("home")
    else:
        form = RegisterForm()
    return render(request, "form.html", {"form": form, "heading": "Create account"})

def job_list(request):
    query = request.GET.get("q", "").strip()
    jobs = Job.objects.filter(is_active=True, company__is_verified=True).select_related("company")
    if query:
        jobs = jobs.filter(Q(title__icontains=query) | Q(description__icontains=query) | Q(location__icontains=query))
    return render(request, "jobs.html", {"jobs": jobs, "query": query})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    applied = request.user.is_authenticated and Application.objects.filter(job=job, candidate=request.user).exists()
    return render(request, "job_detail.html", {"job": job, "applied": applied, "form": ApplicationForm()})

@login_required
@require_POST
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    if Application.objects.filter(job=job, candidate=request.user).exists():
        messages.info(request, "You have already applied for this job.")
    else:
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.candidate = request.user
            application.save()
            messages.success(request, "Application submitted.")
    return redirect("job_detail", pk=pk)

@login_required
def candidate_profile(request):
    profile, _ = CandidateProfile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = CandidateProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("candidate_profile")
    else:
        form = CandidateProfileForm(instance=profile)
    return render(request, "form.html", {"form": form, "heading": "Candidate profile"})

@login_required
def my_applications(request):
    applications = Application.objects.filter(candidate=request.user).select_related("job", "job__company")
    return render(request, "applications.html", {"applications": applications})

@login_required
def company_create(request):
    if request.method == "POST":
        form = CompanyForm(request.POST)
        if form.is_valid():
            company = form.save(commit=False)
            company.owner = request.user
            company.save()
            messages.success(request, "Company saved. It will appear publicly after admin verification.")
            return redirect("employer_dashboard")
    else:
        form = CompanyForm()
    return render(request, "form.html", {"form": form, "heading": "Register company"})

@login_required
def employer_dashboard(request):
    companies = Company.objects.filter(owner=request.user)
    jobs = Job.objects.filter(company__owner=request.user).select_related("company")
    return render(request, "employer_dashboard.html", {"companies": companies, "jobs": jobs})

@login_required
def job_create(request):
    company = Company.objects.filter(owner=request.user).first()
    if not company:
        messages.info(request, "Register a company before posting a job.")
        return redirect("company_create")
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.company = company
            job.save()
            messages.success(request, "Job saved.")
            return redirect("employer_dashboard")
    else:
        form = JobForm()
    return render(request, "form.html", {"form": form, "heading": "Post a job"})

@login_required
def employer_applications(request):
    applications = Application.objects.filter(job__company__owner=request.user).select_related("candidate", "job")
    return render(request, "employer_applications.html", {"applications": applications})

@login_required
@require_POST
def update_application_status(request, pk):
    application = get_object_or_404(Application, pk=pk, job__company__owner=request.user)
    status = request.POST.get("status")
    if status in dict(Application.STATUS):
        application.status = status
        application.save(update_fields=["status"])
        messages.success(request, "Application status updated.")
    return redirect("employer_applications")
