from rest_framework.generics import CreateAPIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import ResumeAnalysis
from .serializers import ResumeAnalysisSerializer
from .utils import extract_text_from_pdf, calculate_match_score, find_missing_skills


class ResumeAnalysisView(CreateAPIView):
    queryset = ResumeAnalysis.objects.all()
    serializer_class = ResumeAnalysisSerializer
    parser_classes = (MultiPartParser, FormParser)

    def perform_create(self, serializer):
        instance = serializer.save()

        resume_text = extract_text_from_pdf(instance.resume_file.file)
        score = calculate_match_score(resume_text, instance.job_description)
        missing_skills = find_missing_skills(resume_text, instance.job_description)

        instance.match_score = score
        instance.save()

        self.extra_response_data = {
            "match_score": score,
            "missing_skills": missing_skills,
            "message": "Analysis completed successfully"
        }

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        return Response(self.extra_response_data)