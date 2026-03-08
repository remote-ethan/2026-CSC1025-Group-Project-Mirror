from django import forms

TOPICS = [
    ('prices', 'Agricultural Prices'),
    ('sustainability', 'Sustainability'),
]

class InformationRequestForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    topic = forms.ChoiceField(choices=TOPICS)
    message = forms.Textarea()