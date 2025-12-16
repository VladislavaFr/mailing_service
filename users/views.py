from django.urls import reverse_lazy
from django.views.generic import CreateView
from users.models import User
from django.contrib.auth.forms import UserCreationForm

class SignUpView(CreateView):
    model = User
    form_class = UserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')