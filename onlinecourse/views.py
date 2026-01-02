from django.shortcuts import render, redirect
from .models import Question, Submission, Choice

def submit(request):
    if request.method == "POST":
        user = request.user
        submission = Submission.objects.create(user=user)
        score = 0
        for q in Question.objects.all():
            selected_id = request.POST.get(str(q.id))
            if selected_id:
                choice = Choice.objects.get(id=selected_id)
                if choice.is_correct:
                    score += 1
                submission.questions.add(q)
        submission.score = score
        submission.save()
        return redirect('show_exam_result', submission_id=submission.id)

    questions = Question.objects.all()
    return render(request, 'submit.html', {'questions': questions})

def show_exam_result(request, submission_id):
    submission = Submission.objects.get(id=submission_id)
    return render(request, 'result.html', {'submission': submission})

