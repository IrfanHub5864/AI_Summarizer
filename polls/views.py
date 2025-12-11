from django.shortcuts import render
from .forms import AskForm
import google.generativeai as genai
from django.conf import settings

def ai_chat(request):
    response_text = None

    # Configure Gemini
    genai.configure(api_key=settings.GEMINI_API_KEY)

    if request.method == "POST":
        form = AskForm(request.POST)
        if form.is_valid():
            user_input = form.cleaned_data["question"]

            try:
                model = genai.GenerativeModel("gemini-2.0-flash")
                response = model.generate_content(user_input)
                response_text = response.text
            except Exception as e:
                response_text = f"Error: {str(e)}"
    else:
        form = AskForm()

    return render(request, "polls/ai_chat.html", {
        "form": form,
        "response": response_text
    })