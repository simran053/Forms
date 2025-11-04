from django.shortcuts import render

# Create your views here.
from app.models import *
from django.http import HttpResponse

def insert_topic(request):
    if request.method=='POST':
        tn=request.POST['tn']

        TTO = Topic.objects.get_or_create(topic_name=tn)
        if TTO[1]:
            return HttpResponse('Topic is created')
        else:
            return HttpResponse('Given Topic is present')

    return render(request,'insert_topic.html')



def insert_webpage(request):
    LTO=Topic.objects.all()
    d={'LTO':LTO}
    if request.method=='POST':
        tn=request.POST['tn']
        na=request.POST['na']
        ur=request.POST['ur']
        em=request.POST['em']

        TO=Topic.objects.get(topic_name=tn)
        TWO=Webpage.objects.get_or_create(topic_name=TO,name=na,url=ur,email=em)
        if TWO[1]:
            return HttpResponse('Webpage is created')
        else:
            return HttpResponse('Webpage is already exists')
         
        
    return render (request,'insert_webpage.html',d)




def insert_accessrecord(request):
    LWO=Webpage.objects.all()
    d={'LWO':LWO}
    if request.method=='POST':
        wpk=request.POST['wpk']
        au=request.POST['au']
        da=request.POST['da']
        ad=request.POST['ad']

        WO=Webpage.objects.get(pk=wpk)
        TAO=Accessrecord.objects.get_or_create(name=WO,author=au,date=da,address=ad)
        if TAO[1]:
            return HttpResponse('Accessrecord is created')
        else:
            return HttpResponse('Accessrecord is already exists')
        

    return render(request,'insert_accessrecord.html',d)
        



def select_multiple(request):
    LTO=Topic.objects.all()
    d={'LTO':LTO}
    if request.method=='POST':
        ltns=request.POST.getlist('tns')
        print(ltns)
        LWO=Webpage.objects.none()
        for tn in ltns:
            LWO=LWO | Webpage.objects.filter(topic_name=tn)
        d1={'LWO':LWO}
        return render(request,'display_webpage.html',d1)
    return render(request,'select_multiple.html',d)



def checkbox(request):
    LTO=Topic.objects.all()
    d={'LTO':LTO}
    return render(request,'checkbox.html',d)
         