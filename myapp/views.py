import base64
import os
from datetime import date,datetime
from django.contrib import messages
from django.contrib.auth import authenticate , login as auth_login , logout
from django.contrib.auth.models import User, Group
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt


from myapp.models import Job_provider, Jobs, Job_Seeker, Job_seeker_request, Educator, Education_Sessions, \
    Session_Attendance, Feedback, Complaint


def home(request):
    return render(request,'index1.html')

@csrf_exempt
def login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(request,username=username,password=password)

        if user is not  None:
            auth_login(request,user)
            request.session['user_id']=user.id

            if user.groups.filter(name='admin').exists():
                return  redirect('admin_home')

            elif user.groups.filter(name='job_provider').exists():
                job_provider=Job_provider.objects.get(USER=user)


                if job_provider.status=='approved':
                    return redirect('job_provider_home')
                else:
                    messages.error(request,'your registration is pending approval')
                    return redirect(login)

            elif user.groups.filter(name='educator').exists():
                educator=Educator.objects.get(USER=user)
                request.session['educator_id']=educator.id

                if educator.status=='approved':
                    return redirect('educator_home')
                else:
                    messages.error(request,'your registration is pending approval')
                    return redirect(login)




            else:
                messages.error(request,'User does not belong to valid group')
                return redirect('login')

    return render(request,'login.html')


@login_required(login_url='login')
@never_cache
def logout_view(request):
    logout(request)
    request.session.flush()
    messages.success(request, "Logged out successfully.")
    return redirect('login')

# ========================= ADMIN ===============================================================

@login_required(login_url='login')
@never_cache
def admin_home(request):
    return render(request,'admin_home.html')

@login_required(login_url='login')
@never_cache
def admin_view_job_provider(request):
    job_provider=Job_provider.objects.all()
    return  render(request,'admin_view_job_provider.html',{'job_provider':job_provider})

@login_required(login_url='login')
@never_cache
def admin_approve_job_provider(request,id):
    job_provider=Job_provider.objects.get(id=id)
    job_provider.status='approved'
    job_provider.save()
    return redirect('admin_view_job_provider')

@login_required(login_url='login')
@never_cache
def admin_reject_job_provider(request,id):
    job_provider=Job_provider.objects.get(id=id)
    job_provider.status='rejected'
    job_provider.save()
    return redirect('admin_view_job_provider')


# ==========================================================================================

@login_required(login_url='login')
@never_cache
def admin_view_educator(request):
    educator=Educator.objects.all()
    return  render(request,'admin_view_educator.html',{'educator':educator})


@login_required(login_url='login')
@never_cache
def admin_approve_educator(request,id):
    educator=Educator.objects.get(id=id)
    educator.status='approved'
    educator.save()
    return redirect('admin_view_educator')


@login_required(login_url='login')
@never_cache
def admin_reject_educator(request,id):
    educator=Educator.objects.get(id=id)
    educator.status='rejected'
    educator.save()
    return redirect('admin_view_educator')




@login_required(login_url='login')
@never_cache
def admin_view_job_seeker(request):
    job_Seeker=Job_Seeker.objects.all()
    return  render(request,'admin_view_job_seeker.html',{'job_Seeker':job_Seeker})





@login_required(login_url='login')
@never_cache
def admin_view_jobs(request):
    jobs = Jobs.objects.all().order_by('-id')
    return render(request, 'admin_view_jobs.html', {'jobs': jobs})


@login_required(login_url='login')
@never_cache
def admin_delete_job(request, job_id):
    job =Jobs.objects.get( id=job_id)
    job.delete()
    return redirect('admin_view_jobs')


@login_required(login_url='login')
@never_cache
def admin_view_sessions(request):
    sessions = Education_Sessions.objects.all().order_by('-id')
    return render(request, 'admin_view_sessions.html', {'sessions': sessions})


@login_required(login_url='login')
@never_cache
def admin_delete_session(request, session_id):
    session =Education_Sessions.objects.get( id=session_id)
    session.delete()
    return redirect('admin_view_sessions')




