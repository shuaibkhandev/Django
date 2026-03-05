from django.http import HttpResponse
from django.shortcuts import render


def home(request):
    # return HttpResponse("HELLO FROM HOME PAGE!")
    return render(request, "website/index.html")