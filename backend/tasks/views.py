from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework import status
from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Task CRUD operations
    - List: GET /api/tasks/
    - Create: POST /api/tasks/
    - Retrieve: GET /api/tasks/{id}/
    - Update: PUT /api/tasks/{id}/
    - Partial Update: PATCH /api/tasks/{id}/
    - Delete: DELETE /api/tasks/{id}/
    
    Only authenticated users can access.
    Users can only see and modify their own tasks.
    """
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """
        Filter tasks to only show tasks belonging to the logged-in user
        """
        return Task.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        """
        Automatically assign the logged-in user to the task when creating
        """
        serializer.save(user=self.request.user)
    
    def update(self, request, *args, **kwargs):
        """
        Update task - ensure user can only update their own tasks
        """
        task = self.get_object()
        if task.user != request.user:
            return Response(
                {'error': 'You can only update your own tasks'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """
        Delete task - ensure user can only delete their own tasks
        """
        task = self.get_object()
        if task.user != request.user:
            return Response(
                {'error': 'You can only delete your own tasks'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().destroy(request, *args, **kwargs)
