from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password

from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from .models import Task
from .utils import validate_recaptcha

User = get_user_model()

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user






class UserRegisterSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(required=True
                                   ,validators=[UniqueValidator(queryset=User.objects.all())])
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    recaptcha_token = serializers.CharField()

    class Meta:
        model = User
        fields = ('username', 'email','password','password2')
        # extra_kwargs =

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({
                "password": "Password didn't match"
            })

        recaptcha_token = attrs.get('recaptcha_token')
        if not validate_recaptcha(recaptcha_token):
            raise serializers.ValidationError("Recaptcha validation failed")
        return attrs

    def create(self, clean_data):

        clean_data.pop('password2')
        clean_data.pop('recaptcha_token')

        user_obj = User.objects.create(
            username=clean_data['username'],
            email=clean_data["email"],
        )
        user_obj.set_password(clean_data['password'])
        user_obj.save()
        return user_obj

class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    recaptcha_token = serializers.CharField(required=False)

    def validate(self, attrs):
        # recaptcha_token = attrs.get('recaptcha_token')
        # if not validate_recaptcha(recaptcha_token):
        #     raise serializers.ValidationError("Recaptcha validation failed")
        return attrs





class UserAddTasksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ('title','label', 'status', 'priority')


    def create(self, validated_data):
        import random
        task_ids = list(Task.objects.values_list('task_id', flat=True))
        task_id = f'TASK-{random.randint(1000,9999)}'
        while task_id in task_ids:
            task_id = f'TASK-{random.randint(1000,9999)}'
        print(f'task_id:- {task_id}')
        # user = request['user']
        user = self.context['request'].user

        print(f"request['user']:_ {user.__dict__}")
        task = Task.objects.create(
            task_id=task_id,
            user=user,
            **validated_data
        )
        return task

class EditUserTasksSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ('title','label', 'status', 'priority')

    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.label = validated_data.get('label', instance.label)
        instance.status = validated_data.get('status', instance.status)
        instance.priority = validated_data.get('priority', instance.priority)
        instance.save()
        return instance


class GoogleLoginSerializer(serializers.Serializer):
    """Serializer for Google OAuth login"""
    token = serializers.CharField(required=True, help_text="Google ID token")

    def validate_token(self, value):
        if not value:
            raise serializers.ValidationError("Google token is required")
        return value
