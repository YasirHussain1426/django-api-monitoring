from django.http import JsonResponse
import time
# Create your views here.
def home(request):
    return JsonResponse({'message': 'API Running Successfully'})

def health(request):
    return JsonResponse({'status': 'healthy'})

def slow(request):
    time.sleep(2)  # Simulate a slow response
    return JsonResponse({'message':'Slow Response'})

