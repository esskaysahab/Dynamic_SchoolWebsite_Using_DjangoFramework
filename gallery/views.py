from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from django.http import HttpResponse
from django.db.models import Q
from .models import Album, Photo, Video, Document


class AlbumListView(ListView):
    """List all public albums"""
    model = Album
    template_name = 'gallery/album_list.html'
    context_object_name = 'albums'
    paginate_by = 12

    def get_queryset(self):
        return Album.objects.filter(is_public=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_albums'] = Album.objects.filter(
            is_public=True, is_featured=True
        )[:6]
        return context


class AlbumDetailView(DetailView):
    """Individual album detail view"""
    model = Album
    template_name = 'gallery/album_detail.html'
    context_object_name = 'album'

    def get_queryset(self):
        return Album.objects.filter(is_public=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        album = self.get_object()
        context['photos'] = album.photos.all()
        return context


class PhotoDetailView(DetailView):
    """Individual photo detail view"""
    model = Photo
    template_name = 'gallery/photo_detail.html'
    context_object_name = 'photo'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        photo = self.get_object()
        
        # Get next and previous photos in the album
        photos = list(photo.album.photos.all())
        current_index = photos.index(photo)
        
        context['previous_photo'] = photos[current_index - 1] if current_index > 0 else None
        context['next_photo'] = photos[current_index + 1] if current_index < len(photos) - 1 else None
        
        return context


class VideoListView(ListView):
    """List all public videos"""
    model = Video
    template_name = 'gallery/video_list.html'
    context_object_name = 'videos'
    paginate_by = 12

    def get_queryset(self):
        return Video.objects.filter(is_public=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_videos'] = Video.objects.filter(
            is_public=True, is_featured=True
        )[:6]
        return context


class VideoDetailView(DetailView):
    """Individual video detail view"""
    model = Video
    template_name = 'gallery/video_detail.html'
    context_object_name = 'video'

    def get_queryset(self):
        return Video.objects.filter(is_public=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        video = self.get_object()
        video.increment_views()
        
        # Related videos
        context['related_videos'] = Video.objects.filter(
            is_public=True,
            category=video.category
        ).exclude(id=video.id)[:4]
        
        return context


class DocumentListView(ListView):
    """List all public documents"""
    model = Document
    template_name = 'gallery/document_list.html'
    context_object_name = 'documents'
    paginate_by = 20

    def get_queryset(self):
        return Document.objects.filter(is_public=True).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['document_types'] = Document.DOCUMENT_TYPES
        return context


class DocumentDetailView(DetailView):
    """Individual document detail view"""
    model = Document
    template_name = 'gallery/document_detail.html'
    context_object_name = 'document'

    def get_queryset(self):
        return Document.objects.filter(is_public=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        document = self.get_object()
        
        # Related documents
        context['related_documents'] = Document.objects.filter(
            is_public=True,
            document_type=document.document_type
        ).exclude(id=document.id)[:5]
        
        return context


def download_document(request, slug):
    """Handle document downloads"""
    document = get_object_or_404(Document, slug=slug, is_public=True)
    document.increment_downloads()
    
    response = HttpResponse(document.file, content_type='application/octet-stream')
    response['Content-Disposition'] = f'attachment; filename="{document.file.name}"'
    return response


def search_gallery(request):
    """Search gallery content"""
    query = request.GET.get('q', '')
    content_type = request.GET.get('type', 'all')
    
    albums = []
    videos = []
    documents = []
    
    if query:
        if content_type in ['all', 'albums']:
            albums = Album.objects.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query),
                is_public=True
            )
        
        if content_type in ['all', 'videos']:
            videos = Video.objects.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query),
                is_public=True
            )
        
        if content_type in ['all', 'documents']:
            documents = Document.objects.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query),
                is_public=True
            )
    
    context = {
        'albums': albums,
        'videos': videos,
        'documents': documents,
        'query': query,
        'content_type': content_type,
    }
    return render(request, 'gallery/search_results.html', context) 