from pathlib import Path

from django.conf import settings
from django.http import FileResponse, HttpResponse
from django.views.static import serve


def serve_frontend(request, path=''):
    """Serve files from backend/dist or fall back to dist/index.html for SPA routes."""
    dist_dir = Path(settings.FRONTEND_DIST_DIR).resolve()

    if path:
        requested = (dist_dir / path).resolve()
        if requested.is_relative_to(dist_dir) and requested.is_file():
            return serve(request, path, document_root=dist_dir)

    index_file = dist_dir / 'index.html'
    if index_file.is_file():
        return FileResponse(open(index_file, 'rb'), content_type='text/html; charset=utf-8')

    return HttpResponse(
        'Frontend build not found. Copy the frontend/dist folder into backend/dist.',
        status=503,
        content_type='text/plain; charset=utf-8',
    )

