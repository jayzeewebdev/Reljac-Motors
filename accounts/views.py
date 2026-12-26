from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from accounts.forms import ProfileAccountForm, ProfileEditingForm
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.views.decorators.http import require_http_methods
from accounts.models import ProfileAccount
from django.contrib.auth import logout
from django.views.decorators.http import require_POST

# Create your views here.

@require_http_methods(['GET', 'POST'])
def register_user(request):
  if request.method == 'POST':
    form = ProfileAccountForm(request.POST, request.FILES)
    if form.is_valid():
      form.save()
      return redirect('home_view')

  else:
    form = ProfileAccountForm()

  context = {
    'form': form,
  }

  return render(request, 'accounts/register_user.html', context)


@require_http_methods(['GET', 'POST'])
def user_login(request):
  if request.method == 'POST':
    form = AuthenticationForm(request, data=request.POST)
    if form.is_valid():
      username = form.cleaned_data['username']
      password = form.cleaned_data['password']

      user = authenticate(request, username=username, password=password)
      if user is not None:
        login(request, user)
        return redirect('home_view')

  else:
    form = AuthenticationForm()

  context = {
    'form': form,
  }
  return render(request, 'accounts/user_login.html', context)


@login_required
@require_http_methods(['GET', 'POST'])
@login_required
def add_user(request):
  if not request.user.owner_permission():
    raise PermissionDenied('You are not allowed to perform such actions!')

  if request.method == 'POST':
    form = ProfileAccountForm(request.POST, request.FILES)
    if form.is_valid():
      form.save()
      return redirect('all_users')

  else:
    form = ProfileAccountForm()

  context = {
    'form': form,
  }
  return render(request, 'accounts/add_user.html', context)


@login_required
@require_http_methods(['GET', 'POST'])
def edit_user(request, pk):
  if not request.user.owner_permission():
    raise PermissionDenied('You are not allowed to perform such actions!')
  
  user = get_object_or_404(ProfileAccount, pk=pk)
  if request.method == 'POST':
    form = ProfileEditingForm(request.POST, request.FILES, instance=user)
    if form.is_valid():
      form.save()
      return redirect('all_users')

  else:
    form = ProfileEditingForm(instance=user)

  context = {
    'form': form,
  }
  return render(request, 'accounts/edit_user.html', context)


@login_required
@require_http_methods(['GET', 'POST'])
def delete_user(request, pk):
  if not request.user.owner_permission():
    raise PermissionDenied('You are not allowed to perform such tasks!')
  
  user = get_object_or_404(ProfileAccount, pk=pk)

  if request.method == 'POST':
    user.delete()
    return redirect('all_users')

  context = {
    'user': user,
  }

  return render(request, 'accounts/delete_user.html', context)


@login_required
@require_http_methods(['GET', 'POST'])
def all_users(request):
  users = ProfileAccount.objects.all()

  context = {
    'users': users,
  }

  return render(request, 'accounts/all_users.html', context)


@login_required
@require_http_methods(['GET', 'POST'])
def user_profile(request, pk):
  if not request.user.owner_permission():
    raise PermissionDenied('You are not allowed to perform such tasks!')
  
  profile_info = get_object_or_404(ProfileAccount, pk=pk)

  context = {
    'profile_info': profile_info,
  }
  return render(request, 'accounts/user_profile.html', context)


@require_POST
def user_logout(request):
    logout(request)
    return redirect('login')