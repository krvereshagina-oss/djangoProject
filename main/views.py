from django.http import HttpResponse, Http404
from django.template import TemplateDoesNotExist
from django.template.loader import get_template
from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LogoutView
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.views.generic.edit import UpdateView
from django.contrib.messages.views import SuccessMessageMixin
from .forms import ProfileEditForm
from django.contrib.auth.mixins import LoginRequiredMixin
from main.models import AdvUser
from .forms import ProfileEditForm


class BBLoginView(LoginView):
    template_name = 'main/login.html'

class BBLogoutView(LogoutView):
    pass

class ProfileEditView(SuccessMessageMixin, LoginRequiredMixin, UpdateView):
    model = AdvUser
    form_class = ProfileEditForm
    template_name = 'main/profile_edit.html'
    success_url = reverse_lazy('main:profile')
    success_message = 'Личные данные обновлены.'

    def get_object(self, queryset=None):
        return self.request.user

def index(request):
    return render(request, 'main/index.html')


def other_page(request, page):
    try:
        template = get_template(f'main/{page}.html')
    except TemplateDoesNotExist:
        raise Http404
    return HttpResponse(template.render(request=request))

@login_required
def profile(request):
    return render(request, 'main/profile.html')

