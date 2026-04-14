from django.http import HttpResponse


def homepage(request):
    return HttpResponse("From Homepage")
def contactpage(request):
    return HttpResponse("From contactpage")
