from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.core.exceptions import PermissionDenied

# Create your views here.
@login_required
@require_http_methods(['GET', 'POST'])
def dashboard(request):
  if not request.user.owner_permission():
    raise PermissionDenied('You are not authorized to perform such tasks!')
  return render(request, 'dashboards/dashboard.html')