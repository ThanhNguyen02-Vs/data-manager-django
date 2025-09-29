from django.http import HttpResponse

def home(request):
    return HttpResponse("Data Manager Django - OK")
