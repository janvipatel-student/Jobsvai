from django.db import models
from django.contrib.auth.models import User


class AccountProfile(models.Model):
    ROLE_CHOICES = [("CANDIDATE", "Candidate"), ("EMPLOYER", "Employer")]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="account_profile")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="CANDIDATE")

    def __str__(self):
        return f"{self.user.username} ({self.role})"

class Company(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owned_companies")
    name = models.CharField(max_length=180)
    email = models.EmailField()
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class CandidateProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="candidate_profile")
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=120, blank=True)
    skills = models.TextField(blank=True)
    resume = models.FileField(upload_to="resumes/", blank=True, null=True)

    def __str__(self):
        return self.user.username

class Job(models.Model):
    JOB_TYPES = [
        ("FULL_TIME", "Full time"),
        ("PART_TIME", "Part time"),
        ("INTERNSHIP", "Internship"),
        ("CONTRACT", "Contract"),
        ("REMOTE", "Remote"),
    ]
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="jobs")
    title = models.CharField(max_length=180)
    description = models.TextField()
    location = models.CharField(max_length=120)
    job_type = models.CharField(max_length=20, choices=JOB_TYPES, default="FULL_TIME")
    salary = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

class Application(models.Model):
    STATUS = [
        ("PENDING", "Pending"),
        ("REVIEWED", "Reviewed"),
        ("SHORTLISTED", "Shortlisted"),
        ("REJECTED", "Rejected"),
    ]
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    candidate = models.ForeignKey(User, on_delete=models.CASCADE, related_name="job_applications")
    cover_letter = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="PENDING")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["job", "candidate"], name="unique_candidate_job_application")
        ]
        ordering = ["-applied_at"]

    def __str__(self):
        return f"{self.candidate.username} - {self.job.title}"
