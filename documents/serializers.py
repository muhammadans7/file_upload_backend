from .models import Document
from rest_framework import serializers

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields = ['id' , 'file' ,'uploaded_at']
    
    def validate_file(self , value):
        ext = value.name.split('.')[-1].lower()
        if ext not in ['pdf' , 'txt']:
            raise serializers.ValidationError("Only PDF and TXT files are allowed")
        
        return value
