from django.urls import path
from .views import *

urlpatterns = [
    path('figures/', FigureListView.as_view()),
    path('collection/', CollectionItemView.as_view()),
    path('collection/AddFigure/', AddFigureInCollectionView.as_view()),
]