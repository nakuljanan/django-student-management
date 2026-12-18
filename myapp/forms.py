from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    age = forms.IntegerField(
    min_value=5,
    max_value=100,
    error_messages={
        'min_value': 'Student age must be at least 5.',
        'max_value': 'Student age cannot exceed 100.',
        'required': 'Please enter student age.',
        'invalid': 'Please enter a valid number.'
    }
)
    class Meta:
        model=Student
        fields=['name','age','email','image']

    def clean_name(self):
        name=self.cleaned_data['name']

        if len(name)<3:
            raise forms.ValidationError("Name must contain at least 3 characters. ")
        return name
    def clean_email(self):
        email=self.cleaned_data['email']

        if Student.objects.filter(email=email).exists():
            raise forms.ValidationError(
                "This email address is already registered."
            )
        return email
