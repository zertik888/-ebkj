from django.shortcuts import render

# Create your views here.
def main(reqwest):
    return render(reqwest, 'main.html')

def bloglist(reqwest):
    return render(reqwest, 'bloglist.html')