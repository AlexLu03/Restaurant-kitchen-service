from django import forms
from django.contrib.auth.forms import UserCreationForm

from kitchen.models import Cook


class CookSearchForm(forms.Form):
    username = forms.CharField(
        required=False,
        label='Username',
    )
    min_experience = forms.IntegerField(
        required=False,
        min_value=0,
        label='Minimum experience',
    )
    max_experience = forms.IntegerField(
        required=False,
        min_value=0,
        label='Maximum experience',
    )


class CookCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Cook
        fields = (
            'username',
            'email',
            'first_name',
            'last_name',
            'years_of_experience',
        )
