from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Job_provider(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ]
    USER=models.OneToOneField(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=200)
    organization_name=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    phone=models.CharField(max_length=200)
    location=models.CharField(max_length=200)
    status = models.CharField(max_length=250, choices=STATUS_CHOICES, default='pending')
    created_date = models.CharField(max_length=250)


class Jobs(models.Model):
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('closed', 'Closed'),

    ]
    provider=models.ForeignKey(Job_provider,on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    location=models.CharField(max_length=200)
    salary=models.CharField(max_length=200)
    eligibility=models.CharField(max_length=200)
    deadline=models.CharField(max_length=200)
    status = models.CharField(max_length=250, choices=STATUS_CHOICES, default='open')
    created_at=models.CharField(max_length=200)


class Job_Seeker(models.Model):
    USER=models.OneToOneField(User,on_delete=models.CASCADE)
    first_name=models.CharField(max_length=200)
    last_name=models.CharField(max_length=200)
    profile_photo=models.CharField(max_length=200)
    skills=models.CharField(max_length=200)
    location=models.CharField(max_length=200)
    preferred_location =models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    phone=models.CharField(max_length=200)
    created_date=models.CharField(max_length=200)


class Job_seeker_request(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ]
    job=models.ForeignKey(Jobs,on_delete=models.CASCADE)
    job_seeker=models.ForeignKey(Job_Seeker,on_delete=models.CASCADE)
    image_resume=models.CharField(max_length=200)
    application_date=models.CharField(max_length=250)
    status = models.CharField(max_length=250, choices=STATUS_CHOICES, default='pending')



class Educator(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ]
    USER=models.OneToOneField(User,on_delete=models.CASCADE)
    first_name=models.CharField(max_length=200)
    last_name=models.CharField(max_length=200)
    specialization=models.CharField(max_length=200)
    bio=models.CharField(max_length=200)
    email =models.CharField(max_length=200)
    phone=models.CharField(max_length=200)
    status = models.CharField(max_length=250, choices=STATUS_CHOICES, default='pending')
    created_date=models.CharField(max_length=200)



class Education_Sessions(models.Model):
    educator = models.ForeignKey(Educator, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    session_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    meet_link = models.URLField()
    status = models.CharField(
        max_length=50,
        choices=[('Scheduled', 'Scheduled'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')],
        default='pending'
    )
    created_date = models.CharField(max_length=200)


class Session_Attendance(models.Model):
    session = models.ForeignKey('Education_Sessions', on_delete=models.CASCADE)
    learner = models.ForeignKey('Job_Seeker', on_delete=models.CASCADE)
    created_date = models.CharField(max_length=200)


class Feedback(models.Model):
    FEEDBACK_CHOICES = [
        ('job', 'Job'),
        ('session', 'Session')
    ]

    user = models.ForeignKey(Job_Seeker, on_delete=models.CASCADE)
    feedback_type = models.CharField(max_length=20, choices=FEEDBACK_CHOICES)
    job = models.ForeignKey(Jobs, on_delete=models.CASCADE, null=True, blank=True)
    educator_session = models.ForeignKey(Education_Sessions, on_delete=models.CASCADE, null=True, blank=True)
    feedback_text = models.CharField(max_length=200)
    created_date = models.CharField(max_length=200)



class Complaint(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    complaint_text =models.CharField(max_length=200)
    reply=models.CharField(max_length=200,null=True,blank=True)
    date=models.CharField(max_length=200)

