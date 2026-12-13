from .models import Figure, CollectionItem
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