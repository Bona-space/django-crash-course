from rest_framework import serializers
from .models import Product,CustomUser,Order,OrderItem


class ProductSerializer(serializers.ModelSerializer):
      class Meta:
            model=Product
            fields=['name','description','price','stock']

    #    lets add a method that verify the fields is >0
      def validate_price(self,value):
            if value <=0:
                  raise serializers.ValidationError("the price must be greater than 0")
            return value
    