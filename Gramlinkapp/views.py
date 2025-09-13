import datetime
import random
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from django.core.files.storage import FileSystemStorage
from django.db.models import Q
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from .models import *

# Create your views here.


def loginn(request):
    return render(request,"loginindex2.html")
    # return render(request,"Login.html")
def login_post(request):
    username = request.POST['textfield']
    password=request.POST['password']
    lobj = login.objects.filter(username=username,password=password)
    if lobj.exists():
        request.session['lid'] = lobj[0].id
        if lobj[0].usertype == 'admin':
            return redirect('/homepage')
        elif lobj[0].usertype == 'worker':
            return redirect('/homepage_clerk')
        elif lobj[0].usertype == 'president':
            return redirect('/ps_homepage')
        elif lobj[0].usertype == 'secretary':
            return redirect('/ps_homepage')
        elif lobj[0].usertype == 'wardmember':
            request.session['lid']=lobj[0].id
            request.session['wid']=wardmember.objects.get(LOGIN=lobj[0].id).id
            return redirect('/wmhome_page')
        elif lobj[0].usertype == 'user':
            return redirect('/homepage')

        else:
            return HttpResponse('<script>alert("please wait");window.location="/"</script>')



    else:
        return HttpResponse("<script> alert('Invalid username or password');window.location='/loginn'</script>" )

def forgot_password(request):
    return render(request,"forgot_pass_new.html")

def forgot_password_post(request):
    em = request.POST['email']
    res=login.objects.filter(username=em)
    if res.exists():
        otp = random.randint(0000,9999)
        request.session['otp'] = str(otp)
        print("this is",otp)

        s = smtplib.SMTP(host='smtp.gmail.com', port=587)
        s.starttls()
        s.login("fasna1415@gmail.com", "qaqj dttb ysox ewyg")
        msg = MIMEMultipart()  # create a message.........."
        msg['From'] = "fasna1415@gmail.com"
        msg['To'] = em
        msg['Subject'] = "Your otp for grama link Website"
        body = "Your Password is:- - " + str(otp)
        msg.attach(MIMEText(body, 'plain'))
        s.send_message(msg)
        request.session['em'] = em

    return redirect('/verify_otp')

def verify_otp(request):
    return render(request,"verify_otp_temp.html")

def verify_otp_post(request):
    op = request.POST['textfield']
    print(op,"aaaaaaaa")
    otp = request.session['otp']
    print(otp,"bbbbbbbbbbbbb")
    if op == otp:
        return HttpResponse("<script> alert('verification successful');window.location='/new_password'</script>")
    else:
        return HttpResponse("<script> alert('Invalid otp');window.location='/verify_otp'</script>")



def new_password(request):
    return render(request,"new_pass_temp.html")

def new_password_post(request):
    np = request.POST['password']
    cp = request.POST['password2']
    em = request.session['em']
    if np == cp:
        login.objects.filter(username=em).update(password=np)
        return HttpResponse("<script> alert('Password changed successfully');window.location='/loginn'</script>")
    else:
        return HttpResponse("<script> alert('password missmatch');window.location='/new_password'</script>")

