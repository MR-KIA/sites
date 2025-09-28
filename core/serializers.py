from rest_framework import serializers
from .models import Unit, Product, Party

class UnitSerializer(serializers.ModelSerializer):
    class Meta: model = Unit; fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta: model = Product; fields = '__all__'

class PartySerializer(serializers.ModelSerializer):
    class Meta: model = Party; fields = '__all__'
