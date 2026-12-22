import re

from django import forms
from django.utils import timezone

from .content import SERVICE_CHOICES


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=100,
        label="Your name",
        widget=forms.TextInput(attrs={"autocomplete": "name"}),
    )
    phone = forms.CharField(
        max_length=20,
        label="Phone number",
        help_text="We will call or WhatsApp you on this number.",
        widget=forms.TelInput(attrs={"autocomplete": "tel", "inputmode": "tel", "placeholder": "e.g. 99112 56384"}),
    )
    occasion = forms.ChoiceField(
        choices=[("", "Choose an occasion")] + SERVICE_CHOICES,
        label="Occasion",
    )
    event_date = forms.DateField(
        required=False,
        label="Event or shoot date",
        help_text="Leave blank if you are flexible.",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    location = forms.CharField(
        required=False,
        max_length=120,
        label="Venue or area",
        help_text="For example: Sector 15, Faridabad.",
        widget=forms.TextInput(attrs={"autocomplete": "address-level2"}),
    )
    message = forms.CharField(
        label="Tell us about your shoot",
        widget=forms.Textarea(attrs={"rows": 5, "placeholder": "Guest count, timings, the feel you want…"}),
    )

    def full_clean(self):
        super().full_clean()
        # Link each input to its help text and error message for screen readers.
        for name, field in self.fields.items():
            ids = []
            if field.help_text:
                ids.append(f"id_{name}_help")
            if self.is_bound and name in self.errors:
                ids.append(f"id_{name}_error")
                field.widget.attrs["aria-invalid"] = "true"
            if ids:
                field.widget.attrs["aria-describedby"] = " ".join(ids)
            if field.required:
                field.widget.attrs["required"] = True

    def clean_phone(self):
        phone = self.cleaned_data["phone"]
        digits = re.sub(r"\D", "", phone)
        if not 10 <= len(digits) <= 13:
            raise forms.ValidationError("Enter a valid phone number with at least 10 digits.")
        return phone

    def clean_event_date(self):
        event_date = self.cleaned_data.get("event_date")
        if event_date and event_date < timezone.localdate():
            raise forms.ValidationError("Choose today or a future date.")
        return event_date
