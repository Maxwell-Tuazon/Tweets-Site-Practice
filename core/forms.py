from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Tweet

class SignUpForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    email = forms.EmailField(max_length=254, required=True)
    job_description = forms.CharField(max_length=255, required=False)

    class Meta:
        model = CustomUser
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'job_description',
            'password1',
            'password2',
        )

class TweetForm(forms.ModelForm):
    class Meta:
        model = Tweet
        fields = ['content']