import os
import re
from datetime import datetime
from django.shortcuts import render
from django.http import FileResponse

NETWORK_BASE = r""
def index(request):
    context = {}
    
    if request.method == "POST":
        phone = request.POST.get("phone", "").strip()
        date_input = request.POST.get("date", "").strip()

        if not phone or not date_input:
            context['message'] = "Please enter both phone number and date."
            return render(request, "recorder/index.html", context)

        try:
            dt = datetime.strptime(date_input, "%Y-%m-%d")
        except ValueError:
            context['message'] = "Invalid date format. Use YYYY-MM-DD."
            return render(request, "recorder/index.html", context)

        year_month = dt.strftime("%Y%m")
        full_date = dt.strftime("%Y%m%d")

        base_folder = os.path.join(NETWORK_BASE, f"REC{year_month}")
        full_path = os.path.join(base_folder, full_date)

        found_files = []

        if os.path.exists(full_path):
            phone_pattern = re.compile(rf"-{re.escape(phone)}---")
            for file in os.listdir(full_path):
                if phone_pattern.search(file):
                    file_full_path = os.path.join(full_path, file)
                    creation_time = datetime.fromtimestamp(os.path.getctime(file_full_path))
                    creation_date = creation_time.strftime("%Y-%m-%d %H:%M:%S")
                    found_files.append({
                        "name": file,
                        "path": file_full_path,
                        "created": creation_date
                    })
        else:
            context['message'] = f"Folder for {full_date} not found. Check network connection or date."
            return render(request, "recorder/index.html", context)

        if found_files:
            request.session['found_files'] = [f['path'] for f in found_files]
            context['recordings'] = found_files
            context['message'] = f"{len(found_files)} recording(s) found for {phone} on {date_input}"
        else:
            context['message'] = f"No recordings found for {phone} on {date_input}"

    return render(request, "recorder/index.html", context)


def play_recording(request, filename):
    found_files = request.session.get('found_files', [])
    file_path = None
    for f in found_files:
        if os.path.basename(f) == filename:
            file_path = f
            break

    if file_path and os.path.exists(file_path):
        if request.GET.get("download"):
            response = FileResponse(open(file_path, 'rb'), content_type='audio/wav')
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response
        return FileResponse(open(file_path, 'rb'), content_type='audio/wav')
    else:
        return render(request, "recorder/index.html", {'message': 'File not found or expired session'})