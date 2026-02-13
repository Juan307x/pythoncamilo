from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import TaskList, Task
from .serializers import TaskListSerializer, TaskSerializer


@api_view(['GET','POST'])
def lists(request):
    if request.method == 'GET':
        listas = TaskList.objects.all()
        serializer = TaskListSerializer(listas, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = TaskListSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)


@api_view(['DELETE'])
def delete_list(request, list_id):
    lista = TaskList.objects.get(id=list_id)
    lista.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
