from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Topic(models.Model):
    #A topic the user is learning about.
    text = models.CharField(max_length=200) #CharField is used to store text with a limited number of characters.
    date_added = models.DateTimeField(auto_now_add=True) #DateTimeField is used to store date and time information. The auto_now_add=True argument automatically sets the field to the current date and time when a new record is created.
    owner = models.ForeignKey(User, on_delete=models.CASCADE) #This line creates a foreign key relationship between the Topic model and the built-in User model provided by Django's authentication system.

    def __str__(self):
        #Return a string representation of the model.
        return self.text
    
class Entry(models.Model):
    #Something specific learned about a topic.
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE) #ForeignKey is used to create a relationship between two models. In this case, each Entry is related to a single Topic. 
                                                               #The on_delete=models.CASCADE argument specifies that if a Topic is deleted, all related Entry records should also be deleted.
    text = models.TextField() #TextField is used to store large amounts of text without a predefined limit.
    date_added = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = 'entries' 
        #This is used to specify the plural name for the model. 
        # #By default, Django will use the model name with an 's' added to it, but in this case, we want to specify that the plural form of "Entry" should be "entries".

    def __str__(self):
        #Return a string representation of the model.
        return f"{self.text[:50]}..." 
        #This returns the first 50 characters of the text field followed by an ellipsis (...). 
        #This is useful for providing a preview of the entry without displaying the entire text, especially if it can be quite long.