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

    item, created = CollectionItem.objects.get_or_create(
        user=user,
        figure = figure,
        defaults={'quantity': 1}
    )

    class Meta:
        model = CollectionItem
        fields = '__all__'