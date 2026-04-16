from django.shortcuts import render, redirect, get_object_or_404
from .forms import ResumeUploadForm
from .models import Candidate
from .utils.resume_parser import parse_resume

# Create your views here.


def upload_resume(request):
    if request.method == "POST":
        form = ResumeUploadForm(request.POST, request.FILES)

        if form.is_valid():
            candidate = form.save()

            parsed_data = parse_resume(candidate.resume_file.path)

            if parsed_data:
                candidate.name = parsed_data.get("name")
                candidate.email = parsed_data.get("email")
                candidate.phone = parsed_data.get("phone")
                candidate.skills = parsed_data.get("skills")
                candidate.education = parsed_data.get("education")
                candidate.experience = parsed_data.get("experience")
                candidate.save()

            return redirect("candidate_list")

    else:
        form = ResumeUploadForm()

    return render(request, "upload.html", {"form": form})


def candidate_list(request):
    query = request.GET.get("q")
    candidates = Candidate.objects.all()

    if query:
        candidates = candidates.filter(skills__icontains=query)

    return render(request, "candidate_list.html", {"candidates": candidates})


def candidate_detail(request, candidate_id):
    candidate = get_object_or_404(Candidate, id=candidate_id)
    return render(request, "candidate_detail.html", {"candidate": candidate})