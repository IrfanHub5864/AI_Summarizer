# assistant/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.core.paginator import Paginator
from django.conf import settings
from .forms import SummaryForm
from .models import Summary, Tone 
from google import genai
from django.contrib import messages
from .forms import FeedbackForm
import os


def summarize_view(request):
    error = None

    api_key = os.getenv("GEMINI_API_KEY") or getattr(settings, "GEMINI_API_KEY", None)
    if not api_key:
        return render(request, "assistant/summarize.html", {
            "form": SummaryForm(),
            "error": "API key missing. Set GEMINI_API_KEY."
        })

    client = genai.Client(api_key=api_key)

    if request.method == "POST":
        form = SummaryForm(request.POST)

        if form.is_valid():
            text = form.cleaned_data["original_text"]
            tone = form.cleaned_data["tone"]
            length = form.cleaned_data.get("desired_length") or 60  # default length
            tone_obj = Tone.objects.filter(name=tone).first()
            prompt = (
                f"Summarize the following text.\n"
                f"Target length: {length} words.\n"
                f"Tone: {tone}.\n\n"
                f"Text:\n{text}"
            )

            try:
                response = client.models.generate_content(
                    model="models/gemini-2.5-flash",
                    contents=[prompt],
                )
                summary_text = response.text
                summary_obj = Summary.objects.create(
                    original_text=text,
                    summary_text=summary_text,
                    tone=tone_obj,
                )
                return redirect("assistant:summary_detail", pk=summary_obj.pk)
            except Exception as e:
                error = f"AI Error: {str(e)}"
    else:
        form = SummaryForm()

    return render(request, "assistant/summarize.html", {
        "form": form,
        "error": error,
    })


def history_view(request):
    summaries = Summary.objects.all().order_by("-created_at")
    paginator = Paginator(summaries, 8)
    page_num = request.GET.get("page")
    page_obj = paginator.get_page(page_num)

    return render(request, "assistant/history.html", {"page_obj": page_obj})


def summary_detail(request, pk):
    obj = get_object_or_404(Summary, pk=pk)
    return render(request, "assistant/summary_detail.html", {"summary": obj})

def feedback_view(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you for your feedback!")
            return redirect('assistant:thank_you')
        else:
            messages.error(request, "Please correct the highlighted fields before resubmitting.")
    else:
        form = FeedbackForm()
    return render(request, 'assistant/feedback.html', {'form': form})

def thank_you_view(request):
    return render(request, 'assistant/thank_you.html')