from django.shortcuts import render


def make_view(template, build_context):
    def view(request):
        return render(request, template, build_context())
    return view


def make_file_view(template, build_context):
    content_type = "application/xml" if template.endswith(".xml") else "text/plain"

    def view(request):
        return render(request, template, build_context(), content_type=content_type)
    return view
