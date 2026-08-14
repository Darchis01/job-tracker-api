from rest_framework import viewsets

from .models import Application
from .serializers import ApplicationSerializer


class ApplicationViewSet(viewsets.ModelViewSet):
    """
    Full CRUD for job applications.
    GET/POST /api/applications/
    GET/PUT/PATCH/DELETE /api/applications/{id}/
    """
    queryset = Application.objects.all()
    serializer_class = ApplicationSerializer
