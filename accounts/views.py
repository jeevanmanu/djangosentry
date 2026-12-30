from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.save())
        return redirect('home')
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def home(request):
    return render(request, 'accounts/home.html')

def trigger_error(request):
    r= 10/0
    return render(request, "sentry.html")