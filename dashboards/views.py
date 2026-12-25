from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods

# Create your views here.
@login_required
@require_http_methods(['GET', 'POST'])
def dashboard(request):
  return render(request, 'dashboards/dashboard.html')