@login_required(login_url='login')
@never_cache
def admin_monitor_complaints(request):
    if request.method == 'POST':
        complaint_id = request.POST.get('complaint_id')
        reply_text = request.POST.get('reply')

        if complaint_id and reply_text:
            complaint = Complaint.objects.get(id=complaint_id)
            complaint.reply = reply_text
            complaint.save()
        return redirect('admin_monitor_complaints')

    complaints = Complaint.objects.all().order_by('-id')
    return render(request, 'admin_monitor_complaints.html', {'complaints': complaints})

@login_required(login_url='url')
@never_cache
def admin_view_feedback(request):
    i=Feedback.objects.all()
    return render(request,'admin_view_feedback.html',{'data':i})
# ================================= Job Provider =================================================

def job_provider_register(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        name=request.POST['name']
        organization_name=request.POST['organization_name']
        email=request.POST['email']
        phone=request.POST['phone']
        location=request.POST['location']

        if User.objects.filter(username=username).exists():
            messages.error(request,'username already exists!')
            return redirect('job_provider_register')

        user=User.objects.create_user(
            username=username,
            password=password
        )
        user.save()

        group=Group.objects.get(name='job_provider')
        user.groups.add(group)

        job_provider=Job_provider.objects.create(
            USER=user,
            name=name,
            organization_name=organization_name,
            email=email,
            phone=phone,
            location=location,
            status='pending',
            created_date=date.today()
        )
        job_provider.save()

        messages.success(request,'Registration successful. Please wait for approval.')
        return redirect('login')
    return render(request,'job_provider_register.html')




def job_provider_home(request):
    return render(request,'job_provider_home.html')


@login_required(login_url='login')
@never_cache
def job_provider_profile(request):
    provider = Job_provider.objects.get(USER=request.user)
    return render(request, 'job_provider_profile.html', {'provider': provider})



@login_required(login_url='login')
@never_cache
def job_provider_edit_profile(request):
    provider = Job_provider.objects.get(USER=request.user)

    if request.method == 'POST':
        provider.name = request.POST.get('name')
        provider.organization_name = request.POST.get('organization_name')
        provider.email = request.POST.get('email')
        provider.phone = request.POST.get('phone')
        provider.location = request.POST.get('location')
        provider.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('job_provider_profile')

    return render(request, 'job_provider_edit_profile.html', {'provider': provider})


@login_required(login_url='login')
@never_cache
def job_provider_upload_jobs(request):
    if request.method == 'POST':
        title = request.POST['title']
        location = request.POST['location']
        salary = request.POST['salary']
        eligibility = request.POST['eligibility']
        deadline_str = request.POST['deadline']

        provider = Job_provider.objects.get(USER=request.user)

        deadline_date = datetime.strptime(deadline_str, "%Y-%m-%d").date()
        created_date = date.today()

        if deadline_date < created_date:
            messages.error(request, "Deadline cannot be before today's date.")
            return redirect('job_provider_upload_jobs')

        job = Jobs.objects.create(
            provider=provider,
            title=title,
            location=location,
            salary=salary,
            eligibility=eligibility,
            deadline=deadline_str,
            status='open',
            created_at=str(created_date),
        )
        job.save()
        messages.success(request, "Job added successfully.")
        return redirect('job_provider_view_jobs')

    return render(request, 'job_provider_upload_jobs.html')




@login_required(login_url='login')
@never_cache
def job_provider_view_jobs(request):
    provider = Job_provider.objects.get(USER=request.user)
    jobs = Jobs.objects.filter(provider=provider).order_by('-created_at')
    today = date.today()
    for job in jobs:
        job_deadline = datetime.strptime(job.deadline, "%Y-%m-%d").date()
        if job_deadline < today and job.status == 'open':
            job.status = 'closed'
            job.save()

    return render(request, 'job_provider_view_jobs.html', {'jobs': jobs})




@login_required(login_url='login')
@never_cache
def job_provider_delete_job(request,job_id):
    job=get_object_or_404(Jobs,id=job_id)
    job.delete()
    messages.success(request,"job deleted successfully")
    return redirect('job_provider_view_jobs')



@login_required(login_url='login')
@never_cache
def job_provider_view_applicants(request):
    provider = Job_provider.objects.get( USER=request.user)

    jobs = Jobs.objects.filter(provider_id=provider)
    applications = Job_seeker_request.objects.filter(job__in=jobs).select_related('job', 'job_seeker')
    return render(request, 'job_provider_view_applicants.html', {'applications': applications})


@login_required(login_url='login')
@never_cache
def Job_provider_accept_job_request(request, request_id):
    job_request = get_object_or_404(Job_seeker_request, id=request_id)

    job_request.status = 'approved'
    job_request.save()
    return redirect('job_provider_view_applicants')


@login_required(login_url='login')
@never_cache
def Job_provider_reject_job_request(request, request_id):

    job_request = get_object_or_404(Job_seeker_request, id=request_id)
    job_request.status = 'rejected'
    job_request.save()

    return redirect('job_provider_view_applicants')

@login_required(login_url='login')
@never_cache
def job_provider_feedback(request):

    provider = Job_provider.objects.get(USER=request.user)
    jobs_posted = Jobs.objects.filter(provider=provider)

    feedbacks = Feedback.objects.filter(
        feedback_type='job',
        job__in=jobs_posted
    ).order_by('-created_date')

    context = {
        'feedbacks': feedbacks
    }

    return render(request, 'job_provider_feedback.html', context)



@login_required(login_url='login')
@never_cache
def job_provider_complaints(request):
    user = request.user
    if request.method == 'POST':
        complaint_text = request.POST.get('complaint')
        if complaint_text:
            Complaint.objects.create(
                user=user,
                complaint_text=complaint_text,
                date=date.today()
            )
            return redirect('job_provider_complaints')


    complaints = Complaint.objects.filter(user=user).order_by('-date')
    return render(request, 'job_provider_complaints.html', {'complaints': complaints})


# ================================================================================================



@csrf_exempt
def job_seeker_register(request):
    if request.method=='POST':
        profile_photo = request.POST['profile_photo']
        username = request.POST['username']
        password = request.POST['password']
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        skills = request.POST['skills']
        location = request.POST['location']
        preferred_location = request.POST['preferred_location']
        email = request.POST['email']
        phone = request.POST['phone']


        if User.objects.filter(username=username).exists():
            return JsonResponse({'status': 'error', 'message': 'username already taken'})

        user=User.objects.create_user(username=username,password=password)
        group=Group.objects.get(name='job_seeker')
        user.groups.add(group)
        user.save()

        date_str = datetime.now().strftime('%Y%m%d-%H%M%S')
        img_data = base64.b64decode(profile_photo)
        filename = f"C:/Users/anush/PycharmProjects/SkillConnect/media/{date_str}.jpg"
        with open(filename, "wb") as fh:
            fh.write(img_data)

        path = f"/media/{date_str}.jpg"

        # Save profile
        obj = Job_Seeker()
        obj.USER = user
        obj.first_name = first_name
        obj.last_name = last_name
        obj.email = email
        obj.profile_photo = path
        obj.location = location
        obj.phone = phone
        obj.skills = skills
        obj.preferred_location = preferred_location
        obj.created_date=date.today()

        obj.save()

        return JsonResponse({'status': 'ok'})
    else:
        return JsonResponse({'status': 'error', 'message': 'Invalid request'}, status=400)





@csrf_exempt
def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        print(request.POST)
        a = User.objects.filter(username=username).first()

        if a is None:
            return JsonResponse({'status': 'error', 'message': 'Incorrect username'})

        user = authenticate(request, username=username, password=password)
        print(user)

        if user is not None:
            if user.groups.filter(name='job_seeker').exists():
                return JsonResponse({'status': 'ok', 'lid': str(user.id)})
            else:
                return JsonResponse({'status': 'error', 'message': 'User not allowed'})
        else:
            return JsonResponse({'status': 'error', 'message': 'Incorrect password'})

    return JsonResponse({'status': 'error', 'message': 'Invalid request'})



@csrf_exempt
def job_seeker_profile(request):
    lid = request.POST['lid']

    data = Job_Seeker.objects.get(USER=lid)
    return JsonResponse({'status': 'ok',
                         'username':data.USER.username,
                         'first_name':data.first_name,
                         'last_name': data.last_name,
                         'profile_photo':data.profile_photo,
                         'phone':data.phone,
                         'skills':data.skills,
                         'email':data.email,
                         'location': data.location,
                         'preferred_location':data.preferred_location,
                         'date_registered': data.created_date,

                         }

                        )




@csrf_exempt
def job_seeker_edit_profile(request):
    lid = request.POST.get('lid')

    user = User.objects.get(id=lid)
    profile = Job_Seeker.objects.get(USER=user)

    user.username = request.POST.get('username', user.username)
    password = request.POST.get('password', None)
    if password:
        user.set_password(password)
    user.save()


    profile.first_name = request.POST.get('first_name', profile.first_name)
    profile.last_name = request.POST.get('last_name', profile.last_name)
    profile.email = request.POST.get('email', profile.email)
    profile.phone = request.POST.get('phone', profile.phone)
    profile.location = request.POST.get('location', profile.location)
    profile.skills = request.POST.get('skills', profile.skills)
    profile.preferred_location = request.POST.get('preferred_location', profile.preferred_location)



    profile_photo = request.POST.get('profile_photo', '').strip()
    if profile_photo and not profile_photo.startswith("http"):
        date_str = datetime.now().strftime('%Y%m%d-%H%M%S')
        img_data = base64.b64decode(profile_photo)
        filename = f"{date_str}.jpg"
        file_path = f"C:Users/anush/PycharmProjects/SkillConnect/media/{filename}"
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "wb") as fh:
            fh.write(img_data)
        profile.profile_photo = f"/media/{filename}"


    profile.save()

    return JsonResponse({'status': 'ok', 'message': 'Profile updated successfully'})





