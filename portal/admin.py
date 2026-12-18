from django.contrib import admin
from .models import AccountProfile, Company, CandidateProfile, Job, Application

@admin.register(AccountProfile)
class AccountProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "email", "is_verified", "created_at")
    list_filter = ("is_verified",)
    search_fields = ("name", "email")

@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "location")
    search_fields = ("user__username", "user__email")

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "location", "job_type", "is_active", "created_at")
    list_filter = ("is_active", "job_type")
    search_fields = ("title", "company__name")

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "candidate", "status", "applied_at")
    list_filter = ("status",)
    search_fields = ("job__title", "candidate__username")
