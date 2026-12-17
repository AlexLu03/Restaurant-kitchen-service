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
    
    def clean(self):
        cleaned_data = super().clean()
        min_experience = cleaned_data.get('min_experience')
        max_experience = cleaned_data.get('max_experience')
        if (
            min_experience is not None
            and max_experience is not None
            and min_experience > max_experience
        ):
            self.add_error(
                'max_experience',
                'Wrong range of experience values.'
            )
        return cleaned_data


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
