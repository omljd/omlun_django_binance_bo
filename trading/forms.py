from django import forms

class MarketOrderForm(forms.Form):
    symbol = forms.CharField(initial="BTCUSDT")
    side = forms.ChoiceField(choices=[("BUY","BUY"),("SELL","SELL")])
    quantity = forms.DecimalField(min_value=0.00000001, decimal_places=8)

class LimitOrderForm(forms.Form):
    symbol = forms.CharField(initial="BTCUSDT")
    side = forms.ChoiceField(choices=[("BUY","BUY"),("SELL","SELL")])
    quantity = forms.DecimalField(min_value=0.00000001, decimal_places=8)
    price = forms.DecimalField(min_value=0.00000001, decimal_places=8)
    time_in_force = forms.ChoiceField(choices=[("GTC","GTC"),("IOC","IOC"),("FOK","FOK")], initial="GTC")

class OCOForm(forms.Form):
    symbol = forms.CharField(initial="BTCUSDT")
    side = forms.ChoiceField(choices=[("BUY","BUY"),("SELL","SELL")])
    quantity = forms.DecimalField(min_value=0.00000001, decimal_places=8)
    tp_price = forms.DecimalField(min_value=0.00000001)
    stop_price = forms.DecimalField(min_value=0.00000001)

class TWAPForm(forms.Form):
    symbol = forms.CharField(initial="BTCUSDT")
    side = forms.ChoiceField(choices=[("BUY","BUY"),("SELL","SELL")])
    total_quantity = forms.DecimalField(min_value=0.00000001, decimal_places=8)
    slices = forms.IntegerField(min_value=1, initial=5)
    duration = forms.IntegerField(min_value=1, initial=300)

class GridForm(forms.Form):
    symbol = forms.CharField(initial="BTCUSDT")
    lower = forms.DecimalField(min_value=0.00000001)
    upper = forms.DecimalField(min_value=0.00000001)
    steps = forms.IntegerField(min_value=1, initial=5)
    quantity = forms.DecimalField(min_value=0.00000001)
