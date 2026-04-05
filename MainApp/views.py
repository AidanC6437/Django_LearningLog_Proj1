from urllib import request

from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib.auth.decorators import login_required
from django.http import Http404

# Create your views here.
def index(request):
    #The home page for Learning Log.
    return render(request, 'MainApp/index.html')

@login_required
def topics(request): #The page that shows all topics.
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    context = {'all_topics': topics}
    return render(request, 'MainApp/topics.html', context)

@login_required
def topic(request, topic_id): #get the topic with the given id, then render a page showing that topic and all its entries.
    t = Topic.objects.get(id=topic_id) #This line retrieves the Topic object from the database that has the specified id (topic_id) and assigns it to the variable topic.
    
    if t.owner != request.user: #This line checks if the owner of the topic (t.owner) is not the same as the currently logged-in user (request.user). If they are not the same, it means that the user is trying to access a topic that does not belong to them.
        raise Http404 #If the user is not the owner of the topic, this line raises an Http404 exception, which will result in a "Page Not Found" error being displayed to the user. This is a security measure to prevent unauthorized access to topics that do not belong to the user.
   
    entries = Entry.objects.filter(topic=t).order_by('-date_added') #This line retrieves all Entry objects that are related to the specified topic and orders them by the date they were added in descending order (newest first).
    context = {'topic': t, 'entries': entries} #This line creates a context dictionary that contains the topic and its related entries. The keys 'topic' and 'entries' can be used in the template to access these values.
    return render(request, 'MainApp/topic.html', context) #This line renders the topic.html template, passing the context dictionary to it. The template can then use the data in the context to display the topic and its entries to the user.

@login_required
def new_topic(request): #A page for adding a new topic for forms.py ***NAME of CLASS MUST MATCH NAME of FUNCTION in PATH IN URLS.PY***.
    if request.method != 'POST': #If the request method is not POST, create a blank form.
        form = TopicForm() #This line creates an instance of the TopicForm class, which is a Django form that is used to create a new topic. Since no data is passed to the form, it will be rendered as a blank form for the user to fill out.
    else: #If the request method is POST, process the data.
        form = TopicForm(data=request.POST)

        if form.is_valid():
            new_topic = form.save(commit=False) #This line creates a new Topic object from the form data but does not save it to the database yet (commit=False).
            new_topic.owner = request.user #This line assigns the currently logged-in user (request.user
            new_topic.save() #This line saves the new topic to the database.

            return redirect('MainApp:topics') #This line redirects the user to the topics page after successfully saving the new topic.

    context = {'form': form} #This line creates a context dictionary that contains the form instance. The key 'form' can be used in the template to access the form and render it for the user.

    return render(request, 'MainApp/new_topic.html', context) #This line renders the new_topic.html template, passing the context dictionary to it. The template can then use the form in the context to display the form to the user and allow them to submit a new topic.

@login_required
def new_entry(request, topic_id): #A page for adding a new entry to a particular topic.
    topic = Topic.objects.get(id=topic_id) #This line retrieves the Topic object from the database that has the specified id (topic_id) and assigns it to the variable topic.

    if topic.owner != request.user: 
            raise Http404

    if request.method != 'POST': #If the request method is not POST, create a blank form.
        form = EntryForm() #This line creates an instance of the EntryForm class, which is a Django form that is used to create a new entry. Since no data is passed to the form, it will be rendered as a blank form for the user to fill out.
    else: #If the request method is POST, process the data.
        form = EntryForm(data=request.POST)

        if form.is_valid():
            new_entry = form.save(commit=False) #This line creates a new Entry object from the form data but does not save it to the database yet (commit=False).
            new_entry.topic = topic #This line assigns the topic retrieved earlier to the topic field of the new entry. This establishes a relationship between the new entry and the specified topic.
            new_entry.save() #This line saves the new entry to the database.

            return redirect('MainApp:topic', topic_id=topic_id) #This line redirects the user to the page for the specific topic after successfully saving the new entry. The topic_id is passed as an argument to ensure that the user is redirected to the correct topic page.

    context = {'form':form, 'topic':topic} #This line creates a context dictionary that contains both the form instance and the topic. The keys 'form' and 'topic' can be used in the template to access these values.

    return render(request, 'MainApp/new_entry.html', context) #This line renders the new_entry.html template, passing the context dictionary to it. The template can then use both the form and topic in the context to display the form for adding a new entry and provide information about which topic it belongs to.



@login_required
def edit_entry(request, entry_id): #A page for editing an existing entry.
    entry = Entry.objects.get(id=entry_id) #This line retrieves the Entry object from the database that has the specified id (entry_id) and assigns it to the variable entry.
    topic = entry.topic #This line retrieves the topic associated with the entry and assigns it to the variable topic.

    if topic.owner != request.user: 
        raise Http404

    if request.method != 'POST': #If the request method is not POST, create a form instance pre-filled with the current entry.
        form = EntryForm(instance=entry) #This line creates an instance of the EntryForm class, but instead of being a blank form, it is pre-filled with the data from the existing entry. This allows the user to see the current values and make changes to them.
    else: #If the request method is POST, process the data.
        form = EntryForm(data=request.POST, instance=entry) #This line creates an instance of the EntryForm class with both the existing entry data and the new data submitted by the user. This allows for updating the existing entry with the new values.

        if form.is_valid():
            form.save() #This line saves the updated entry to the database.

            return redirect('MainApp:topic', topic_id=topic.id) #This line redirects the user back to the page for the specific topic after successfully saving the updated entry. The topic.id is passed as an argument to ensure that the user is redirected to the correct topic page.

    context = {'form':form, 'topic':topic, 'entry':entry} #This line creates a context dictionary that contains both the form instance and the entry. The keys 'form' and 'entry' can be used in the template to access these values.

    return render(request, 'MainApp/edit_entry.html', context) #This line renders the edit_entry.html template, passing the context dictionary to it. The template can then use both the form and entry in the context to display a form for editing the existing entry and provide information about which entry is being edited.