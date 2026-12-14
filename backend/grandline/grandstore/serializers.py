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

    item = CollectionSerializer(read_only=True)

    item_id = serializers.PrimaryKeyRelatedField(
        queryset = CollectionItem.objects.all(),
        source = 'item',
        write_only = True
    )

    quantity = serializers.IntegerField(min_value=1)

    sender_id = serializers.PrimaryKeyRelatedField(
        queryset = User.objects.all(),
        source = 'sender',
        write_only = True,
    )

    recipient_id = serializers.PrimaryKeyRelatedField(
        queryset = User.objects.all(),
        source = 'recipient',
        write_only = True,
    )

    class Meta:
        model = TradeFigure
        fields = '__all__'

    def create(self, validated_data):
        sender = validated_data.pop('sender_id')
        recipient = validated_data.pop('recipient_id')
        figure = validated_data.pop('item_id')
        quantity = validated_data.pop('quantity', 1)


        trade = TradeFigure.objects.create(
            sender = sender,
            recipient = recipient,
            item = figure,
            quantity = quantity,
        )

        return trade
