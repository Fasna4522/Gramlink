from django.db import models

# Create your models here.

class login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    usertype=models.CharField(max_length=100)

class user(models.Model):
    proof=models.CharField(max_length=100)
    name=models.CharField(max_length=100)
    age=models.CharField(max_length=100)
    aadharno=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    wardno=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    housename=models.CharField(max_length=100)
    postoffice=models.CharField(max_length=100)
    pincode=models.CharField(max_length=10)
    phno=models.CharField(max_length=15)
    LOGIN = models.ForeignKey(login,on_delete=models.CASCADE,default=1)

class service(models.Model):
    servicenames=models.CharField(max_length=100)
    serviceinfo=models.CharField(max_length=100)
    validity=models.CharField(max_length=100)
    verificationtype=models.CharField(max_length=100)
    application_form=models.CharField(max_length=100)

class worker(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    phno=models.CharField(max_length=100)
    image=models.CharField(max_length=100)
    aadharno=models.CharField(max_length=100)
    LOGIN = models.ForeignKey(login,on_delete=models.CASCADE,default=1)

class proofs(models.Model):
    proofdate=models.CharField(max_length=100)
    proof=models.CharField(max_length=100)
    SERVICE = models.ForeignKey(service, on_delete=models.CASCADE, default=1)

class wardmember(models.Model):
    name=models.CharField(max_length=100)
    aadharno=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    wardno=models.CharField(max_length=100)
    phno=models.CharField(max_length=100)
    year=models.CharField(max_length=100)
    landmark=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    LOGIN = models.ForeignKey(login, on_delete=models.CASCADE, default=1)


class applications(models.Model):
    application=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    file=models.CharField(max_length=100,default='pending')
    certificate=models.CharField(max_length=100,default='pending')
    validityfromdate=models.CharField(max_length=100)
    validitytodate=models.CharField(max_length=100)
    SERVICE=models.ForeignKey(service,on_delete=models.CASCADE, default=1)
    USER = models.ForeignKey(user, on_delete=models.CASCADE, default=1)

class notification(models.Model):
    title=models.CharField(max_length=100)
    notification=models.CharField(max_length=100)
    date=models.CharField(max_length=100)

class complaint(models.Model):
    complaint=models.CharField(max_length=100)
    reply=models.CharField(max_length=100)
    complaintdate=models.CharField(max_length=100)
    replydate=models.CharField(max_length=100)
    USER = models.ForeignKey(user, on_delete=models.CASCADE, default=1)

class chat (models.Model):
    type=models.CharField(max_length=100)
    message=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    USER = models.ForeignKey(user, on_delete=models.CASCADE, default=1)
    WARDMEMBER = models.ForeignKey(wardmember, on_delete=models.CASCADE, default=1)

class wardmember_proof(models.Model):
    proof=models.CharField(max_length=100)
    file=models.CharField(max_length=100)
    WARDMEMBER = models.ForeignKey(wardmember, on_delete=models.CASCADE, default=1)

class president_secretary(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    aadhar=models.CharField(max_length=100)
    phno=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    landmark=models.CharField(max_length=100)
    joindate=models.CharField(max_length=100)
    LOGIN=models.ForeignKey(login, on_delete=models.CASCADE,default=1)

