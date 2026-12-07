from typing import List

from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.generics import ListAPIView

from .models import Figure, CollectionItem
from .serializers import FigureSerializer, CollectionSerializer


class FigureListView(ListAPIView):
    queryset = Figure.objects.all()
    serializer_class = FigureSerializer

class CollectionItemView(ListAPIView):
    queryset = CollectionItem.objects.all()
    serializer_class = CollectionSerializer