@csrf_exempt
def job_seeker_view_jobs(request):
    lid = request.GET.get('lid')  # Logged-in user ID
    search_location = request.GET.get('location', '').strip()
    search_salary = request.GET.get('salary', '').strip()

    user = User.objects.get(id=lid)
    job_seeker = Job_Seeker.objects.get(USER=user)

    jobs = Jobs.objects.select_related('provider').all()

    if search_location:
        jobs = jobs.filter(location__icontains=search_location)
    if search_salary:
        jobs = jobs.filter(salary__icontains=search_salary)

    jobs = jobs.order_by('-id')

    jobs_list = []
    for job in jobs:
        # Check if the user already applied for this job
        application = Job_seeker_request.objects.filter(job=job, job_seeker=job_seeker).first()
        if application:
            application_status = application.status  # pending / approved / rejected
        else:
            application_status = 'Not Applied'

        jobs_list.append({
            'id': job.id,
            'provider_id': job.provider.id,
            'provider_name': job.provider.organization_name,
            'title': job.title,
            'location': job.location,
            'salary': job.salary,
            'eligibility': job.eligibility,
            'deadline': job.deadline,
            'status': job.status,
            'application_status': application_status,
            'created_at': job.created_at,
        })

    return JsonResponse({
        'status': 'ok',
        'filters': {
            'location': search_location,
            'salary': search_salary,
        },
        'total_jobs': len(jobs_list),
        'jobs': jobs_list
    })


