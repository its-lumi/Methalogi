from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AnswerForm
from .models import Question

# The session remembers only one thing: "current" = the question number
# the student is allowed to open now. Only a correct answer moves it forward.


def get_current_question(request):
    """Return the question the student must solve now (or None if finished)."""
    current = request.session.get("current", 1)
    return Question.objects.filter(order__gte=current).first()


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "puzzles/signup.html", {"form": form})

@login_required
def home(request):
    q = get_current_question(request)
    if q is None:
        return redirect("done")
    return redirect("question", order=q.order)


def question(request, order):
    q = get_current_question(request)
    if q is None:                       # no more questions
        return redirect("done")
    if order != q.order:                # no skipping, no future question URLs
        return redirect("question", order=q.order)

    if request.method == "POST":
        form = AnswerForm(request.POST)
        if form.is_valid():
            if form.cleaned_data["answer"] == q.correct_answer:   # checked on the server
                request.session["current"] = q.order + 1
                messages.success(request, "Correct Answer!")
                return redirect("home")                           # show next question
            messages.error(request, "Incorrect Answer. Try Again!")
        else:
            messages.error(request, "Please enter a whole number.")
        return redirect("question", order=q.order)

    return render(request, "puzzles/question.html", {"q": q, "form": AnswerForm()})


def done(request):
    if get_current_question(request) is not None:
        return redirect("home")
    return render(request, "puzzles/done.html",
                  {"empty": not Question.objects.exists()})
