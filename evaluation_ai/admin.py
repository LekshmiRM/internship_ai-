from django.contrib import admin
from django.db.models import Sum
from django.contrib.auth.models import User, Group
from django.contrib import admin
from .models import Question, Submission
from .models import UserProfile


admin.site.register(UserProfile)

admin.site.register(Question)
#admin.site.register(Submission)# Register your models here.
# Remove Users and Groups from admin
try:
    admin.site.register(User)
except:
    pass

try:
 admin.site.register(Group)
except:
    pass
@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
        list_display = ('student_name', 'question', 'marks', 'feedback', 'total_marks')
        list_filter = ('student_name',)
        search_fields = ('student_name',)
        def has_add_permission(self, request):
            return False  # 🚫 hides "Add" button

 # 🔥 Calculate total marks per student
        def total_marks(self, obj):
            total = Submission.objects.filter(
                student_name=obj.student_name
            ).aggregate(Sum('marks'))['marks__sum']

            return total

        total_marks.short_description = "Total Marks"