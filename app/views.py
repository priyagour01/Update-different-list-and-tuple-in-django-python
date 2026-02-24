from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Create your views here.

# List API
def task_list_api(request):
    tasks = list(Task.objects.values())
    return JsonResponse(tasks, safe=False)


# Add API
@csrf_exempt
def add_task_api(request):
    if request.method == "POST":
        data = json.loads(request.body)

        task = Task.objects.create(
            title=data.get('title'),
            status=data.get('status')
        )

        return JsonResponse({"message": "Task Added", "id": task.id})

    return JsonResponse({"error": "Only POST method allowed"})


# Edit API
@csrf_exempt
def edit_task_api(request, id):
    if request.method == "PUT":
        data = json.loads(request.body)
        task = Task.objects.get(id=id)

        task.title = data.get('title')
        task.status = data.get('status')
        task.save()

        return JsonResponse({"message": "Task Updated"})

    return JsonResponse({"error": "Only PUT method allowed"})


# Delete API
@csrf_exempt
def delete_task_api(request, id):
    if request.method == "DELETE":
        task = Task.objects.get(id=id)
        task.delete()

        return JsonResponse({"message": "Task Deleted"})

    return JsonResponse({"error": "Only DELETE method allowed"})