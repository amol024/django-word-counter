from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,"home.html")

def count(request):
    if request.method == "POST":
        paragraph = request.POST.get('paragraph')
        words = paragraph.split()
        total_words = len(words)
        # word_frequencies = Counter(words)
        # words = word_frequencies.count(words)
        context = {"paragraph":paragraph , "count":total_words, "status": True}
        return render(request,"count.html",context)
    else:
        return render(request,"count.html")