from typing import List

from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.generics import ListAPIView, ListCreateAPIView

from .models import Figure, CollectionItem, User, TradeFigure
from .serializers import FigureSerializer, CollectionSerializer, TradeFigureSerializer


class FigureListView(ListAPIView):

    queryset = Figure.objects.all()
    serializer_class = FigureSerializer

class CollectionItemView(ListAPIView):

    queryset = CollectionItem.objects.all()
    serializer_class = CollectionSerializer



class AddFigureInCollectionView(ListCreateAPIView):

    queryset = CollectionItem.objects.all()
    serializer_class = CollectionSerializer

    def perform_create(self, serializer):
        user = User.objects.first()
        serializer.save(user=user)


class TradeFigureView(ListCreateAPIView):

    queryset = TradeFigure.objects.all()
    serializer_class = TradeFigureSerializer

    def perform_create(self, serializer):
        user = User.objects.get(
            telegram_id=self.request.user_id
        )
        serializer.save(sender=user)

