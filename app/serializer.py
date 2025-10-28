from rest_framework import serializers
from app.models import *

class employee_serializer(serializers.ModelSerializer):
    class Meta:
        model=Employee
        fields="__all__"

    def validate_eno(self, value):
        if value < 0:
            raise serializers.ValidationError("Employee number must be a positive integer.")
        return value
    
    def validate(self,data):
        eno=data.get("eno")
        ename=data.get("ename")
        esal=data.get("esal")
        eaddr=data.get("eaddr")
        if eno < 0:
            raise serializers.ValidationError("Employee number must be a positive integer.")
        if not ename or not eaddr:
            raise serializers.ValidationError("Employee name and address cannot be empty.")
        if esal < 0:
            raise serializers.ValidationError("Employee salary must be a positive integer.")
        if len(ename) < 3:
            raise serializers.ValidationError("Employee name must be at least 3 characters long.")
        if len(eaddr) < 5:
            raise serializers.ValidationError("Employee address must be at least 5 characters long.")
        return data
        
    

class album_serializer(serializers.ModelSerializer):
    tracks=serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field='title'
    )
    # tracks = serializers.PrimaryKeyRelatedField(
    #     many=True,
    #     read_only=True
    # )
    # tracks = serializers.StringRelatedField(
    #     many=True,
    #     read_only=True
    # )
    # tracks = serializers.HyperlinkedRelatedField(
    #     many=True,
    #     read_only=True,
    #     lookup_field='id',
    #     view_name='cbv_track-detail',
    # )
    class Meta:
        model=Album
        fields=["album_name", "artist", "tracks"]



class track_serializer(serializers.ModelSerializer):
    class Meta:
        model=Track
        fields=['order', 'title', 'duration']



# class album_serializer(serializers.ModelSerializer):
#     # tracks = track_serializer(many=True, read_only=True)
#     tracks = track_serializer(many=True, read_only=True, source='tracks')
#     class Meta:
#         model = Album
#         fields = ['id', 'album_name', 'artist', 'tracks']
#         # fields = "__all__"
#         # depth = 1