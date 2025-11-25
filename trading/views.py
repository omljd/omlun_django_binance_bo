from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import MarketOrderForm, LimitOrderForm, OCOForm, TWAPForm, GridForm
from .services.market_orders import place_market_order
from .services.limit_orders import place_limit_order
from .services.oco import emulate_oco
from .tasks import twap_task, start_grid_task
from .models import OrderLog

def dashboard(request):
    return render(request, "trading/dashboard.html")

import json
from decimal import Decimal

def decimal_to_float(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    if isinstance(obj, dict):
        return {k: decimal_to_float(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [decimal_to_float(x) for x in obj]
    return obj


def market_order_view(request):
    result = None
    if request.method == "POST":
        form = MarketOrderForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data

            # Convert Decimal to float
            safe_data = decimal_to_float(data)

            result = place_market_order(data["symbol"], data["side"], data["quantity"])

            # Convert result also to safe JSON
            safe_result = decimal_to_float(result)

            OrderLog.objects.create(
                symbol=data["symbol"],
                side=data["side"],
                order_type="MARKET",
                params=safe_data,
                response=safe_result,
            )

            messages.success(request, "Market order submitted (see logs).")
    else:
        form = MarketOrderForm()

    return render(request, "trading/market_order.html", {"form": form, "result": result})


def limit_order_view(request):
    result = None
    if request.method == "POST":
        form = LimitOrderForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            result = place_limit_order(d["symbol"], d["side"], d["quantity"], d["price"], d["time_in_force"])
            OrderLog.objects.create(symbol=d["symbol"], side=d["side"],
                        order_type="LIMIT", params=d, response=result)

            messages.success(request, "Limit order submitted (see logs).")
    else:
        form = LimitOrderForm()
    return render(request, "trading/limit_order.html", {"form": form, "result": result})

def oco_view(request):
    if request.method == "POST":
        form = OCOForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            emulate_oco(d["symbol"], d["side"], d["quantity"], d["tp_price"], d["stop_price"])
            OrderLog.objects.create(symbol=d["symbol"], side=d["side"], order_type="OCO", params=d)
            messages.success(request, "OCO flow started (check logs).")
            return redirect("dashboard")
    else:
        form = OCOForm()
    return render(request, "trading/oco.html", {"form": form})

def twap_view(request):
    if request.method == "POST":
        form = TWAPForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            task = twap_task.delay(d["symbol"], d["side"], float(d["total_quantity"]), int(d["slices"]), int(d["duration"]))
            OrderLog.objects.create(symbol=d["symbol"], side=d["side"], order_type="TWAP", params=d, response={"task_id": task.id})
            messages.success(request, f"TWAP task started: {task.id}")
            return redirect("dashboard")
    else:
        form = TWAPForm()
    return render(request, "trading/twap.html", {"form": form})

def grid_view(request):
    if request.method == "POST":
        form = GridForm(request.POST)
        if form.is_valid():
            d = form.cleaned_data
            # For demo start/stop simple tasks
            start_grid_task.delay(d["symbol"], float(d["lower"]), float(d["upper"]), int(d["steps"]), float(d["quantity"]))
            OrderLog.objects.create(symbol=d["symbol"], side="GRID", order_type="GRID", params=d)
            messages.success(request, "Grid strategy started (see logs).")
            return redirect("dashboard")
    else:
        form = GridForm()
    return render(request, "trading/grid.html", {"form": form})
