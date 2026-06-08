from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
from openai import OpenAI
from .models import GenerationHistory

client = OpenAI(
    api_key="sk_6c54721338b0022d1f6180f14dbeb29d1a0d7d215d6f9981",
    base_url="http://45.136.205.7:3188/v1"
)


def register_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        if not User.objects.filter(username=username).exists():

            user = User.objects.create_user(
                username=username,
                password=password
            )

            login(request, user)

            return redirect("/")

    return render(request, "register.html")


def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("/")

    return render(request, "login.html")


def logout_view(request):

    logout(request)

    return redirect("/")


def index(request):

    xml_result = ""

    if request.method == "POST":

        lecture_text = request.POST.get("lecture_text")
        count = request.POST.get("count")
        difficulty = request.POST.get("difficulty")
        question_type = request.POST.get("question_type")
        model = request.POST.get("model")

        try:

            prompt = f"""
На основе текста лекции создай {count} тестовых вопросов.

Текст лекции:

{lecture_text}

Сложность:
{difficulty}

Тип вопросов:
{question_type}

Верни результат СТРОГО в формате Moodle XML.

Начинай ответ с:

<?xml version="1.0"?>

Верни только XML.
"""

            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=4000
            )

            xml_result = response.choices[0].message.content

            start = xml_result.find("<?xml")

            if start != -1:
                xml_result = xml_result[start:]

            request.session["xml_result"] = xml_result

            if request.user.is_authenticated:

                GenerationHistory.objects.create(
                    user=request.user,
                    lecture_text=lecture_text,
                    model_name=model,
                    question_type=question_type,
                    xml_result=xml_result
                )

        except Exception as e:

            xml_result = f"Ошибка: {e}"

    return render(
        request,
        "index.html",
        {
            "xml_result": xml_result
        }
    )


def download_xml(request):

    xml = request.session.get("xml_result", "")

    response = HttpResponse(
        xml,
        content_type="application/xml"
    )

    response["Content-Disposition"] = (
        'attachment; filename="moodle_questions.xml"'
    )

    return response