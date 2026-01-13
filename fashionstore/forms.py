from .models import User,Blog
from django import forms

class  SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone', 'password',]
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-input flex h-12 w-full min-w-0 flex-1 resize-none overflow-hidden rounded-lg border border-slate-300 bg-background-light p-3 text-base font-normal leading-normal text-slate-900 placeholder:text-slate-400 focus:border-primary focus:outline-0 focus:ring-2 focus:ring-primary/20 dark:border-slate-700 dark:bg-background-dark dark:text-slate-100 dark:placeholder:text-slate-500','placeholder': 'Enter your username',}),
            'password':forms.PasswordInput(attrs={'class':"form-input flex h-12 w-full min-w-0 flex-1 resize-none overflow-hidden rounded-l-lg border border-r-0 border-slate-300 bg-background-light p-3 pr-2 text-base font-normal leading-normal text-slate-900 placeholder:text-slate-400 focus:border-primary focus:outline-0 focus:ring-2 focus:ring-primary/20 dark:border-slate-700 dark:bg-background-dark dark:text-slate-100 dark:placeholder:text-slate-500",'placeholder':'Create a password', }),
            'email':forms.TextInput(attrs={'class':"form-input flex h-12 w-full min-w-0 flex-1 resize-none overflow-hidden rounded-lg border border-slate-300 bg-background-light p-3 text-base font-normal leading-normal text-slate-900 placeholder:text-slate-400 focus:border-primary focus:outline-0 focus:ring-2 focus:ring-primary/20 dark:border-slate-700 dark:bg-background-dark dark:text-slate-100 dark:placeholder:text-slate-500",'placeholder':'Enter your email address', }),
            'phone': forms.TextInput(attrs={'class':"form-input flex h-12 w-full min-w-0 flex-1 resize-none overflow-hidden rounded-lg border border-slate-300 bg-background-light p-3 text-base font-normal leading-normal text-slate-900 placeholder:text-slate-400 focus:border-primary focus:outline-0 focus:ring-2 focus:ring-primary/20 dark:border-slate-700 dark:bg-background-dark dark:text-slate-100 dark",'placeholder':'text-slate-500', 'placeholder':'Enter your phone number',}),
        }

    def clean(self):
        cleaned_data = super().clean()
        return cleaned_data
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields ='__all__'
        exclude = ['user']