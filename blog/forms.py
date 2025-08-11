# blog/forms.py

from django import forms
from .models import User, Post, Comment

class UserRegisterForm(forms.ModelForm):
    """
    Form for user registration.
    Includes fields for username, first name, last name, email, and password.
    """
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password', 'profile_pic', 'contact_number']

class UserUpdateForm(forms.ModelForm):
    """
    Form for updating user profile information.
    """
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'profile_pic', 'contact_number']

class PostForm(forms.ModelForm):
    """
    Form for creating and editing blog posts.
    """
    class Meta:
        model = Post
        fields = ['title', 'content', 'image']

class CommentForm(forms.ModelForm):
    """
    Form for adding comments to a blog post.
    """
    class Meta:
        model = Comment
        fields = ['text']