def change_password(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "CHANGE PASSWORD"
    return render(request,"Admin/change_password.html")
def password_post(request):
    currentpassword=request.POST['password']
    newpassword=request.POST['password2']
    confirmpassword=request.POST['password3']
    x = login.objects.filter(usertype='admin',password=currentpassword)
    if x.exists():
        if newpassword==confirmpassword:
            login.objects.filter(usertype='admin').update(password=confirmpassword)
            return HttpResponse("<script> alert('Password updated');window.location='/'</script>" )
        else:
            return HttpResponse("<script> alert('Password mismatch'); window.location='/'</script>")
    else:
        return HttpResponse("<script> alert('Password does not exist');window.location='/'</script>" )

def logout(request):
    return  HttpResponse("<script> alert('Log out successfully');window.location='/'</script>" )

    
def add_notification(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "ADD NOTIFICATION"
    return render(request,"Admin/add_notification.html")
def addnotification_post(request):
    title=request.POST['textfield']
    notifications=request.POST['textarea']
    date=datetime.datetime.now().strftime("%Y-%m-%d")
    data = notification.objects.filter(title=title)
    if data.exists():
        return HttpResponse('<script>alert("Service already added");window.location="/view_notification#home"</script>')
    else:

        obj=notification()
        obj.title=title
        obj.date=date
        obj.notification=notifications
        obj.save()
        return  HttpResponse('<script>alert("added");window.location="/view_notification#home"</script>')

    
def edit_notification(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "EDIT NOTIFICATION"
    data = notification.objects.get(id=id)
    return render(request ,"Admin/edit_notification.html",{"data":data,"id":id})

def editnotification_post(request,id):
    title = request.POST['textfield']
    notifications = request.POST['textarea']
    date = datetime.datetime.now().strftime("%Y-%m-%d")
    notification.objects.filter(id=id).update(title=title,notification=notifications,date=date)
    return HttpResponse('<script>alert("Updated");window.location="/view_notification#home"</script>')
    
def view_notification(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW NOTIFICATION"
    data = notification.objects.all()
    return render(request,"Admin/view_notification.html",{"data":data})

def delete_notification(request,id):
    notification.objects.get(id=id).delete()
    return HttpResponse('<script>alert("Deleted");window.location="/view_notification#home"</script>')

def add_proof(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "ADD PROOF"
    return render(request,"Admin/add_proof.html",{"id":id})
def addproof_post(request,id):
    proofdate=request.POST['textfield']
    proof=request.POST['text1']

    obj=proofs()
    obj.proofdate=proofdate
    obj.proof=proof
    obj.SERVICE_id=id
    obj.save()
    return HttpResponse('<script>alert("added");window.location="/view_service#home"</script>')

def edit_proof(request,id):
    data=proofs.objects.get(id=id)
    request.session['head'] = "EDIT PROOF"
    return render(request,"Admin/edit_proof.html",{"data":data,"id":id})
def editproof_post(request,id):
    serid=request.session['serid']
    proofdate = request.POST['textfield']
    proof = request.POST['text1']
    proofs.objects.filter(id=id).update(proofdate=proofdate,proof=proof)
    return HttpResponse('<script>alert("Edited");window.location="/view_proof/'+str(serid)+'#home"</script>')

def view_proof(request,id):
    request.session['serid']=id
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW PROOF"
    data = proofs.objects.filter(SERVICE=id)
    return render(request,"Admin/view_proof.html",{"data":data})

def delete_proof(request,id):
    proofs.objects.filter(id=id).delete()
    return HttpResponse('<script>alert("Deleted");window.location="/view_service#home"</script>')

def add_service(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "ADD SERVICE"
    return render(request,"Admin/add_service.html")
def addservice_post(request):
    servicename=request.POST['textfield']
    serviceinfo=request.POST['textarea']
    validity=request.POST['select1']
    verificationtype=request.POST['select']
    application_form = request.FILES['application']
    dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    fs = FileSystemStorage()
    fs.save(r"C:\Users\ccuse\PycharmProjects\Gramlinks\Gramlinkapp\static\worker\\" + dt + '.pdf', application_form)
    path = '/static/worker/' + dt + '.pdf'
    data = service.objects.filter(servicenames=servicename)
    if data.exists():
        return HttpResponse('<script>alert("Service already exist");window.location="/view_service#home"</script>')
    else:
        obj=service()
        obj.servicenames=servicename
        obj.serviceinfo=serviceinfo
        obj.validity=validity
        obj.application_form=path
        obj.save()
        obj.verificationtype=verificationtype
        obj.save()
        return HttpResponse('<script>alert("added");window.location="/view_service#home"</script>')

def edit_service(request,id):
    data = service.objects.get(id=id)
    request.session['head'] = "EDIT SERVICE"
    return render(request,"Admin/edit_service.html",{"data":data,"id":id})

def editservice_post(request,id):
    servicename = request.POST['textfield']
    serviceinfo = request.POST['textarea']
    validity = request.POST['select1']
    verificationtype = request.POST['select']
    if 'application' in request.FILES:
        application_form = request.FILES['application']
        dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        fs = FileSystemStorage()
        fs.save(r"C:\Users\ccuse\PycharmProjects\Gramlinks\Gramlinkapp\static\worker\\" + dt + '.pdf', application_form)
        path = '/static/worker/' + dt + '.pdf'
        service.objects.filter(id=id).update(servicenames=servicename,serviceinfo=serviceinfo,validity=validity,verificationtype=verificationtype,application_form=path)

    service.objects.filter(id=id).update(servicenames=servicename, serviceinfo=serviceinfo, validity=validity,
                                         verificationtype=verificationtype)
    return HttpResponse('<script>alert("Edited");window.location="/view_service#home"</script>')


def view_service(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW SERVICE"
    data = service.objects.all()
    return render(request,"Admin/view_service.html",{"data":data})

def delete_service(request,id):
    service.objects.filter(id=id).delete()
    return HttpResponse('<script>alert("Deleted");window.location="/view_service#home"</script>')


def add_ps(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "ADD SECRETARY"
    return render(request,"Admin/add_president_secretary.html")

def addps_post(request):
    name=request.POST['textfield']
    aadhar=request.POST['textfield9']
    email=request.POST['textfield2']
    phno=request.POST['textfield3']
    place=request.POST['textfield4']
    landmark=request.POST['textfield5']
    joindate=request.POST['textfield6']
    pswr = random.randint(0000, 9999)
    # type=request.POST['select']

    data = login.objects.filter(username=email)
    if data.exists():
        return HttpResponse(
            '<script>alert("Secretary already exist");window.location="/view_ps#home"</script>')
    else:
        obj1 = login()
        obj1.username = email
        obj1.password = pswr
        obj1.usertype = 'secretary'
        obj1.save()

        s = smtplib.SMTP(host='smtp.gmail.com', port=587)
        s.starttls()
        s.login("fasna1415@gmail.com", "qaqj dttb ysox ewyg")
        msg = MIMEMultipart()  # create a message.........."
        msg['From'] = "fasna1415@gmail.com"
        msg['To'] = email
        msg['Subject'] = "Your Password for grama link Website"
        body = "Your Password is:- - " + str(pswr)
        msg.attach(MIMEText(body, 'plain'))
        s.send_message(msg)

        obj = president_secretary()
        obj.name = name
        obj.aadhar=aadhar
        obj.email = email
        obj.phno = phno
        obj.place = place
        obj.landmark = landmark
        obj.joindate=joindate
        # obj.type=type
        obj.LOGIN = obj1
        obj.save()
        return HttpResponse('<script>alert("Added");window.location="/view_ps#home"</script>')

def edit_ps(request,id):
    data=president_secretary.objects.get(id=id)
    request.session['head'] = "EDIT SECRETARY"
    return render(request,'Admin/edit_president_secretary.html',{"data":data,"id":id})

def editps_post(request,id):
    name = request.POST['textfield']
    aadhar=request.POST['textfield9']
    email = request.POST['textfield2']
    phno = request.POST['textfield3']
    place = request.POST['textfield4']
    landmark = request.POST['textfield5']
    joindate = request.POST['textfield6']
    president_secretary.objects.filter(id=id).update(name=name,email=email,aadhar=aadhar,phno=phno,place=place,landmark=landmark,joindate=joindate)
    return HttpResponse('<script>alert("Edited");window.location="/view_ps#home"</script>')

def view_ps(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW SECRETARY"
    data=president_secretary.objects.all()
    return render(request,"Admin/view_president_secretary.html",{"data":data})


def add_wardmember(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "ADD WARDMEMBER"
    return render(request,"Admin/add_wardmember.html")
def addwm_post(request):
    name=request.POST['textfield']
    aadharno=request.POST['textfield8']
    place=request.POST['textfield2']
    wardno=request.POST['textfield3']
    phno=request.POST['textfield4']
    year=request.POST['textfield5']
    landmark=request.POST['textfield6']
    email=request.POST['textfield7']
    pswr = random.randint(0000, 9999)

    data = wardmember.objects.filter(wardno=wardno,LOGIN__username =email)
    if data.exists():
        return HttpResponse('<script>alert("Wardmember already exist");window.location="/view_wardmember#home"</script>')
    else:
        obj1 = login()
        obj1.username = email
        obj1.password = random.randint(0000, 9999)
        obj1.usertype = 'wardmember'
        obj1.save()

        s = smtplib.SMTP(host='smtp.gmail.com', port=587)
        s.starttls()
        s.login("fasna1415@gmail.com", "qaqj dttb ysox ewyg")
        msg = MIMEMultipart()  # create a message.........."
        msg['From'] = "fasna1415@gmail.com"
        msg['To'] = email
        msg['Subject'] = "Your Password for grama link Website"
        body = "Your Password is:- - " + str(pswr)
        msg.attach(MIMEText(body, 'plain'))
        s.send_message(msg)

        obj=wardmember()
        obj.name=name
        obj.aadharno=aadharno
        obj.place=place
        obj.wardno=wardno
        obj.phno=phno
        obj.year=year
        obj.landmark=landmark
        obj.email=email
        obj.LOGIN = obj1
        obj.save()
        return HttpResponse('<script>alert("added");window.location="/view_wardmember#home"</script>')

def edit_wardmember(request,id):
    data=wardmember.objects.get(id=id)
    request.session['head'] = "EDIT WARDMEMBER"
    return render(request,"Admin/edit_wardmember.html",{"data":data,"id":id})
def editwm_post(request,id):
    name = request.POST['textfield']
    aadharno = request.POST['textfield8']
    place = request.POST['textfield2']
    wardno = request.POST['textfield3']
    phno = request.POST['textfield4']
    year = request.POST['textfield5']
    landmark = request.POST['textfield6']
    email = request.POST['textfield7']
    wardmember.objects.filter(id=id).update(name=name,aadharno=aadharno,place=place,wardno=wardno,phno=phno,year=year,landmark=landmark,email=email)
    return HttpResponse('<script>alert("Updated");window.location="/view_wardmember#home"</script>')

def view_wardmember(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW WARDMEMBER"
    data = wardmember.objects.all()
    return render(request,"Admin/view_wardmember.html",{"data":data})

def delete_wardmember(request,id):
    login.objects.filter(id=id).delete()
    return HttpResponse('<script>alert("Deleted");window.location="/view_wardmember#home"</script>')

def delete_ps(request,id):
    login.objects.filter(id=id).delete()
    return HttpResponse('<script>alert("Deleted");window.location="/view_ps#home"</script>')

def view_applications(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW APPLICATION"
    data=applications.objects.all()
    return render(request,"Admin/view_applications.html",{"data":data})

def add_worker(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "ADD CLERK"
    return render(request,"Admin/add_worker.html")
def addworker_post(request):
    name=request.POST['textfield']
    aadharno=request.POST['textfield2']
    place=request.POST['textfield3']
    phno=request.POST['textfield4']
    email=request.POST['textfield5']
    image=request.FILES['fileField']
    dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    fs = FileSystemStorage()
    fs.save(r"C:\Users\ccuse\PycharmProjects\Gramlinks\Gramlinkapp\static\worker\\"+dt+'.jpg',image)
    path='/static/worker/'+dt+'.jpg'
    pswr = random.randint(0000, 9999)


    data = login.objects.filter(username=email)
    if data.exists():
        return HttpResponse(
            '<script>alert("Clerk already exist");window.location="/view_worker#home"</script>')
    else:
        obj1 = login()
        obj1.username = email
        obj1.password = random.randint(0000, 9999)
        obj1.usertype = 'worker'
        obj1.save()

        s = smtplib.SMTP(host='smtp.gmail.com', port=587)
        s.starttls()
        s.login("fasna1415@gmail.com", "qaqj dttb ysox ewyg")
        msg = MIMEMultipart()  # create a message.........."
        msg['From'] = "fasna1415@gmail.com"
        msg['To'] = email
        msg['Subject'] = "Your Password for grama link Website"
        body = "Your Password is:- - " + str(pswr)
        msg.attach(MIMEText(body, 'plain'))
        s.send_message(msg)
        obj=worker()
        obj.name=name
        obj.aadharno=aadharno
        obj.place=place
        obj.phno=phno
        obj.email=email
        obj.image=path
        obj.LOGIN = obj1
        obj.save()
        return HttpResponse('<script>alert("added");window.location="/view_worker#home"</script>')


def edit_worker(request,id):
    data=worker.objects.get(id=id)
    request.session['head'] = "EDIT CLERK"
    return render(request,"Admin/edit_worker.html",{"data":data,"id":id})
def editworker_post(request,id):
    name = request.POST['textfield']
    aadharno = request.POST['textfield2']
    place = request.POST['textfield3']
    phno = request.POST['textfield4']
    email = request.POST['textfield5']
    image = request.POST['fileField']
    # dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    # fs = FileSystemStorage()
    # fs.save(r"C:\Users\ccuse\PycharmProjects\Gramlinks\Gramlinkapp\static\worker\\" + dt + '.png', image)
    # path = '/static/worker/' + dt + '.png'
    worker.objects.filter(id=id).update(name=name,aadharno=aadharno,place=place,phno=phno,email=email,image=image)
    return HttpResponse('<script>alert("Updated");window.location="/view_worker#home"</script>')

def view_worker(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW CLERK"
    data = worker.objects.all()
    return render(request,"Admin/view_worker.html",{"data":data})

def delete_worker(request,id):
    login.objects.filter(id=id).delete()
    return HttpResponse('<script>alert("Deleted");window.location="/view_worker#home"</script>')

def view_complaint(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW COMPLAINT"
    data = complaint.objects.all()
    return render(request,"Admin/view_complaint.html",{"data":data})


def send_reply(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "SEND REPLY"
    return render(request,"Admin/send_reply.html",{"id":id})
def sendreply_post(request,id):
    reply=request.POST['textarea']
    complaint.objects.filter(id = id).update(reply = reply,replydate = datetime.datetime.now().date())
    return HttpResponse('<script>alert("Reply sent");window.location="/view_complaint#home"</script>')

def homepage(request):
    request.session['head'] = ""
    return render(request,"Admin/index.html")
    # return render(request,"Admin/homepage.html")

def forward(request,id):
    applications.objects.filter(id=id).update(status='Forwarded')
    return HttpResponse('<script>alert("Forwarded");window.location="/uploaded_application#home"</script>')

def approved_applications2(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "APPROVED APPLICATION"
    data=applications.objects.filter(status='Approved')
    return render(request,"Ward Member/approved_applications2.html",{"data":data})


# =====================================Clerk====================================================================


def approved_applications(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "APPROVED APPLICATION"
    data=applications.objects.filter(status='Verified')
    # data=applications.objects.filter(status='Verified',file="pending")
    return render(request,"Clerk/approved_applications.html",{"data":data})

def rejected_applications(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "REJECTED APPLICATION"
    data=applications.objects.filter(~Q(status='approved'),~Q(status='verified'),~Q(status='pending'),~Q(status='forwarded'),~Q(status='uploaded'),~Q(status='completed'))
    return render(request,"Clerk/rejected_applications.html",{"data":data})

def wchange_password(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "CHANGE PASSWORD"
    return render(request,"Clerk/change_password.html")
def wpassword_post(request):
    currentpassword=request.POST['password']
    newpassword=request.POST['password2']
    confirmpassword=request.POST['password3']
    x = login.objects.filter(usertype='clerk',password=currentpassword)
    if x.exists():
        if newpassword==confirmpassword:
            login.objects.filter(usertype='clerk').update(password=confirmpassword)
            return HttpResponse("<script> alert('Password updated');window.location='/'</script>" )
        else:
            return HttpResponse("<script> alert('Password mismatch'); window.location='/'</script>")
    else:
        return HttpResponse("<script> alert('Password does not exist');window.location='/'</script>" )

def view_request_from_user(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "NEW APPLICATION"
    data = applications.objects.filter(status__in=('approved','pending'))
    return render(request,"Clerk/pending_applications.html",{'data':data})

def approve_app(request,id):
    applications.objects.filter(id=id).update(status='Verified')
    return HttpResponse('<script>alert("Approved");window.location="/approved_applications#home"</script>')

# def reject_app(request,id):
#     applications.objects.filter(id=id).update(status='Rejected')
#     return HttpResponse('<script>alert("Rejected");window.location="/pending_applications"</script>')

def send_reason_clerk(request,id):
    request.session['head'] = "SEND REASON"
    return render(request,"Clerk/send_reason.html",{"id":id})

def clerk_reason_post(request,id):
    rsn=request.POST['textarea']
    applications.objects.filter(id=id).update(status=rsn)
    return HttpResponse('<script>alert("Send reason");window.location="/rejected_applications#home"</script>')


def upload_document(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "UPLOADED DOCUMENT"
    return render(request,"Clerk/upload_document.html",{'id':id})

def uploaddoc_post(request,id):
    from datetime import timedelta
    choosefile=request.FILES['fileField1']
    dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    fs = FileSystemStorage()
    fs.save(r"C:\Users\ccuse\PycharmProjects\Gramlinks\Gramlinkapp\static\document\\" + dt + '.pdf',choosefile)
    path = '/static/document/' + dt + '.pdf'
    val = applications.objects.get(id=id).SERVICE.validity
    print(val,"oooooo")
    from dateutil.relativedelta import relativedelta
    if val == '1 month':
        valdate = datetime.datetime.now() + relativedelta(months=1)
        print(valdate.strftime("%Y-%m-%d %H:%M:%S"), "1")
        applications.objects.filter(id=id).update(certificate=path, status='uploaded',validityfromdate = datetime.datetime.now().date(),validitytodate=valdate.strftime("%Y-%m-%d"))
    elif val == '3 month':
        valdate = datetime.datetime.now() + relativedelta(months=3)
        print(valdate.strftime("%Y-%m-%d %H:%M:%S"), "2")
        applications.objects.filter(id=id).update(certificate=path, status='uploaded',
                                                  validityfromdate=datetime.datetime.now().date(),
                                                  validitytodate=valdate.strftime("%Y-%m-%d"))

    elif val == '6 month':
        valdate = datetime.datetime.now() + relativedelta(months=6)
        print(valdate.strftime("%Y-%m-%d %H:%M:%S"), "3")
        applications.objects.filter(id=id).update(certificate=path, status='uploaded',
                                                  validityfromdate=datetime.datetime.now().date(),
                                                  validitytodate=valdate.strftime("%Y-%m-%d"))

    elif val == '1 year':
        valdate = datetime.datetime.now() + relativedelta(years=1)
        print(valdate.strftime("%Y-%m-%d %H:%M:%S"), "4")
        applications.objects.filter(id=id).update(certificate=path, status='uploaded',
                                                  validityfromdate=datetime.datetime.now().date(),
                                                  validitytodate=valdate.strftime("%Y-%m-%d"))

    elif val == 'Lifelong':
        valdate = 'Lifelong'
        print(valdate, "5")
        applications.objects.filter(id=id).update(certificate=path, status='uploaded',
                                                  validityfromdate=datetime.datetime.now().date(),
                                                  validitytodate='Lifelong')

    return HttpResponse('<script>alert("File added");window.location="/uploaded_application#home"</script>')



def uploaded_application(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "UPLOADED APPLICATION"
    data=applications.objects.filter(~Q(file='pending'),status='uploaded')
    print("dataaa",data)
    return render(request,"Clerk/uploaded_application.html",{"data":data})

def wview_service(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VIEW SERVICES"
    data=service.objects.all()
    return render(request,"Clerk/view_service.html",{"data":data})

def homepage_clerk(request):
    request.session['head'] = ""
    return render(request,"Clerk/indexclerk.html")


def view_verifiedapp(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")

    request.session['head'] = "VERIFIED APPLICATION"
    data=applications.objects.filter(status='Verified')
    return render(request, "Clerk/uploaded_application.html", {"data": data})


##################################################ward member########################################################################


def add_chat(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "ADD CHAT"
    return render(request,"Ward Member/add_chat.html")

def wmchange_password(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "CHANGE PASSWORD"
    return render(request,"Ward Member/change_password.html")
def wmpassword_post(request):
    currentpassword=request.POST['password']
    newpassword=request.POST['password2']
    confirmpassword=request.POST['password3']
    x = login.objects.filter(id = request.session['lid'],password=currentpassword)
    if x.exists():
        if newpassword==confirmpassword:
            login.objects.filter(id =request.session['lid']).update(password=confirmpassword)
            return HttpResponse("<script> alert('Password updated');window.location='/'</script>" )
        else:
            return HttpResponse("<script> alert('Password mismatch'); window.location='/wmchange_password'</script>")
    else:
        return HttpResponse("<script> alert('Password does not exist');window.location='/wmchange_password'</script>" )


def wmview_applications(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "APPLICATIONS"
    return render(request,"Ward Member/view_applications.html")


def send_reason_wardmember(request,id):
    request.session['head'] = "SEND REASON"
    return render(request,"Ward Member/send_reason.html",{"id":id})

def wardmember_reason_post(request,id):
    rsn=request.POST['textarea']
    applications.objects.filter(id=id).update(status=rsn)
    return HttpResponse('<script>alert("Send reason");window.location="/view_requestuser#home"</script>')

def view_chat(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "CHAT"
    return render(request,"Ward Member/view_chat.html")


def wmview_notification(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "NOTIFICATION"
    data = notification.objects.all()
    return render(request,"Ward Member/view_notification.html",{"data":data})

def wmview_service(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "SERVICES"
    data=service.objects.all()
    return render(request,"Ward Member/view_service.html",{"data":data})

def view_requestuser(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "REQUEST FROM USER"
    wrd = wardmember.objects.get(id=request.session['wid']).wardno
    data = applications.objects.filter(status='pending',SERVICE__verificationtype='Ward member',USER__wardno=wrd)
    return render(request,"Ward Member/pending_applications.html",{'data':data})

def approve_app3(request,id):
    applications.objects.filter(id=id).update(status='approved')
    return HttpResponse('<script>alert("Approved");window.location="/verified_request#home"</script>')


def verified_request(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VERIFIED REQUEST"
    wrd = wardmember.objects.get(id=request.session['wid']).wardno
    data=applications.objects.filter(status="approved",USER__wardno=wrd)
    return render(request,"Ward Member/verified_request.html",{"data":data})

def wardmember_proof(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "WARDMEMBER PROOF"
    data = proofs.objects.filter(SERVICE=id)
    arr = []
    for i in data:
         data=wardmember_proof.objects.filter(PROOF=i.id)
         if data.exists():
             arr.append(data[0])
    return render(request,"Ward Member/wardmember_proof.html",{"data":arr})

def chatt(request,u):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head']="CHAT"
    request.session['uid'] = u
    return render(request,'Ward Member/chat.html',{'u':u})



def chatsnd(request,u):
        d=datetime.datetime.now().strftime("%Y-%m-%d")
        # t=datetime.datetime.now().strftime("%H:%M:%S")
        # c = request.session['lid']

        b=request.POST['n']
        print(b)
        print(u,"userrrrrrrrrr")
        m=request.POST['m']
        cc = wardmember.objects.get(LOGIN=request.session['lid'])

        print("cccccccccc",cc)
        uu = user.objects.get(id=request.session['uid'])
        obj=chat()
        obj.date=d
        obj.type='Ward Member'
        obj.WARDMEMBER=cc
        obj.USER=uu
        obj.message=m
        obj.save()

        print(obj)
        v = {}
        if int(obj) > 0:
            v["status"] = "ok"
        else:
            v["status"] = "error"
        r = JsonResponse.encode(v)
        return r
    # else:
    #     return redirect('/')

def chatrply(request):
        c= request.session['wid']
        print(c,"cccccccccc")
        cc=wardmember.objects.get(id=c)
        uu=user.objects.get(id=request.session['uid'])
        res = chat.objects.filter(WARDMEMBER=cc,USER=uu)
        print(res)
        v = []
        if len(res) > 0:
            print(len(res))
            for i in res:
                v.append({
                    'type':i.type,
                    'chat':i.message,
                    "upic":"",
                    'name':i.USER.name,
                    'dtime':i.date,
                    'tname':i.WARDMEMBER.name,
                })
            # print(v)
            return JsonResponse({"status": "ok", "data": v, "id": cc.id})
        else:
            return JsonResponse({"status": "error"})


def add_user(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "CHAT USERS"
    wrd = wardmember.objects.get(id = request.session['wid']).wardno
    data=user.objects.filter(wardno=wrd)
    return render(request,"Ward Member/add_user.html",{"data":data})


def wmhome_page(request):
    request.session['head'] = ""
    return render(request,"Ward Member/indexwardmember.html")




################################public##################################################################################

def pview_service(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "SERVICES"
    data=service.objects.all()
    return render(request,"Public/view_service.html",{"data":data})

def pview_notification(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "NOTIFICATION"
    data = notification.objects.all()
    return render(request,"Public/view_notification.html",{"data":data})

def public_homepage(request):
    data = service.objects.all()
    data2 = notification.objects.all()

    return render(request,"indexpublic.html",{"data":data,"data2":data2})

#########################president/secretary############################################################################

def verifiedapp(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "VERIFIED APPLICATIONS"
    data = applications.objects.filter(status="completed")
    return render(request,"President_Secretary/view_verifiedapp.html",{"data":data})

def view_app(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "APPLICATIONS"
    data=applications.objects.filter(status="forwarded")
    return render(request,"President_Secretary/view_applications.html",{"data":data})

def approve_app2(request,id):
    applications.objects.filter(id=id).update(status='completed')
    usem = applications.objects.get(id = id).USER.email
    ser = applications.objects.get(id = id).SERVICE.servicenames

    s = smtplib.SMTP(host='smtp.gmail.com', port=587)
    s.starttls()
    s.login("fasna1415@gmail.com", "qaqj dttb ysox ewyg")
    msg = MIMEMultipart()  # create a message.........."
    msg['From'] = "fasna1415gmail.com"
    msg['To'] = usem
    msg['Subject'] = "Your application for the service completed"
    body = "Your application is:- - " + str(ser)
    msg.attach(MIMEText(body, 'plain'))
    s.send_message(msg)

    return HttpResponse('<script>alert("Approved");window.location="/verifiedapp#home"</script>')

# def reject_app2(request,id):
#     applications.objects.filter(id=id).update(status='rejected')
#     return HttpResponse('<script>alert("Rejected");window.location="/view_applications"</script>')

def send_reason_secretary(request,id):
    request.session['head'] = "SEND REASON"
    return render(request,"President_Secretary/send_reason.html",{"id":id})

def secretary_reason_post(request,id):
    rsn=request.POST['textarea']
    applications.objects.filter(id=id).update(status=rsn)
    return HttpResponse('<script>alert("Send reason");window.location="/view_app#home"</script>')

def view_rejected(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "REJECTED APPLICATIONS"
    data = applications.objects.filter(~Q(status='approved'), ~Q(status='verified'), ~Q(status='pending'),~Q(status='completed'),~Q(status='forwarded'))
    return render(request,"President_Secretary/rejected_applications.html",{"data":data})

def ps_homepage(request):
    request.session['head'] = ""
    return render(request,"President_Secretary/indexps.html")

def pschange_password(request):
    if 'lid' not in request.session:
        return HttpResponse("<script> alert('session expired...login again');window.location='/'</script>")
    request.session['head'] = "CHANGE PASSWORD"
    return render(request,"President_Secretary/change_password.html")
def pspassword_post(request):
    currentpassword=request.POST['password']
    newpassword=request.POST['password2']
    confirmpassword=request.POST['password3']
    x = login.objects.filter(id = request.session['lid'],password=currentpassword)
    if x.exists():
        if newpassword==confirmpassword:
            login.objects.filter(id =request.session['lid']).update(password=confirmpassword)
            return HttpResponse("<script> alert('Password updated');window.location='/'</script>" )
        else:
            return HttpResponse("<script> alert('Password mismatch'); window.location='/pschange_password'</script>")
    else:
        return HttpResponse("<script> alert('Password does not exist');window.location='/pschange_password'</script>" )

#######################################User############################################################################

def register_user(request):
    proof=request.FILES['proof']
    print("proof",proof)
    dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    fs = FileSystemStorage()
    fs.save(r"C:\Users\ccuse\PycharmProjects\Gramlinks\Gramlinkapp\static\userproof\\" + dt + '.jpg', proof)
    path = '/static/userproof/' + dt + '.jpg'
    name=request.POST['name']
    age=request.POST['age']
    aadharno=request.POST['aadharno']
    email=request.POST['email']
    phno=request.POST['phone']
    place=request.POST['place']
    housename=request.POST['housename']
    postoffice=request.POST['postoffice']
    pincode=request.POST['pincode']
    wardno=request.POST['wardno']
    newpassword=request.POST['newpassword']
    confirmpassword=request.POST['confirmpassword']

    if newpassword == confirmpassword:
        obj1 = login()
        obj1.username = name
        obj1.password=newpassword
        obj1.usertype = 'user'
        obj1.save()
        obj = user()
        obj.proof=path
        obj.name=name
        obj.age=age
        obj.aadharno=aadharno
        obj.email=email
        obj.phno=phno
        obj.place=place
        obj.housename=housename
        obj.postoffice=postoffice
        obj.pincode=pincode
        obj.wardno=wardno
        obj.LOGIN = obj1

        obj.save()

        return JsonResponse({"status":"ok"})

def login_user(request):
    username=request.POST['username']
    password=request.POST['password']
    lobj = login.objects.filter(username=username, password=password)
    if lobj.exists():
        lid = lobj[0].id
        type = lobj[0].usertype
        user_obj=user.objects.get(LOGIN_id=lid)
        war_mem=wardmember.objects.filter(wardno=user_obj.wardno)
        wid=0
        wname=""
        if war_mem.exists():
            stat="yes"
            wid=war_mem[0].id
            wname=war_mem[0].name
        else:
            stat="no"
        return JsonResponse({"status":"ok","lid":lid,"type":type, "stat":stat, "wid":wid, "wname":wname})
    else:
        return JsonResponse({"status":None})

def view_services_user(request):
    data = service.objects.all()
    ar = []
    for i in data:
        ar.append(
            {
                "id":i.id,
                "servicename":i.servicenames,
                "serviceinfo":i.serviceinfo,
                "validity":i.validity,
                "verificationtype":i.verificationtype,
                "file":i.application_form
            }
        )
        print("arrrrr")

    return JsonResponse({"status":"ok","data":ar})

def download_applications(request):
    return JsonResponse({"status":"ok"})

def changepswd_user(request):
    lid=request.POST['lid']

    currentpassword=request.POST['currentpassword']
    newpassword=request.POST['newpassword']
    confirmpassword=request.POST['confirmpassword']

    x = login.objects.filter(id=lid, password=currentpassword)
    if x.exists():
        if newpassword == confirmpassword:
            login.objects.filter(id=lid).update(password=confirmpassword)
            return JsonResponse({"status":"ok"})
        else:
            return JsonResponse({"status":"ok"})
    else:
        return JsonResponse({"status":"ok"})

def uploadapp_user(request):
    lid=request.POST['lid']
    sid=request.POST['sid']
    title=request.POST['title']
    choosefile = request.FILES['application']
    dt = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    fs = FileSystemStorage()
    fs.save(r"C:\Users\ccuse\PycharmProjects\Gramlinks\Gramlinkapp\static\document\\" + dt + '.jpg', choosefile)
    path = '/static/document/' + dt + '.jpg'


    obj=applications()
    obj.application=title
    obj.date=datetime.datetime.now().strftime("%Y-%m-%d")
    obj.status="pending"
    obj.file=path
    obj.validityfromdate="pending"
    obj.validitytodate="pending"
    obj.USER_id = user.objects.get(LOGIN=lid).id
    obj.SERVICE_id = sid
    obj.save()
    return JsonResponse({"status":"ok"})

def sendreq_user(request):
    return JsonResponse({"status":"ok"})

def view_service_status(request):
    lid=request.POST['lid']
    data=applications.objects.filter(USER__LOGIN_id=lid)
    ar=[]
    for i in data:
        ar.append(
            {
                "id":i.id,
                "services":i.application,
                "status":i.status,
                "date":i.date,
                "file":i.file,
                "c":i.certificate,
                "validity":i.validityfromdate + " - " + i.validitytodate
            }
        )
    return JsonResponse({"status":"ok","data":ar})
#
def status_notify_user(request):
    lid=request.POST['lid']
    lastid=request.POST['lastid']

    print(lid,"lidddddddd")
    data = applications.objects.filter(USER__LOGIN=lid, status="completed", id__gt=lastid)
    count1=data.count()
    print(lastid, count1,"countttttttt")
    ar = []
    for i in data:
        lastid=i.id


    return JsonResponse({"status":"ok","ln":count1, "lastid":lastid})




def view_notification_user(request):
    data=notification.objects.all()
    ar=[]
    for i in data:
        ar.append(
            {
                "id":i.id,
                "title":i.title,
                "notification":i.notification,
                "date":i.date
            }
        )

    return JsonResponse({"status":"ok","data":ar})

def send_complaint_user(request):
    complaints=request.POST['complaint']
    lid=request.POST['lid']
    obj=complaint()
    obj.complaint=complaints
    d=datetime.datetime.now().strftime("%Y-%m-%d")
    obj.complaintdate=d
    obj.reply=" pending"
    obj.replydate= "pending"
    obj.USER = user.objects.get(LOGIN=lid)

    obj.save()
    return JsonResponse({"status":"ok"})

def view_reply_user(request):
    lid=request.POST['lid']
    data = complaint.objects.filter(USER__LOGIN_id=lid)
    ar= []
    for i in data:
        ar.append(
            {
                "complaint":i.complaint,
                "complaintdate":i.complaintdate,
                "reply":i.reply,
                "replydate":i.replydate
            }

        )

    return JsonResponse({"status": "ok", "data": ar})



def chat_user(request):
    lid=request.POST['lid']

    message=request.POST['message']
    obj=chat()
    obj.type="user"
    obj.message=message
    obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
    obj.USER = user.objects.get(LOGIN=lid)
    no=user.objects.get(LOGIN=lid).wardno
    a1=wardmember.objects.get(wardno=no).id
    # a=a1[0].id
    print(a1,"wardddddd")
    obj.WARDMEMBER_id=a1
    obj.save()
    return JsonResponse({"status":"ok"})


def view_chat_user(request):
    uid=request.POST['lid']
    lastmsgid=request.POST['lastmsgid']
    no = user.objects.get(LOGIN=uid).wardno
    a1 = wardmember.objects.get(wardno=no).id
    # a=a1[0].id
    print(a1, "wardddddd")
    print("uiddddddd",uid)
    data=chat.objects.filter(USER__LOGIN=uid,WARDMEMBER=a1, id__gt=lastmsgid)
    ar=[]
    for i in data:
        ar.append(
            {
                "chat":i.message,
                "date":i.date,
                "type":i.type,
                "userid":i.USER.name,
                "id":i.id,
            }
        )
    print(ar,"arrrrrrrr")
    return JsonResponse({"status":"ok","data":ar})



def user_forgot_passwd(request):
    email=request.POST['email']
    res=login.objects.filter(username=email)
    if res.exists():
        res=res[0]
        psw=res.password

        s = smtplib.SMTP(host='smtp.gmail.com', port=587)
        s.starttls()
        s.login("fasna1415@gmail.com", "qaqj dttb ysox ewyg")
        msg = MIMEMultipart()  # create a message.........."
        msg['From'] = "fasna1415@gmail.com"
        msg['To'] = email
        msg['Subject'] = "Password"
        body = "Your Password for gram link website is:- - " + str(psw)
        msg.attach(MIMEText(body, 'plain'))
        s.send_message(msg)
        return JsonResponse({"status": "ok"})
    else:
        return JsonResponse({"status":"no"})


def user_view_profile(request):
    lid=request.POST['lid']
    data=user.objects.get(LOGIN=lid)
    return JsonResponse({"status":"ok","name":data.name,"age":data.age,"aadharno":data.aadharno,"email":data.email,"wardno":data.wardno,"place":data.place,"housename":data.housename,"postoffice":data.postoffice,"pincode":data.pincode,"phone":data.phno,"proof":data.proof})

def user_edit_profile(request):
    lid=request.POST['lid']
    proof=request.POST['proof']
    name=request.POST['name']
    age=request.POST['age']
    aadharno=request.POST['aadharno']
    email=request.POST['email']
    phone=request.POST['phone']
    place=request.POST['place']
    housename=request.POST['housename']
    postoffice=request.POST['postoffice']
    pincode=request.POST['pincode']
    wardno=request.POST['wardno']
    user.objects.filter(LOGIN=lid).update(name=name,age=age,proof=proof,aadharno=aadharno,email=email,phno=phone,place=place,housename=housename,postoffice=postoffice,pincode=pincode,wardno=wardno)
    return JsonResponse({"status":"ok"})