@csrf_exempt
def job_seeker_apply_job_request(request):
    if request.method == 'POST':
        lid = request.POST.get('lid')
        job_id = request.POST.get('job_id')
        image_resume = request.POST.get('image_resume')


        user = User.objects.get(id=lid)
        job_seeker = Job_Seeker.objects.get(USER=user)
        job = Jobs.objects.get(id=job_id)


        if Job_seeker_request.objects.filter(job=job, job_seeker=job_seeker).exists():
            return JsonResponse({'status': 'error', 'message': 'You have already applied for this job.'})

        date_str = datetime.now().strftime('%Y%m%d-%H%M%S')
        img_data = base64.b64decode(image_resume)
        filename = f"C:/Users/anush/PycharmProjects/SkillConnect/media/{date_str}.jpg"
        with open(filename, "wb") as fh:
            fh.write(img_data)
        path = f"/media/{date_str}.jpg"

        Job_seeker_request.objects.create(
            job=job,
            job_seeker=job_seeker,
            image_resume=path,
            application_date=date.today(),
            status='pending'
        )

        return JsonResponse({'status': 'ok', 'message': 'Job application submitted successfully!'})

    return JsonResponse({'status': 'error', 'message': 'Invalid request method. Use POST.'})




@csrf_exempt
def job_seeker_view_approved_jobs(request):
    lid = request.POST.get('lid')
    user = User.objects.get(id=lid)
    job_seeker = Job_Seeker.objects.get(USER=user)

    # Filter applied jobs that are approved only
    applied_jobs = Job_seeker_request.objects.filter(
        job_seeker=job_seeker,
        status='approved'
    ).select_related('job', 'job__provider').order_by('-id')

    jobs_list = []
    for application in applied_jobs:
        job = application.job
        provider = job.provider
        jobs_list.append({
            'application_id': application.id,
            'job_id': job.id,
            'job_title': job.title,
            'location': job.location,
            'salary': job.salary,
            'eligibility': job.eligibility,
            'deadline': job.deadline,
            'job_status': job.status,  # open / closed
            'created_at': job.created_at,
            'provider_id': provider.id,
            'provider_name': provider.organization_name,
            'provider_email': provider.email,
            'provider_phone': provider.phone,
            'provider_location': provider.location,
            'provider_status': provider.status,
        })

    return JsonResponse({
        'status': 'ok',
        'total_approved_jobs': len(jobs_list),
        'approved_jobs': jobs_list
    })






