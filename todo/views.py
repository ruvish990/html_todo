from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Todo
from .serializers import TodoSerializer


# ---------------- FRONTEND ----------------
def home(request):
    return render(request, "index.html")


# ---------------- API ----------------
@api_view(['GET'])
def todo_list(request):
    todos = Todo.objects.all().order_by('-id')
    serializer = TodoSerializer(todos, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def todo_create(request):
    serializer = TodoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)


@api_view(['POST'])
def todo_update(request, pk):
    todo = Todo.objects.get(id=pk)
    serializer = TodoSerializer(todo, data=request.data)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)


@api_view(['DELETE'])
def todo_delete(request, pk):
    todo = Todo.objects.get(id=pk)
    todo.delete()
    return Response({"message": "Deleted"})
