from typing import List

from django.db.migrations import serializer
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.generics import ListAPIView, ListCreateAPIView, APIView, get_object_or_404

from .models import Figure, CollectionItem, User, TradeFigure, Status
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

class IncomingTradeViews(ListAPIView):

    serializer_class = TradeFigureSerializer

    def get_queryset(self):

        return TradeFigure.objects.filter(
            recipient__telegram_id = self.request.user_id,
            status = Status.PENDING
        )


class AcceptTradeView(APIView):

    def post(self, request, pk):

        trade = get_object_or_404(
            TradeFigure,
            pk = pk
        )

        #Проверка получателя
        if trade.recipient.telegram_id != request.user_id:
            return Response(
                {'error' : 'Это не ваша заявка'},
                status = 403
            )


        #Проверяем статус
        if trade.status != Status.PENDING:
            return Response(
                {'error' : 'Заявка уже обработана'},
                status = 400
            )

        #Здесь будет передача фигурок
        trade.status = Status.ACCEPTED
        trade.save(update_fields=['status'])

        return Response({'status':'accepted'})

class CancelTradeView(APIView):

    serializer_class = TradeFigureSerializer

    def post(self, request, pk):

        trade = get_object_or_404(
            TradeFigure,
            pk = pk
        )

        if trade.recipient.telegram_id != request.user_id:
            return Response(
                {'error':'Это заявка всё равно и не вам'},
                status = 403
            )

        if trade.status != Status.PENDING:
            return Response(
                {'error' : 'Статус уже обработан'},
                status = 400
            )

        trade.status = Status.REJECTED
        trade.save(update_fields=['status'])

        return Response ({'status':'rejected'})


