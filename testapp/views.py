from django.shortcuts import render,redirect
from testapp.models import MovieModel
from testapp.forms import MovieModelForm


def home_view(request):
    return render(request,"index.html")

def data_view(request):
    movies=MovieModel.objects.all()
    context={"movies":movies}
    return render(request,"view.html",context)

def add_view(request):
    if request.method=="POST":
        form=MovieModelForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            return redirect("data")
    else:
        form=MovieModelForm()

    context={"form":form}
    return render(request,"fill.html",context)

