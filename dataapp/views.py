from django.http import HttpResponse

def home(request):
    return HttpResponse("Django dataapp is running successfully!")
