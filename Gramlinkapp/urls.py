"""Gramlinks URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from Gramlinkapp import views

urlpatterns = [

    path('loginn',views.loginn),
    path('login_post',views.login_post),
    path('change_password',views.change_password),
    path('password_post',views.password_post),
    path('logout',views.logout),
    path('forgot_password',views.forgot_password),
    path('forgot_password_post',views.forgot_password_post),
    path('verify_otp',views.verify_otp),
    path('new_password',views.new_password),
    path('verify_otp_post',views.verify_otp_post),
    path('new_password_post',views.new_password_post),

    path('add_notification',views.add_notification),
    path('addnotification_post',views.addnotification_post),

    path('edit_notification/<id>',views.edit_notification),
    path('editnotification_post/<id>',views.editnotification_post),

    path('view_notification',views.view_notification),
    path('delete_notification/<id>',views.delete_notification),


    path('view_applications',views.view_applications),
    path('add_proof/<id>',views.add_proof),
    path('addproof_post/<id>',views.addproof_post),

    path('edit_proof/<id>',views.edit_proof),
    path('editproof_post/<id>',views.editproof_post),

    path('view_proof/<id>',views.view_proof),
    path('delete_proof/<id>',views.delete_proof),
    path('add_service',views.add_service),
    path('addservice_post',views.addservice_post),

    path('edit_service/<id>',views.edit_service),
    path('editservice_post/<id>',views.editservice_post),

    path('view_service',views.view_service),
    path('delete_service/<id>',views.delete_service),
    path('add_wardmember',views.add_wardmember),
    path('addwm_post',views.addwm_post),

    path('add_ps',views.add_ps),
    path('addps_post',views.addps_post),
    path('forward/<id>',views.forward),
    path('edit_ps/<id>',views.edit_ps),
    path('editps_post/<id>',views.editps_post),
    path('delete_ps/<id>',views.delete_ps),
    path('view_ps',views.view_ps),
    path('approve_app3/<id>',views.approve_app3),

    path('edit_wardmember/<id>',views.edit_wardmember),
    path('editwm_post/<id>',views.editwm_post),

    path('view_wardmember',views.view_wardmember),
    path('delete_wardmember/<id>',views.delete_wardmember),
    path('add_worker',views.add_worker),
    path('addworker_post',views.addworker_post),

    path('edit_worker/<id>',views.edit_worker),
    path('delete_worker/<id>',views.delete_worker),
    path('editworker_post/<id>',views.editworker_post),

    path('view_worker',views.view_worker),
    path('view_complaint',views.view_complaint),

    path('send_reply/<id>',views.send_reply),
    path('sendreply_post/<id>',views.sendreply_post),

    path('homepage',views.homepage),


    path('approved_applications2',views.approved_applications2),
    path('approved_applications',views.approved_applications),
    path('rejected_applications',views.rejected_applications),
    # path('user_proof/<id>',views.user_proof),
    # path('user_proofs/<id>',views.user_proofs),
    # path('user_proofss/<id>',views.user_proofss),
    path('view_verifiedapp',views.view_verifiedapp),
    path('wchange_password',views.wchange_password),
    path('wpassword_post',views.wpassword_post),
    path('pending_applications',views.view_request_from_user),
    path('approve_app/<id>',views.approve_app),
    # path('reject_app/<id>',views.reject_app),
    path('upload_document/<id>',views.upload_document),
    path('uploaddoc_post/<id>',views.uploaddoc_post),
    path('uploaded_application',views.uploaded_application),
    path('wview_service',views.wview_service),
    path('homepage_clerk',views.homepage_clerk),
    path('send_reason_clerk/<id>',views.send_reason_clerk),
    path('clerk_reason_post/<id>',views.clerk_reason_post),



    path('add_chat',views.add_chat),
    path('verified_request',views.verified_request),
    path('wmchange_password',views.wmchange_password),
    path('wmpassword_post',views.wmpassword_post),
    path('wmview_applications',views.wmview_applications),
    path('view_chat',views.view_chat),
    path('wmview_notification',views.wmview_notification),
    path('wmview_service',views.wmview_service),
    path('view_requestuser',views.view_requestuser),
    path('wmhome_page',views.wmhome_page),
    path('wardmember_proof/<id>',views.wardmember_proof),
    path('chatt/<u>',views.chatt),
    path('chatsnd/<u>',views.chatsnd),
    path('chatrply',views.chatrply),
    path('add_user',views.add_user),
    path('view_verifiedapp',views.view_verifiedapp),
    path('view_request_from_user',views.view_request_from_user),
    path('send_reason_wardmember/<id>',views.send_reason_wardmember),
    path('wardmember_reason_post/<id>',views.wardmember_reason_post),


    path('pview_service',views.pview_service),
    path('pview_notification',views.pview_notification),
    path('',views.public_homepage),

    path('verifiedapp',views.verifiedapp),
    path('view_app',views.view_app),
    path('view_rejected',views.view_rejected),
    path('ps_homepage',views.ps_homepage),
    path('approve_app2/<id>',views.approve_app2),
    # path('reject_app2/<id>',views.reject_app2),
    path('pschange_password', views.pschange_password),
    path('pspassword_post', views.pschange_password),
    path('send_reason_secretary/<id>',views.send_reason_secretary),
    path('secretary_reason_post/<id>',views.secretary_reason_post),


    #----------------------------------------

    path('register_user',views.register_user),
    path('login_user',views.login_user),
    path('view_services_user',views.view_services_user),
    path('download_applications',views.download_applications),
    path('changepswd_user',views.changepswd_user),
    path('uploadapp_user',views.uploadapp_user),
    path('sendreq_user',views.sendreq_user),
    path('view_service_status',views.view_service_status),
    path('view_notification_user',views.view_notification_user),
    path('send_complaint_user',views.send_complaint_user),
    path('view_reply_user',views.view_reply_user),
    path('chat_user',views.chat_user),
    path('view_chat_user',views.view_chat_user),
    path('user_forgot_passwd',views.user_forgot_passwd),
    path('user_view_profile',views.user_view_profile),
    path('user_edit_profile',views.user_edit_profile),
    path('status_notify_user',views.status_notify_user)



]
