from django.contrib import admin
from .models import AISettings
from .models import GenerationHistory


admin.site.register(AISettings)
admin.site.register(GenerationHistory)