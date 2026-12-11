from rest_framework import serializers
from .models import (
    Profile, Project, Skill, Experience,
    Education, Certificate, ContactMessage, Analytics,
)


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        # `whatsapp` is intentionally left out of the public API.
        # The website button still works because the template reads it from the model.
        fields = [
            'id', 'name', 'title', 'bio', 'photo', 'email',
            'github_url', 'linkedin_url', 'facebook_url', 'youtube_url', 'cv',
        ]


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'


class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = '__all__'


class ExperienceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Experience
        fields = '__all__'


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = '__all__'


class CertificateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Certificate
        fields = '__all__'


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['id', 'name', 'email', 'subject', 'message', 'created_at']
        read_only_fields = ['id', 'created_at']


class AnalyticsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Analytics
        fields = '__all__'