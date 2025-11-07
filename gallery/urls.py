from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('albums/', views.AlbumListView.as_view(), name='album_list'),
    path('album/<slug:slug>/', views.AlbumDetailView.as_view(), name='album_detail'),
    path('photo/<int:pk>/', views.PhotoDetailView.as_view(), name='photo_detail'),
    path('videos/', views.VideoListView.as_view(), name='video_list'),
    path('video/<slug:slug>/', views.VideoDetailView.as_view(), name='video_detail'),
    path('documents/', views.DocumentListView.as_view(), name='document_list'),
    path('document/<slug:slug>/', views.DocumentDetailView.as_view(), name='document_detail'),
    path('document/<slug:slug>/download/', views.download_document, name='download_document'),
    path('search/', views.search_gallery, name='search_gallery'),
] 