@csrf_exempt
def job_seeker_view_education_sessions(request):
    lid = request.GET.get('lid')  # Logged-in user ID
    search_subject = request.GET.get('subject', '').strip()
    search_date_str = request.GET.get('date', '').strip()

    user = User.objects.get(id=lid)
    job_seeker = Job_Seeker.objects.get(USER=user)

    sessions = Education_Sessions.objects.select_related('educator').all()


    if search_subject:
        sessions = sessions.filter(title__icontains=search_subject)

    if search_date_str:

        search_date = datetime.strptime(search_date_str, "%Y-%m-%d").date()
        sessions = sessions.filter(session_date=search_date)


    sessions = sessions.order_by('-session_date', '-start_time')

    sessions_list = []
    for session in sessions:
        sessions_list.append({
            'session_id': session.id,
            'educator_id': session.educator.id,
            'educator_name': f"{session.educator.first_name} {session.educator.last_name}",
            'specialization': session.educator.specialization,
            'title': session.title,
            'description': session.description,
            'session_date': session.session_date.strftime('%Y-%m-%d'),
            'start_time': session.start_time.strftime('%H:%M'),
            'end_time': session.end_time.strftime('%H:%M'),
            'meet_link': session.meet_link,
            'status': session.status,
            'created_date': session.created_date,
        })

    return JsonResponse({
        'status': 'ok',
        'filters': {
            'subject': search_subject,
            'date': search_date_str,
        },
        'total_sessions': len(sessions_list),
        'sessions': sessions_list
    })





@csrf_exempt
def user_view_feedback(request):
    if request.method == 'POST':
        lid = request.POST.get('lid')
        user = User.objects.get(id=lid)
        job_seeker = Job_Seeker.objects.get(USER=user)

        feedbacks = Feedback.objects.filter(user=job_seeker)

        data = []
        for f in feedbacks:
            data.append({
                'id': f.id,
                'feedback_type': f.feedback_type,
                'job': f.job.title if f.job else None,
                'session': f.educator_session.title if f.educator_session else None,
                'feedback_text': f.feedback_text,
                'created_date': f.created_date,
            })

        return JsonResponse({'status': 'ok', 'data': data})
    else:
        return JsonResponse({'status': 'error', 'message': 'Only POST method allowed'})

