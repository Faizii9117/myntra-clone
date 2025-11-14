from django.shortcuts import render

# Create your views here.
def dress(request):
    return render(request,'dress.html')
def kurtas(request):
    return render(request,'kurtas.html')
def leggines(request):
    return render(request,'leggines.html')
def skirts(request):
    return render(request,'skirts.html')
def ethnic(request):
    return render(request,'ethnic.html')
def sarees(request):
    return render(request,'sarees.html')
def dupatta(request):
    return render(request,'dupatta.html')