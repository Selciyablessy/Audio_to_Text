from django.shortcuts import render
from django.http import JsonResponse
from .forms import AudioUploadForm
import speech_recognition as sr
from django.views.decorators.csrf import csrf_exempt
from .models import Transcript
import json

def audio_transcribe_view(request):
    transcript = None
    error = None

    if request.method == 'POST':
        form = AudioUploadForm(request.POST, request.FILES)
        if form.is_valid():
            audio_file = request.FILES['audio']
            recognizer = sr.Recognizer()

            try:
                # speech_recognition needs a real file path or file-like object
                # Use TemporaryFile or InMemoryUploadedFile
                with sr.AudioFile(audio_file) as source:
                    audio_data = recognizer.record(source)
                transcript = recognizer.recognize_google(audio_data)
            except sr.UnknownValueError:
                error = "Could not understand audio"
            except sr.RequestError as e:
                error = f"API error: {e}"
            except Exception as e:
                error = str(e)
    else:
        form = AudioUploadForm()

    return render(request, 'audiotranscribe/index.html', {
        'form': form,
        'transcript': transcript,
        'error': error
    })

def transcripts_list_view(request):
    transcripts = Transcript.objects.order_by('-timestamp')
    return render(request, 'audiotranscribe/transcripts_list.html', {'transcripts': transcripts})

def save_transcript(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            text = data.get('text')
            if text:
                Transcript.objects.create(text=text)
                return JsonResponse({'status': 'success'})
            else:
                return JsonResponse({'status': 'error', 'message': 'No text received'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})