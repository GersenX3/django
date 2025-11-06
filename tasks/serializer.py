from rest_framework import serializers
from tasks.models import Task

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__" 
        
    def __init__(self, task):
        self.task = task

    def serialize(self):
        return {
            'id': self.task.id,
            'title': self.task.title,
            'description': self.task.description,
            'done': self.task.done,
            'created_at': self.task.created_at.isoformat(),
            'updated_at': self.task.updated_at.isoformat(),
        }