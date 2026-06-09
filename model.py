from django.db import models

class Account(models.Model):
    # 'id' is automatically created by Django as an AutoField (Primary Key)
    purchase_amount = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        default=0.00,
        help_text="The total amount spent on purchases."
    )
    sales_amount = models.DecimalField(
        max_digits=12, 
        decimal_places=2, 
        default=0.00,
        help_text="The total amount generated from sales."
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Account #{self.id} - Sales: {self.sales_amount}, Purchases: {self.purchase_amount}"
