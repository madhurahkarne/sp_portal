from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CompanyProfile
from jobs.models import Job, JobApplication
from .forms import CompanyProfileForm 
from accounts.models import CustomUser  # UserProfile ऐवजी CustomUser

@login_required
def company_dashboard(request):
    try:
        profile = CompanyProfile.objects.get(user=request.user)
    except CompanyProfile.DoesNotExist:
        messages.warning(request, 'Please complete your company profile first.')
        return redirect('create_company_profile')
    
    jobs = Job.objects.filter(company=profile).order_by('-posted_date')[:5]
    total_jobs = Job.objects.filter(company=profile).count()
    total_applications = JobApplication.objects.filter(job__company=profile).count()
    active_jobs = Job.objects.filter(company=profile, is_active=True).count()
    
    context = {
        'profile': profile,
        'jobs': jobs,
        'total_jobs': total_jobs,
        'total_applications': total_applications,
        'active_jobs': active_jobs,
    }
    return render(request, 'company/dashboard.html', context)

@login_required
def create_company_profile(request):
    if CompanyProfile.objects.filter(user=request.user).exists():
        return redirect('company_dashboard')
    
    if request.method == 'POST':
        form = CompanyProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, 'Company profile created successfully!')
            return redirect('company_dashboard')
    else:
        form = CompanyProfileForm()
    
    return render(request, 'company/create_profile.html', {'form': form})

@login_required
def edit_company_profile(request):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    
    if request.method == 'POST':
        form = CompanyProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Company profile updated successfully!')
            return redirect('company_dashboard')
    else:
        form = CompanyProfileForm(instance=profile)
    
    return render(request, 'company/edit_profile.html', {'form': form})

@login_required
def company_jobs(request):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    jobs = Job.objects.filter(company=profile).order_by('-posted_date')
    
    context = {
        'jobs': jobs,
    }
    return render(request, 'company/jobs.html', context)

@login_required
def view_applications(request, job_id):
    job = get_object_or_404(Job, id=job_id, company__user=request.user)
    applications = JobApplication.objects.filter(job=job).order_by('-applied_date')
    
    context = {
        'job': job,
        'applications': applications,
    }
    return render(request, 'company/applications.html', context)

@login_required
def update_application_status(request, application_id):
    application = get_object_or_404(JobApplication, id=application_id, job__company__user=request.user)
    
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in dict(JobApplication.STATUS_CHOICES).keys():
            application.status = status
            application.save()
            messages.success(request, f'Application status updated to {status}!')
    
    return redirect('view_applications', job_id=application.job.id)