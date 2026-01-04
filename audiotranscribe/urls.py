from django.urls import path
from . import views

urlpatterns = [
    path('', views.audio_transcribe_view, name='audio-transcribe'),
    path('save/', views.save_transcript, name='save-transcript'),
    path('transcripts/', views.transcripts_list_view, name='transcripts-list'),  # View saved transcripts

]
