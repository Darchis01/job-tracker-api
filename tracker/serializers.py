from rest_framework import serializers

from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = [
            'id', 'company', 'role', 'status', 'link', 'notes',
            'date_applied', 'created_at', 'updated_at',
        ]
