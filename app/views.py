from django.shortcuts import render

# Create your views here.
def jinjatags(request):
    d={'name':'Shona','age':23}
    return render(request,'jinjatag.html',d)