from django.http import HttpResponse
from django.shortcuts import redirect, render
from contacts.forms import ContactForm

from contacts.models import Contact

import pdb, ipdb

def home(request):
    #return HttpResponse('<H1>Welcome to My Portfolio.</H1>')
    #pdb.set_trace()
    #ipdb.set_trace()
    print('Home view called')
    form = ContactForm()
    return render(request, 'home.html', {'form': form})

def aboutme(request):
    #return HttpResponse('<H1>This is about me.</H1>')
    return render(request, 'aboutme.html')

def contactme(request):
    #return HttpResponse('<H1>Contact me at: 7873965399</H1>')
    return render(request, 'contactme.html')

def contact_save(request):
    #context = {'message': 'Form submitted successfully'}
    #return render(request, 'home.html', context={'message': 'Form submitted successfully'})
    if(request.method=='POST'):
        form = ContactForm(request.POST)
        if form.is_valid(): 
            print(f'Name: {form.cleaned_data["name"]}, Email: {form.cleaned_data["email"]}, Message: {form.cleaned_data["message"]}')       
            #pdb.set_trace()
            #ipdb.set_trace()
            contact = Contact(name=form.cleaned_data['name'],
                              email=form.cleaned_data['email'],
                              message=form.cleaned_data['message'])
            contact.save() 
        else:
            return render(request, 'home.html', {'form': form, 'message': 'Please correct the errors below.'}) 
    return redirect('/')