# Send Feedback
@csrf_exempt
def user_send_feedback(request):
    if request.method == 'POST':
        lid = request.POST.get('lid')
        feedback_type = request.POST.get('feedback_type')
        feedback_text = request.POST.get('feedback_text')
        job_id = request.POST.get('job_id')
        session_id = request.POST.get('session_id')

        user = User.objects.get(id=lid)
        job_seeker = Job_Seeker.objects.get(USER=user)

        job = Jobs.objects.get(id=job_id) if job_id else None
        session = Education_Sessions.objects.get(id=session_id) if session_id else None

        Feedback.objects.create(
            user=job_seeker,
            feedback_type=feedback_type,
            job=job,
            educator_session=session,
            feedback_text=feedback_text,
            created_date=str(date.today())
        )

        return JsonResponse({'status': 'ok', 'message': 'Feedback submitted successfully'})
    return JsonResponse({'status': 'error', 'message': 'Only POST method allowed'})

# Fetch Jobs
@csrf_exempt
def user_jobs(request):
    if request.method == 'GET':
        jobs = Jobs.objects.all()
        data = [{'id': j.id, 'title': j.title} for j in jobs]
        return JsonResponse({'status': 'ok', 'data': data})
    return JsonResponse({'status': 'error', 'message': 'Only GET method allowed'})

# Fetch Sessions
@csrf_exempt
def user_sessions(request):
    if request.method == 'GET':
        sessions = Education_Sessions.objects.all()
        data = [{'id': s.id, 'title': s.title} for s in sessions]
        return JsonResponse({'status': 'ok', 'data': data})
    return JsonResponse({'status': 'error', 'message': 'Only GET method allowed'})




@csrf_exempt
def job_seeker_send_complaint(request):
    if request.method == 'POST':
        user_id = request.POST['lid']
        user = User.objects.get(id=user_id)
        complaint_text = request.POST['complaint']
        complaint = Complaint.objects.create(
            user=user,
            complaint_text=complaint_text,
            date=date.today(),
        )
        complaint.save()
        return JsonResponse({'status': 'ok', 'message': 'Complaint sent successfully'})
    else:
        return JsonResponse({'status': 'error', 'message': 'Only POST method allowed'})


@csrf_exempt
def job_seeker_view_complaints(request):
    if request.method == 'POST':
        lid = request.POST['lid']
        user = User.objects.get(id=lid)
        complaints = Complaint.objects.filter(user=user)

        data = []
        for c in complaints:
            data.append({
                'id': c.id,
                'complaint': c.complaint_text,
                'date': c.date,
                'reply': c.reply or '',
            })

        return JsonResponse({'status': 'ok', 'data': data})
    else:
        return JsonResponse({'status': 'error', 'message': 'Only POST method allowed'})

# ===================================================================================================================





