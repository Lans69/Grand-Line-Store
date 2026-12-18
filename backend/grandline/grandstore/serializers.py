from django.core.validators import MinValueValidator

from .models import Figure, CollectionItem, User, TradeFigure
from rest_framework import serializers

class FigureSerializer(serializers.ModelSerializer):

    class Meta:
        model = Figure
        fields = '__all__'



class CollectionSerializer(serializers.ModelSerializer):

    figure = FigureSerializer(read_only=True)

    figure_id = serializers.PrimaryKeyRelatedField(
        queryset = Figure.objects.all(),
        source = 'figure',
        write_only = True,
    )

    quantity = serializers.IntegerField(min_value=1)

    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = CollectionItem
        fields = '__all__'


    def create(self, validated_data):
        user = validated_data.pop('user')
        figure = validated_data.pop('figure')
        quantity = validated_data.pop('quantity', 1)

        item, created = CollectionItem.objects.get_or_create(
            user = user,
            figure = figure,
            defaults = {'quantity' : quantity}
        )

        if not created:
            item.quantity += quantity
            item.save(update_fields=['quantity'])

        return item

class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = '__all__'



class TradeFigureSerializer(serializers.ModelSerializer):

    # item = CollectionSerializer(read_only=True)

    # sender_id = serializers.PrimaryKeyRelatedField(
    #     queryset = User.objects.all(),
    #     source = 'sender',
    #     write_only = True,
    # )

    sender_figure = serializers.PrimaryKeyRelatedField(
        queryset = CollectionItem.objects.all(),
        source = 'offered_item',
        write_only = True,
    )

    quantity_sender = serializers.IntegerField(
        source = 'quantity_offered',
        min_value=1
    )

    recipient_id = serializers.PrimaryKeyRelatedField(
        queryset = User.objects.all(),
        source = 'recipient',
        write_only = True,
    )

    recipient_figure = serializers.PrimaryKeyRelatedField(
        queryset = CollectionItem.objects.all(),
        source = 'requested_item',
        write_only = True,
    )

    quantity_recipient = serializers.IntegerField(
        source = 'quantity_requested',
        min_value=1
    )


    def validate(self, attrs):
        request = self.context['request']

        sender = User.objects.filter(
            telegram_id=request.user_id
        ).first()

        if sender is None:
            raise serializers.ValidationError(
                'Отправитель не найден'
            )

        offered_item = attrs['offered_item']
        requested_item = attrs['requested_item']
        recipient = attrs['recipient']

        if offered_item.user_id != sender.id:
            raise serializers.ValidationError(
                'Предлагаемая фигурка не принадлежит отправителю'
            )

        if requested_item.user_id != recipient.id:
            raise serializers.ValidationError(
                'Запрашиваемая фигурка не принадлежит получателю'
            )

        return attrs

    class Meta:
        model = TradeFigure
        fields = (
            'id',
            'sender_figure',
            'quantity_sender',
            'recipient_id',
            'recipient_figure',
            'quantity_recipient',
            'created_at',
            'status'

        )

        read_only_fields = ('id', 'status', 'created_at')

    # ModelSerializer.create()
