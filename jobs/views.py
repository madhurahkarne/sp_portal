from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.text import slugify
from django.core.mail import send_mail
from django.conf import settings
from .models import Job, JobCategory, JobApplication, SavedJob
from .forms import JobPostForm, JobApplicationForm
from company.models import CompanyProfile
from student.models import StudentProfile
from accounts.models import CustomUser

def job_list(request):
    """Job Listing Page"""
    jobs = Job.objects.filter(is_active=True).select_related('company', 'category')
    
    # Filter by search
    search = request.GET.get('search', '')
    if search:
        jobs = jobs.filter(title__icontains=search) | jobs.filter(company__company_name__icontains=search)
    
    # Filter by location
    location = request.GET.get('location', '')
    if location:
        jobs = jobs.filter(location__icontains=location)
    
    # Filter by job type
    job_type = request.GET.get('job_type', '')
    if job_type:
        jobs = jobs.filter(job_type=job_type)
    
    # Filter by category
    category = request.GET.get('category', '')
    if category:
        jobs = jobs.filter(category__slug=category)
    
    # Filter by experience
    experience = request.GET.get('experience', '')
    if experience:
        jobs = jobs.filter(experience_level=experience)
    
    context = {
        'jobs': jobs,
        'categories': JobCategory.objects.all(),
        'search': search,
        'location': location,
        'job_type': job_type,
        'selected_category': category,
        'selected_experience': experience,
    }
    return render(request, 'jobs/job_list.html', context)


def job_detail(request, slug):
    """Job Detail Page"""
    job = get_object_or_404(Job, slug=slug, is_active=True)
    related_jobs = Job.objects.filter(category=job.category, is_active=True).exclude(id=job.id)[:3]
    
    context = {
        'job': job,
        'related_jobs': related_jobs,
    }
    
    # Check if student has applied or saved
    if request.user.is_authenticated:
        try:
            # ✅ फिक्स: CustomUser साठी योग्य check
            custom_user = CustomUser.objects.get(id=request.user.id)
            if custom_user.user_type == 'student':
                student = StudentProfile.objects.get(user=request.user)
                context['has_applied'] = JobApplication.objects.filter(job=job, student=student).exists()
                context['is_saved'] = SavedJob.objects.filter(job=job, student=student).exists()
        except (CustomUser.DoesNotExist, StudentProfile.DoesNotExist):
            pass
    
    return render(request, 'jobs/job_detail.html', context)


@login_required
def apply_job(request, slug):
    """Apply for Job"""
    job = get_object_or_404(Job, slug=slug)
    
    # Check if user is student
    try:
        # ✅ फिक्स: CustomUser साठी योग्य check
        custom_user = CustomUser.objects.get(id=request.user.id)
        if custom_user.user_type != 'student':
            messages.error(request, 'Only students can apply for jobs.')
            return redirect('job_detail', slug=slug)
    except CustomUser.DoesNotExist:
        messages.error(request, 'User profile not found.')
        return redirect('job_detail', slug=slug)
    
    try:
        student = StudentProfile.objects.get(user=request.user)
    except StudentProfile.DoesNotExist:
        messages.warning(request, 'Please complete your student profile first.')
        return redirect('create_student_profile')
    
    # Check if already applied
    if JobApplication.objects.filter(job=job, student=student).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('job_detail', slug=slug)
    
    # Check if resume is uploaded
    if not student.resume:
        messages.warning(request, 'Please upload your resume before applying.')
        return redirect('view_student_profile')
    
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.student = student
            application.resume_used = student.resume
            application.save()
            
            # Send email notification to company
            try:
                send_mail(
                    f'SP_Portal - New Application for {job.title}',
                    f'Hello {job.company.company_name},\n\n{student.full_name} has applied for the position of {job.title}.\n\nCheck your dashboard for more details.\n\nRegards,\nSP_Portal Team',
                    settings.DEFAULT_FROM_EMAIL,
                    [job.company.contact_email],
                    fail_silently=True,
                )
            except:
                pass
            
            messages.success(request, 'Application submitted successfully!')
            return redirect('my_applications')
    else:
        form = JobApplicationForm(initial={
            'expected_salary': student.expected_salary,
        })
    
    return render(request, 'jobs/apply_job.html', {'form': form, 'job': job})


@login_required
def save_job(request, slug):
    """Save Job for Later"""
    job = get_object_or_404(Job, slug=slug)
    
    try:
        student = StudentProfile.objects.get(user=request.user)
        saved, created = SavedJob.objects.get_or_create(student=student, job=job)
        
        if created:
            messages.success(request, 'Job saved successfully!')
        else:
            messages.info(request, 'Job is already in your saved list.')
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Please complete your student profile first.')
        return redirect('create_student_profile')
    
    return redirect('job_detail', slug=slug)


@login_required
def unsave_job(request, slug):
    """Remove Job from Saved"""
    job = get_object_or_404(Job, slug=slug)
    
    try:
        student = StudentProfile.objects.get(user=request.user)
        deleted, _ = SavedJob.objects.filter(student=student, job=job).delete()
        
        if deleted:
            messages.success(request, 'Job removed from saved list.')
        else:
            messages.info(request, 'Job was not in your saved list.')
    except StudentProfile.DoesNotExist:
        messages.error(request, 'Student profile not found.')
    
    return redirect('job_detail', slug=slug)


@login_required
def post_job(request):
    """Post a New Job (Company Only)"""
    # Check if user is company
    try:
        custom_user = CustomUser.objects.get(id=request.user.id)
        if custom_user.user_type != 'company':
            messages.error(request, 'Only companies can post jobs.')
            return redirect('home')
    except CustomUser.DoesNotExist:
        messages.error(request, 'User profile not found.')
        return redirect('home')
    
    try:
        company = CompanyProfile.objects.get(user=request.user)
    except CompanyProfile.DoesNotExist:
        messages.warning(request, 'Please complete your company profile first.')
        return redirect('create_company_profile')
    
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.company = company
            
            # Create unique slug
            base_slug = slugify(f"{job.title}-{company.company_name}")
            slug = base_slug
            counter = 1
            while Job.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            
            job.slug = slug
            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('company_jobs')
    else:
        form = JobPostForm()
    
    return render(request, 'jobs/post_job.html', {'form': form})


@login_required
def edit_job(request, slug):
    """Edit Job Posting"""
    job = get_object_or_404(Job, slug=slug)
    
    # Check if user owns this job
    if job.company.user != request.user:
        messages.error(request, 'You do not have permission to edit this job.')
        return redirect('job_detail', slug=slug)
    
    if request.method == 'POST':
        form = JobPostForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('job_detail', slug=job.slug)
    else:
        form = JobPostForm(instance=job)
    
    return render(request, 'jobs/edit_job.html', {'form': form, 'job': job})


@login_required
def delete_job(request, slug):
    """Delete Job Posting"""
    job = get_object_or_404(Job, slug=slug)
    
    # Check if user owns this job
    if job.company.user != request.user:
        messages.error(request, 'You do not have permission to delete this job.')
        return redirect('job_detail', slug=slug)
    
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted successfully!')
        return redirect('company_jobs')
    
    return render(request, 'jobs/delete_job.html', {'job': job})