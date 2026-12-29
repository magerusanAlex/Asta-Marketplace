from collections.abc import Iterable
from dataclasses import dataclass

from app.core.errors import ApiError


@dataclass(frozen=True)
class CartLine:
    product_id: int
    store_id: int
    title: str
    unit_price_bani: int
    quantity: int

    @property
    def line_total_bani(self) -> int:
        return self.unit_price_bani * self.quantity


@dataclass(frozen=True)
class StoreOrder:
    store_id: int
    items: tuple[CartLine, ...]
    shipping_bani: int

    @property
    def subtotal_bani(self) -> int:
        return sum(item.line_total_bani for item in self.items)

    @property
    def total_bani(self) -> int:
        return self.subtotal_bani + self.shipping_bani


@dataclass(frozen=True)
class OrderSummary:
    orders: tuple[StoreOrder, ...]
    currency: str = "RON"

    @property
    def subtotal_bani(self) -> int:
        return sum(order.subtotal_bani for order in self.orders)

    @property
    def shipping_bani(self) -> int:
        return sum(order.shipping_bani for order in self.orders)

    @property
    def total_bani(self) -> int:
        return sum(order.total_bani for order in self.orders)


def courier_fee() -> int:
    return 1500


def pickup_fee() -> int:
    return 0


SHIPPING_FEES = {"COURIER": courier_fee, "PICKUP": pickup_fee}


def calculate_order_totals(
    items: Iterable[CartLine], shipping: str = "COURIER"
) -> OrderSummary:
    """Calculeaza comenzile din preturile serverului, cu o taxa per magazin."""
    if not isinstance(shipping, str) or shipping not in SHIPPING_FEES:
        raise ApiError(422, "INVALID_INPUT")
    shipping_fee = SHIPPING_FEES[shipping]

    by_store: dict[int, list[CartLine]] = {}
    for item in items:
        # In Python, isinstance(True, int) este adevarat. Cerem intregi stricti.
        if type(item.quantity) is not int or item.quantity <= 0:
            raise ApiError(422, "INVALID_INPUT")
        if type(item.unit_price_bani) is not int or item.unit_price_bani <= 0:
            raise ApiError(422, "INVALID_INPUT")
        by_store.setdefault(item.store_id, []).append(item)

    if not by_store:
        raise ApiError(409, "EMPTY_CART")

    orders = tuple(
        StoreOrder(store_id, tuple(lines), shipping_fee())
        for store_id, lines in by_store.items()
    )
    return OrderSummary(orders)
