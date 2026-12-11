# from django.shortcuts import render
# from django.http import HttpResponse

# # Create your views here.
# def members(request):
#     return HttpResponse("HEYY!!!")

from django.http import HttpResponse
from django.template import loader

def members(request):
    template = loader.get_template("first.html")
    return HttpResponse(template.render())