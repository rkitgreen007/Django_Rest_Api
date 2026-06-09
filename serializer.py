from rest_framework import serializers
from .models import Account

class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        # Explicitly listing the fields you want to expose in the API
        fields = ['id', 'purchase_amount', 'sales_amount', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_purchase_amount(self, value):
        """Example validation: Ensure purchase amount is never negative."""
        if value < 0:
            raise serializers.ValidationError("Purchase amount cannot be negative.")
        return value

    def validate_sales_amount(self, value):
        """Example validation: Ensure sales amount is never negative."""
        if value < 0:
            raise serializers.ValidationError("Sales amount cannot be negative.")
        return value
