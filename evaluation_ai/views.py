from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Question, Submission


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
@api_view(['GET'])
def check_role(request):
    return Response({
        "user": str(request.user),
        "role": request.user.userprofile.role
    })
@api_view(['POST'])
def create_assignment(request):

    if request.user.userprofile.role != 'teacher':
        return Response({"error": "Only teachers can create assignments"})

    # your logic
    return Response({"message": "Assignment created"})

@api_view(['POST'])
def submit_answers(request):

    if request.user.userprofile.role != 'student':
        return Response({"error": "Only students can submit"})

    return Response({"message": "Submitted successfully"})
@csrf_exempt
def your_view(request):
    from .ai_utils import evaluate_answer
###@api_view(['POST'])
def submit_answer(request):
    if request.method == 'POST':
    
        question_id = request.POST.get("question_id")
        student_answer = request.POST.get("answer")
        student_name= request.POST.get("student_name")
        
        from .models import Question, Submission
        from .ai_utils import evaluate_answer
    
        question = Question.objects.get(id=question_id)

        marks, feedback = evaluate_answer(student_answer, question.sample_answer)
    
    
        Submission.objects.create(
            student_name=student_name,
            question=question,
            student_answer=student_answer,
            marks=marks,
            feedback=feedback
        )
       # get current question index
        q_index = int(request.GET.get('q', 0))
        next_q = q_index + 1

        return HttpResponse(f"""
            <h2>Result</h2>
            <p>Marks: {marks}</p>
            <p>Feedback: {feedback}</p>

            <a href="/api/student/?q={next_q}&name={student_name}">
            <button>Next Question</button>
            </a>
        """)
        return HttpResponse("Send Post request")
    

   

    
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def test_api(request):
    from .models import Question
    from .ai_utils import evaluate_answer

    question = Question.objects.first()

    student_answer = "Python is a programming language used for AI and web development"

    marks, feedback = evaluate_answer(student_answer, question.sample_answer)

    return JsonResponse({
        "marks": marks,
        "feedback": feedback
    })
from django.http import HttpResponse


from django.http import HttpResponse

def home(request):
    return HttpResponse("""
                        <html>
                        <head>
                            <title>AI LMS Project</title>
                        <style>
                            body {
                                font-family: Arial, sans-serif;
                        background-color: linear-gradient(to bottom, #f9f9f9, #e0e0e0);
                        text-align: center;
                                margin-top: 100px;
                                color: white;
                            }
        <h1>{
                        fony-size:40px;
                        }
                        .card {
                            background-color: white;
                            padding: 20px;
                            margin: 20px;
                            border-radius: 10px;
                            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
                        }
                        button {
                        width:100%;
                        padding: 12px;
                        margin: 10px 0;
                        border: none;
                        border-radius: 8px;
                        font-size: 16px;
                        cursor: pointer;
                        }
                        .admin{
                         background: #ff7e5f;}
                        color: white;
                        .student{
                         background: #feb47b;
                         color: white;
                        }
                        .test{
                         background: #86a8e7;
                         color: white;
                        }
                        button:hover {
                        opacity: 0.9;
                        }
                        </style>
                        </head>
                        <body>
                            <h1>AI LMS Project </h1>
                        <divclass="card">
                        <button class="admin" onclick="location.href='/admin/'">Teacher Login</button>
                        <button class="student" onclick="location.href='/api/student/'">Start Test</button>
                        
          </div></body></html>
       <p><b>Submit API:</b> /api/submit/</p>
           """)
                        
                        
              
        
    
                        








        

from .models import Question
from django.http import HttpResponse




    
from django.shortcuts import redirect
from .models import Question, Submission

from django.http import HttpResponse
from .models import Question

def student_page(request):
    questions = list(Question.objects.all())

    q_index = int(request.GET.get('q', 0))
    student_name = request.GET.get('name')

    # Step 1: Ask name first
    if not student_name:
        return HttpResponse("""
            <h2>Enter Your Name</h2>
            <form method="get" action="/api/student/">
                <input type="text" name="name" placeholder="Your Name" required>
                <button type="submit">Start Test</button>
            </form>
        """)

    # Step 2: End test
    if q_index >= len(questions):

         submissions = Submission.objects.filter(student_name=student_name)
         total_marks = sum(s.marks for s in submissions)
         total_questions = len(questions)
         avg = round(total_marks / total_questions, 2) if total_questions > 0 else 0

         return HttpResponse(f"""
                            <h2>Final Result ✅</h2>
                             <p><b>Student Name:</b> {student_name}</p>
                            <p><b>Total Marks:</b> {total_marks}</p>
                            <p><b>Average:</b> {avg}</p>

                            <br><br>
                            <a href="/">
                            <button>Go to Home</button>
                        """)

    # Step 3: Show question
    q = questions[q_index]

    return HttpResponse(f"""
        <h1>Question {q_index + 1}</h1>

        <form method="post" action="/api/submit/?q={q_index}&name={student_name}">
            
            <input type="hidden" name="question_id" value="{q.id}">
            <input type="hidden" name="student_name" value="{student_name}">

            <p><b>{q.question_text}</b></p>

            <textarea name="answer"></textarea><br><br>

            <button type="submit">Submit</button>
        </form>
    """)