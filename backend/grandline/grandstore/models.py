from django.db import models
from django.core.validators import MinValueValidator


class User(models.Model):
    username = models.CharField(max_length = 100)
    telegram_id = models.BigIntegerField(unique=True)

    def __str__(self):
        return self.username


class Figure(models.Model):
    name = models.CharField(max_length=100)
    series = models.CharField(max_length=50)
    image = models.ImageField(upload_to='figure/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class CollectionItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    figure = models.ForeignKey(Figure, on_delete=models.CASCADE)

    quantity = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)]
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields = ['user', 'figure'],
                name = 'unique_user_figure'
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.figure.name} x {self.quantity}"


class Status(models.TextChoices):
    PENDING = 'pending', 'Ожидает ответа'
    ACCEPTED = 'accepted', 'Принят'
    REJECTED = 'rejected', 'Отклонён'

class TradeFigure(models.Model):

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_trades'
    )

    recipient = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_trades'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )

    offered_item = models.ForeignKey(
        CollectionItem,
        on_delete=models.CASCADE,
        related_name='offered_item'
    )

    quantity_offered = models.PositiveIntegerField(
        default = 1,
        validators = [MinValueValidator(1)]
    )

    requested_item = models.ForeignKey(
        CollectionItem,
        on_delete = models.CASCADE,
        related_name='requested_item'
    )

    quantity_requested = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)]
    )

    def __str__(self):
        return f'{self.sender.username} отправил на обмен: {self.offered_item.figure}-{self.quantity_offered} шт. Пользователю {self.recipient.username} взамен на {self.requested_item.figure} - {self.quantity_requested} шт.'




