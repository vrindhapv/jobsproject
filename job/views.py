from django.shortcuts import render

from django.views.generic import View

from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt

from django.utils.decorators import method_decorator

from job.models import Job

from json import loads

@method_decorator(csrf_exempt,name="dispatch")
class JobListCreateView(View):

    def get(self,request,*args,**kwargs):

        qs =Job.objects.all()

        result =[{"id":j.id,"title":j.title,"location":j.location,"salary":j.salary,"experience":j.experience,"company":j.company}for j in qs]

        return JsonResponse({"message":result,"status":"200 ok"})
    

    def post(self,request,*args,**kwargs):

        data =loads(request.body)

        Job.objects.create(**data)

        return JsonResponse({"message":"created","status":"200 ok"})
    
@method_decorator(csrf_exempt,name="dispatch")
class JobRetrieveUpdateDeleteView(View):

    def get(self,request,*args,**kwargs):

        id =kwargs.get("pk")
        
        qs =Job.objects.get(id=id)

        result ={"id":qs.id,"title":qs.title,"location":qs.location,"salary":qs.salary,"experience":qs.experience,"company":qs.company}

        return JsonResponse({"message":result,"status":"200 ok"})
    
    def delete(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        qs =Job.objects.get(id=id).delete()

        return JsonResponse({"message":"deleted","status":"200 ok"})
    
    def put(self,request,*args,**kwargs):

        id=kwargs.get("pk")

        data =loads(request.body)

        qs =Job.objects.filter(id=id).update(**data)

        return JsonResponse({"message":"updated","status":"200 ok"})
    
    
    


        

        
