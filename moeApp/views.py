from django.shortcuts import render
from django.http import HttpResponse
 
def index(request):
    return render(request, "index.html")
 
def postuser(request):
    langs = request.POST.getlist("languages", ["python"])
     
    return HttpResponse(f"""
                <div>Вы выбрали как любимый язык программирования: {langs}</div>
            """)
