from django.shortcuts import render
from .forms import gui, docas

def main(request):
    if request.method == 'POST':
        form = gui(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            last_name = form.cleaned_data['last_name']
            return render(request, 'lokis/success.html')
    else:
        form = gui()

    return render(request, 'lokis/home.html', {'form': form})

def file_upload(request):
    if request.method == 'POST':
        forms = docas(request.POST, request.FILES)
        if forms.is_valid():
            forms.save()
            return render(request, 'lokis/success.html')
    else:
        forms = docas()
    return render(request, 'lokis/upload_file.html', {'forms': forms})