 
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Book
 
 
class RegisterForm(UserCreationForm):
 
    email = forms.EmailField(required=True)
 
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

 
 
 
class BookForm(forms.ModelForm):
 
    class Meta:
        model = Book
        fields = ['title', 'author', 'notes', 'status']
 
    def clean_title(self):
        title = self.cleaned_data.get('title')
 
        title = title.strip()
 
        if not title:
            raise forms.ValidationError(
                "Book title cannot be empty."
            )
 
        return title
 