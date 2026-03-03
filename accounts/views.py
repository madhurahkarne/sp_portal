from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
import random
import time
from .models import CustomUser, OTP
from .forms import CustomUserCreationForm, OTPVerificationForm
from jobs.models import Job


def home(request):
    """Home page view - फक्त Student साठी"""
    try:
        featured_jobs = Job.objects.filter(is_active=True)[:6]
        total_jobs = Job.objects.filter(is_active=True).count()
        total_students = CustomUser.objects.filter(user_type='student', email_verified=True).count()
        # total_companies काढला कारण company नाही
        
        context = {
            'featured_jobs': featured_jobs,
            'total_jobs': total_jobs,
            'total_students': total_students,
            'total_companies': 0,  # 0 केले
        }
    except Exception as e:
        context = {
            'featured_jobs': [],
            'total_jobs': 0,
            'total_students': 0,
            'total_companies': 0,
        }
    
    return render(request, 'home.html', context)


def send_otp_email(user, otp):
    """
    OTP email पाठवण्यासाठी फंक्शन
    """
    try:
        subject = 'SP_Portal - Email Verification OTP'
        message = f"""
        Hello {user.display_name or user.username},
        
        Thank you for registering with SP_Portal!
        
        Your OTP for email verification is: {otp}
        
        This OTP is valid for 10 minutes.
        
        Regards,
        SP_Portal Team
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False,
        )
        
        print(f"\n{'='*50}")
        print(f"✅ OTP for {user.username}: {otp}")
        print(f"📧 Email sent to: {user.email}")
        print(f"{'='*50}\n")
        
        return True, "Email sent successfully"
        
    except Exception as e:
        error_msg = str(e)
        print(f"\n{'='*50}")
        print(f"❌ Error sending email: {error_msg}")
        print(f"🔑 OTP for {user.username}: {otp}")
        print(f"{'='*50}\n")
        return False, error_msg


def register(request):
    """
    User Registration View - फक्त Student साठी
    """
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data.get('email')
            
            # ===== EMAIL ने unverified user डिलीट करा =====
            try:
                existing_user = CustomUser.objects.get(email=email)
                if not existing_user.email_verified:
                    OTP.objects.filter(user=existing_user).delete()
                    existing_user.delete()
                    messages.info(request, 'Previous unverified account removed.')
                    print(f"Deleted unverified user with email: {email}")
            except CustomUser.DoesNotExist:
                pass
            
            # ===== नवीन user create करा =====
            user = form.save(commit=False)
            user.user_type = 'student'  # ✅ फक्त student
            user.email_verified = False
            user.save()
            
            # OTP generate करा
            otp = str(random.randint(100000, 999999))
            OTP.objects.create(user=user, otp=otp)
            
            # OTP email पाठवा
            success, message = send_otp_email(user, otp)
            
            if success:
                messages.success(request, 'Registration successful! Please check your email for OTP.')
            else:
                messages.warning(request, 'Registration successful but email sending failed. Check console for OTP.')
                print(f"OTP for {user.username}: {otp}")
            
            request.session['user_id'] = user.id
            request.session['registration_time'] = time.time()
            request.session['user_email'] = user.email
            
            return redirect('verify_otp')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})


def verify_otp(request):
    """
    OTP Verification View
    """
    user_id = request.session.get('user_id')
    registration_time = request.session.get('registration_time')
    
    if not user_id:
        messages.error(request, 'Session expired. Please register again.')
        return redirect('register')
    
    current_time = time.time()
    if registration_time and (current_time - registration_time) > 600:
        try:
            user = CustomUser.objects.get(id=user_id)
            OTP.objects.filter(user=user).delete()
            user.delete()
            messages.error(request, 'OTP expired (10 minutes passed). Please register again.')
            del request.session['user_id']
            del request.session['registration_time']
            del request.session['user_email']
            return redirect('register')
        except CustomUser.DoesNotExist:
            pass
    
    try:
        user = CustomUser.objects.get(id=user_id)
    except CustomUser.DoesNotExist:
        messages.error(request, 'User not found. Please register again.')
        return redirect('register')
    
    if request.method == 'POST':
        form = OTPVerificationForm(request.POST)
        if form.is_valid():
            otp = form.cleaned_data.get('otp')
            try:
                otp_obj = OTP.objects.filter(user=user, otp=otp, is_used=False).latest('created_at')
                otp_obj.is_used = True
                otp_obj.save()
                
                user.email_verified = True
                user.save()
                
                login(request, user)
                messages.success(request, 'Email verified successfully! You are now logged in.')
                
                del request.session['user_id']
                del request.session['registration_time']
                del request.session['user_email']
                
                # ✅ फक्त student dashboard वर जा
                try:
                    from student.models import StudentProfile
                    if StudentProfile.objects.filter(user=user).exists():
                        return redirect('student_dashboard')
                    else:
                        return redirect('create_student_profile')
                except ImportError:
                    return redirect('create_student_profile')
                    
            except OTP.DoesNotExist:
                messages.error(request, 'Invalid OTP. Please try again.')
    else:
        form = OTPVerificationForm()
    
    remaining_seconds = 600
    if registration_time:
        elapsed = current_time - registration_time
        remaining_seconds = max(0, 600 - int(elapsed))
    
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60
    
    return render(request, 'accounts/verify_otp.html', {
        'form': form,
        'email': user.email,
        'remaining_time': f"{minutes:02d}:{seconds:02d}"
    })


def resend_otp(request):
    """
    Resend OTP View
    """
    user_id = request.session.get('user_id')
    registration_time = request.session.get('registration_time')
    
    if not user_id:
        messages.error(request, 'Session expired. Please register again.')
        return redirect('register')
    
    current_time = time.time()
    if registration_time and (current_time - registration_time) > 600:
        try:
            user = CustomUser.objects.get(id=user_id)
            OTP.objects.filter(user=user).delete()
            user.delete()
            messages.error(request, 'OTP expired. Please register again.')
            del request.session['user_id']
            del request.session['registration_time']
            del request.session['user_email']
            return redirect('register')
        except CustomUser.DoesNotExist:
            pass
    
    try:
        user = CustomUser.objects.get(id=user_id)
        
        otp = str(random.randint(100000, 999999))
        OTP.objects.create(user=user, otp=otp)
        
        success, message = send_otp_email(user, otp)
        
        if success:
            messages.success(request, 'New OTP sent to your email!')
        else:
            messages.warning(request, 'Failed to send email. Check console for OTP.')
            print(f"New OTP for {user.username}: {otp}")
            
    except CustomUser.DoesNotExist:
        messages.error(request, 'User not found.')
    except Exception as e:
        messages.error(request, f'An error occurred: {str(e)}')
        print(f"Resend OTP error: {str(e)}")
    
    return redirect('verify_otp')


def user_login(request):
    """
    Login View - Username किंवा Email दोन्हीने login होईल
    """
    if request.method == 'POST':
        login_input = request.POST.get('username')  # हे username किंवा email दोन्ही असू शकते
        password = request.POST.get('password')
        
        user = None
        
        # 1. प्रथम username ने शोधा (तुम्ही create केलेला username)
        try:
            user_obj = CustomUser.objects.get(username=login_input)
            # authenticate साठी username फील्ड email आहे
            user = authenticate(request, username=user_obj.email, password=password)
            print(f"Login attempt with username: {login_input}")
        except CustomUser.DoesNotExist:
            # 2. username नाही सापडला तर email ने शोधा
            try:
                user_obj = CustomUser.objects.get(email=login_input)
                user = authenticate(request, username=user_obj.email, password=password)
                print(f"Login attempt with email: {login_input}")
            except CustomUser.DoesNotExist:
                user = None
                print(f"No user found with: {login_input}")
        
        if user is not None:
            if user.email_verified:
                login(request, user)
                messages.success(request, f'Welcome back, {user.display_name or user.username}!')
                
                # Student dashboard वर जा
                try:
                    from student.models import StudentProfile
                    if StudentProfile.objects.filter(user=user).exists():
                        return redirect('student_dashboard')
                    else:
                        return redirect('create_student_profile')
                except ImportError:
                    return redirect('create_student_profile')
            else:
                messages.warning(request, 'Please verify your email first.')
                request.session['user_id'] = user.id
                request.session['registration_time'] = time.time()
                return redirect('verify_otp')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'accounts/login.html')

@login_required
def user_logout(request):
    """
    Logout View
    """
    logout(request)
    messages.success(request, 'You have been logged out successfully!')
    return redirect('home')
def about(request):
    return render(request, 'about.html')