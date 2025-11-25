from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("market-order/", views.market_order_view, name="market_order"),
    path("limit-order/", views.limit_order_view, name="limit_order"),
    path("oco/", views.oco_view, name="oco"),
    path("twap/", views.twap_view, name="twap"),
    path("grid/", views.grid_view, name="grid"),
]
