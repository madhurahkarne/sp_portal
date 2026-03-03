from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import StudentProfile, StudentEducation, StudentExperience
from jobs.models import Job, JobApplication, SavedJob
from .forms import StudentProfileForm, StudentEducationForm, StudentExperienceForm
from accounts.models import CustomUser
import os

@login_required
def student_dashboard(request):
    """Student Dashboard - मुख्य पेज"""
    try:
        profile = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        messages.warning(request, 'Please complete your profile first.')
        return redirect('create_student_profile')
    
    # Get applications
    applications = JobApplication.objects.filter(student=profile).order_by('-applied_date')[:5]
    
    # Get saved jobs
    saved_jobs = SavedJob.objects.filter(student=profile).order_by('-saved_date')[:5]
    
    # Application statistics
    total_applications = JobApplication.objects.filter(student=profile).count()
    pending_applications = JobApplication.objects.filter(student=profile, status='pending').count()
    reviewed_applications = JobApplication.objects.filter(student=profile, status='reviewed').count()
    shortlisted_applications = JobApplication.objects.filter(student=profile, status='shortlisted').count()
    rejected_applications = JobApplication.objects.filter(student=profile, status='rejected').count()
    hired_applications = JobApplication.objects.filter(student=profile, status='hired').count()
    
    context = {
        'profile': profile,
        'applications': applications,
        'saved_jobs': saved_jobs,
        'total_applications': total_applications,
        'pending_applications': pending_applications,
        'reviewed_applications': reviewed_applications,
        'shortlisted_applications': shortlisted_applications,
        'rejected_applications': rejected_applications,
        'hired_applications': hired_applications,
    }
    return render(request, 'student/dashboard.html', context)


@login_required
def create_student_profile(request):
    """Create Student Profile"""
    # Check if profile already exists
    if StudentProfile.objects.filter(user=request.user).exists():
        return redirect('student_dashboard')
    
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, 'Profile created successfully!')
            return redirect('student_dashboard')
    else:
        form = StudentProfileForm()
    
    return render(request, 'student/create_profile.html', {'form': form})


@login_required
def edit_student_profile(request):
    """Edit Student Profile"""
    profile = get_object_or_404(StudentProfile, user=request.user)
    
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('view_student_profile')
    else:
        form = StudentProfileForm(instance=profile)
    
    return render(request, 'student/edit_profile.html', {'form': form})


@login_required
def view_student_profile(request):
    """View Student Profile"""
    profile = get_object_or_404(StudentProfile, user=request.user)
    education = StudentEducation.objects.filter(student=profile)
    experience = StudentExperience.objects.filter(student=profile)
    
    context = {
        'profile': profile,
        'education': education,
        'experience': experience,
    }
    return render(request, 'student/view_profile.html', context)


@login_required
def upload_resume(request):
    """Upload Resume"""
    if request.method == 'POST' and request.FILES.get('resume'):
        profile = get_object_or_404(StudentProfile, user=request.user)
        resume = request.FILES['resume']
        
        # Validate file type
        allowed_extensions = ['.pdf', '.doc', '.docx']
        ext = os.path.splitext(resume.name)[1].lower()
        
        if ext not in allowed_extensions:
            messages.error(request, 'Please upload PDF or Word document only.')
            return redirect('view_student_profile')
        
        # Check file size (max 5MB)
        if resume.size > 5 * 1024 * 1024:
            messages.error(request, 'File size should be less than 5MB.')
            return redirect('view_student_profile')
        
        # Delete old resume if exists
        if profile.resume:
            if os.path.isfile(profile.resume.path):
                os.remove(profile.resume.path)
        
        profile.resume = resume
        profile.save()
        messages.success(request, 'Resume uploaded successfully!')
    
    return redirect('view_student_profile')


@login_required
def my_applications(request):
    """My Applications Page"""
    try:
        profile = StudentProfile.objects.get(user=request.user)
        applications = JobApplication.objects.filter(student=profile).order_by('-applied_date')
    except StudentProfile.DoesNotExist:
        applications = []
    
    context = {
        'applications': applications,
    }
    return render(request, 'student/my_applications.html', context)


@login_required
def saved_jobs(request):
    """Saved Jobs Page"""
    try:
        profile = StudentProfile.objects.get(user=request.user)
        saved = SavedJob.objects.filter(student=profile).select_related('job').order_by('-saved_date')
    except StudentProfile.DoesNotExist:
        saved = []
    
    context = {
        'saved_jobs': saved,
    }
    return render(request, 'student/saved_jobs.html', context)


@login_required
def add_education(request):
    """Add Education"""
    if request.method == 'POST':
        form = StudentEducationForm(request.POST)
        if form.is_valid():
            education = form.save(commit=False)
            education.student = StudentProfile.objects.get(user=request.user)
            education.save()
            messages.success(request, 'Education added successfully!')
            return redirect('view_student_profile')
    else:
        form = StudentEducationForm()
    
    return render(request, 'student/add_education.html', {'form': form})


@login_required
def add_experience(request):
    """Add Experience"""
    if request.method == 'POST':
        form = StudentExperienceForm(request.POST)
        if form.is_valid():
            experience = form.save(commit=False)
            experience.student = StudentProfile.objects.get(user=request.user)
            experience.save()
            messages.success(request, 'Experience added successfully!')
            return redirect('view_student_profile')
    else:
        form = StudentExperienceForm()
    
    return render(request, 'student/add_experience.html', {'form': form})


@login_required
def delete_education(request, id):
    """Delete Education"""
    education = get_object_or_404(StudentEducation, id=id, student__user=request.user)
    education.delete()
    messages.success(request, 'Education deleted successfully!')
    return redirect('view_student_profile')


@login_required
def delete_experience(request, id):
    """Delete Experience"""
    experience = get_object_or_404(StudentExperience, id=id, student__user=request.user)
    experience.delete()
    messages.success(request, 'Experience deleted successfully!')
    return redirect('view_student_profile')