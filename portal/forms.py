from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import AccountProfile, Company, CandidateProfile, Job, Application

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=[("CANDIDATE", "Candidate"), ("EMPLOYER", "Employer")])

    class Meta:
        model = User
        fields = ["username", "email", "role", "password1", "password2"]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
            role = self.cleaned_data["role"]
            AccountProfile.objects.create(user=user, role=role)
            if role == "CANDIDATE":
                CandidateProfile.objects.create(user=user)
        return user

class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ["name", "email", "website", "description"]

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ["title", "description", "location", "job_type", "salary", "is_active"]

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ["cover_letter"]
        widgets = {"cover_letter": forms.Textarea(attrs={"rows": 4})}

class CandidateProfileForm(forms.ModelForm):
    class Meta:
        model = CandidateProfile
        fields = ["phone", "location", "skills", "resume"]
