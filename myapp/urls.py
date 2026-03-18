from django.urls import path
from .import views

urlpatterns = [
    path('',views.home,name='home'),
    path('login',views.login,name='login'),
    path('logout_view', views.logout_view, name="logout_view"),


    # ===========================ADMIN========================================================
    path('admin_home',views.admin_home,name='admin_home'),
    path('admin_view_job_provider',views.admin_view_job_provider,name='admin_view_job_provider'),
    path('admin_approve_job_provider/<int:id>',views.admin_approve_job_provider,name='admin_approve_job_provider'),
    path('admin_reject_job_provider/<int:id>',views.admin_reject_job_provider,name='admin_reject_job_provider'),
    path('admin_view_job_seeker',views.admin_view_job_seeker,name='admin_view_job_seeker'),


    path('admin_view_educator', views.admin_view_educator, name='admin_view_educator'),
    path('admin_approve_educator/<int:id>', views.admin_approve_educator, name='admin_approve_educator'),
    path('admin_reject_educator/<int:id>', views.admin_reject_educator, name='admin_reject_educator'),
    path('admin_view_jobs', views.admin_view_jobs, name='admin_view_jobs'),
    path('admin_delete_job/<int:job_id>', views.admin_delete_job, name='admin_delete_job'),
    path('admin_view_sessions', views.admin_view_sessions, name='admin_view_sessions'),
    path('admin_delete_session/<int:session_id>', views.admin_delete_session, name='admin_delete_session'),
    path('admin_view_feedback/',views.admin_view_feedback, name='admin_view_feeedback'),

    path('admin_monitor_complaints', views.admin_monitor_complaints, name='admin_monitor_complaints'),

    # ==========================JOB_PROVIDER==================================================
    path('job_provider_register',views.job_provider_register,name='job_provider_register'),
    path('job_provider_profile',views.job_provider_profile,name='job_provider_profile'),
    path('job_provider_edit_profile',views.job_provider_edit_profile,name='job_provider_edit_profile'),
    path('job_provider_home',views.job_provider_home,name='job_provider_home'),
    path('job_provider_upload_jobs',views.job_provider_upload_jobs,name='job_provider_upload_jobs'),
    path('job_provider_view_jobs',views.job_provider_view_jobs,name='job_provider_view_jobs'),
    path('job_provider_delete_job/<int:job_id>',views.job_provider_delete_job,name='job_provider_delete_job'),
    path('job_provider_view_applicants',views.job_provider_view_applicants,name='job_provider_view_applicants'),
    path('Job_provider_accept_job_request/<int:request_id>/', views.Job_provider_accept_job_request,name='Job_provider_accept_job_request'),
    path('Job_provider_reject_job_request/<int:request_id>/', views.Job_provider_reject_job_request, name='Job_provider_reject_job_request'),
    path('job_provider_feedback', views.job_provider_feedback, name='job_provider_feedback'),
    path('job_provider_complaints', views.job_provider_complaints, name='job_provider_complaints'),

    # ==========================JOB SEEKER=====================================================

    path('job_seeker_register/', views.job_seeker_register, name='job_seeker_register'),
    path('user_login/', views.user_login, name='user_login'),
    path('job_seeker_profile/', views.job_seeker_profile, name='job_seeker_profile'),
    path('job_seeker_edit_profile/', views.job_seeker_edit_profile, name='job_seeker_edit_profile'),
    path('job_seeker_view_jobs/', views.job_seeker_view_jobs, name='job_seeker_view_jobs'),
    path('job_seeker_apply_job_request/', views.job_seeker_apply_job_request, name='job_seeker_apply_job_request'),
    path('job_seeker_view_approved_jobs/', views.job_seeker_view_approved_jobs, name='job_seeker_view_approved_jobs'),
    path('job_seeker_view_approved_jobs/', views.job_seeker_view_approved_jobs, name='job_seeker_view_approved_jobs'),
    path('job_seeker_view_education_sessions/', views.job_seeker_view_education_sessions, name='job_seeker_view_education_sessions'),
    path('user_view_feedback/', views.user_view_feedback, name='user_view_feedback'),
    path('user_send_feedback/', views.user_send_feedback, name='user_send_feedback'),
    path('user_jobs/', views.user_jobs, name='user_jobs'),
    path('user_sessions/', views.user_sessions, name='user_sessions'),
    path('job_seeker_send_complaint/', views.job_seeker_send_complaint, name='job_seeker_send_complaint'),
    path('job_seeker_view_complaints/', views.job_seeker_view_complaints, name='job_seeker_view_complaints'),




    # ============================================================================================================

    path('educator_register',views.educator_register,name='educator_register'),
    path('educator_home',views.educator_home,name='educator_home'),
    path('educator_profile',views.educator_profile,name='educator_profile'),
    path('educator_edit_profile',views.educator_edit_profile,name='educator_edit_profile'),
    path('educator_classes',views.educator_classes,name='educator_classes'),
    path('educator_schedule_class/<int:class_id>/', views.educator_schedule_class, name='educator_schedule_class'),
    path('educator_complete_class/<int:class_id>/', views.educator_complete_class, name='educator_complete_class'),
    path('educator_cancel_class/<int:class_id>/', views.educator_cancel_class, name='educator_cancel_class'),
    path('educator_delete_class/<int:class_id>',views.educator_delete_class,name='educator_delete_class'),
    path('educator_add_attendance/<int:session_id>',views.educator_add_attendance,name='educator_add_attendance'),
    path('educator_session_feedback/',views.educator_session_feedback,name='educator_session_feedback'),
    path('educator_complaints/',views.educator_complaints,name='educator_complaints'),




]

