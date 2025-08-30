from django import forms
from app.models import *
from django.utils.safestring import mark_safe
class UserMF(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','password','email']
        help_texts={'username':''}
        #widgets={'password':forms.PasswordInput}
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter Username'}),
            'password': forms.PasswordInput(attrs={'placeholder': 'Enter Password'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter Email'}),
        }
        labels = {
            'username': mark_safe('<span style="color:white;">Username</span>'),
            'password': mark_safe('<span style="color:white;">Password</span>'),
            'email': mark_safe('<span style="color:white;">Email</span>'),
        }


class ProfileMF(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['address','profile_pic']
        widgets = {'address': forms.Textarea(attrs={'placeholder': 'Enter Address', 'rows': 3})}
        labels = {
            'address': mark_safe('<span style="color:white;">Address</span>'),
            'profile_pic': mark_safe('<span style="color:white;">profile pic</span>'),
        }
        # help_texts={'profile_pic':mark_safe('<span style="color:white;">No file chosen</span>')}