def educator_register(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        specialization=request.POST['specialization']
        email=request.POST['email']
        phone=request.POST['phone']
        bio=request.POST['bio']

        if User.objects.filter(username=username).exists():
            messages.error(request,'username already exists!')
            return redirect('educator_register')

        user=User.objects.create_user(
            username=username,
            password=password
        )
        user.save()

        group=Group.objects.get(name='educator')
        user.groups.add(group)

        educator=Educator.objects.create(
            USER=user,
            first_name=first_name,
            last_name=last_name,
            specialization=specialization,
            email=email,
            phone=phone,
            bio=bio,
            status='pending',
            created_date=date.today()
        )
        educator.save()

        messages.success(request,'Registration successful. Please wait for approval.')
        return redirect('login')
    return render(request,'educator_register.html')


def educator_home(request):
    return render(request,'educator_home.html')



@login_required(login_url='login')
@never_cache
def educator_profile(request):
    educator = Educator.objects.get(USER=request.user)
    return render(request, 'educator_profile.html', {'educator': educator})




@login_required(login_url='login')
@never_cache
def educator_edit_profile(request):
    educator = Educator.objects.get(USER=request.user)

    if request.method == 'POST':
        educator.first_name = request.POST.get('first_name')
        educator.last_name = request.POST.get('last_name')
        educator.specialization = request.POST.get('specialization')
        educator.bio = request.POST.get('bio')
        educator.email = request.POST.get('email')
        educator.phone = request.POST.get('phone')
        educator.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('educator_profile')

    return render(request, 'educator_edit_profile.html', {'educator': educator})


@login_required(login_url='login')
@never_cache
def educator_classes(request):
    educator = Educator.objects.get(USER=request.user)

    # Handle class addition
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        meet_link = request.POST.get('meet_link')
        session_date_str = request.POST.get('session_date')
        start_time_str = request.POST.get('start_time')
        end_time_str = request.POST.get('end_time')

        # Convert date and time strings to datetime objects
        session_date = datetime.strptime(session_date_str, "%Y-%m-%d").date()
        start_time = datetime.strptime(start_time_str, "%H:%M").time()
        end_time = datetime.strptime(end_time_str, "%H:%M").time()

        if end_time <= start_time:
            messages.error(request, "End time must be after start time.")
            return redirect('educator_classes')


        Education_Sessions.objects.create(
            educator=educator,
            title=title,
            description=description,
            session_date=session_date,
            start_time=start_time,
            end_time=end_time,
            meet_link=meet_link,
            status='pending',
            created_date=str(date.today())
        )

        messages.success(request, "Class added successfully.")
        return redirect('educator_classes')

    # GET request - show all classes
    classes = Education_Sessions.objects.filter(educator=educator).order_by('created_date')

    return render(request, 'educator_add_class.html', {'classes': classes})


@login_required(login_url='login')
@never_cache
def educator_delete_class(request, class_id):
    educator = Educator.objects.get(USER=request.user)
    session = get_object_or_404(Education_Sessions, id=class_id, educator=educator)
    session.delete()
    messages.success(request, "Class deleted successfully.")
    return redirect('educator_classes')

@login_required(login_url='login')
@never_cache
def educator_schedule_class(request, class_id):
    educator = Educator.objects.get(USER=request.user)
    session = Education_Sessions.objects.get(id=class_id, educator=educator)
    session.status = 'Scheduled'
    session.save()
    messages.success(request, "Class scheduled successfully. Students can now join.")
    return redirect('educator_classes')


@login_required(login_url='login')
@never_cache
def educator_complete_class(request, class_id):
    educator = Educator.objects.get(USER=request.user)
    session = Education_Sessions.objects.get(id=class_id, educator=educator)
    session.status = 'Completed'
    session.save()
    messages.success(request, "Class marked as completed.")
    return redirect('educator_classes')


@login_required(login_url='login')
@never_cache
def educator_cancel_class(request, class_id):
    educator = Educator.objects.get(USER=request.user)
    session = Education_Sessions.objects.get(id=class_id, educator=educator)
    session.status = 'Cancelled'
    session.save()
    messages.success(request, "Class marked as Cancelled.")
    return redirect('educator_classes')


@login_required(login_url='login')
@never_cache
def educator_add_attendance(request, session_id):
    educator = Educator.objects.get(USER=request.user)
    session = Education_Sessions.objects.get(id=session_id, educator=educator)

    learners = Job_Seeker.objects.all()

    if request.method == 'POST':
        selected_learners = request.POST.getlist('learners')

        for learner_id in selected_learners:
            learner = Job_Seeker.objects.get(id=learner_id)
            Session_Attendance.objects.get_or_create(session=session, learner=learner)

        messages.success(request, "Attendance saved successfully.")
        return redirect('educator_classes')

    existing_attendance = Session_Attendance.objects.filter(session=session).values_list('learner_id', flat=True)

    return render(request, 'educator_add_attendance.html', {
        'session': session,
        'learners': learners,
        'existing_attendance': existing_attendance
    })


def educator_session_feedback(request):
    educator = Educator.objects.get(USER=request.user)
    sessions = Education_Sessions.objects.filter(educator=educator)

    feedbacks = Feedback.objects.filter(
        feedback_type='session',
        educator_session__in=sessions
    ).order_by('-created_date')

    context = {
        'feedbacks': feedbacks
    }

    return render(request, 'educator_session_feedback.html', context)



@login_required(login_url='login')
@never_cache
def educator_complaints(request):
    user = request.user
    if request.method == 'POST':
        complaint_text = request.POST.get('complaint')
        if complaint_text:
            Complaint.objects.create(
                user=user,
                complaint_text=complaint_text,
                date=date.today()
            )
            return redirect('educator_complaints')


    complaints = Complaint.objects.filter(user=user).order_by('-date')
    return render(request, 'educator_complaints.html', {'complaints': complaints})

