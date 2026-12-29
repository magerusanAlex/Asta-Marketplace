from dataclasses import replace

import pytest

from app.core.errors import ApiError
from app.modules.shopping.service import CartLine, calculate_order_totals


CUP = CartLine(product_id=1, store_id=11, title="Cana", unit_price_bani=4990, quantity=2)
MOUSE = CartLine(product_id=2, store_id=22, title="Mouse", unit_price_bani=8000, quantity=1)


def test_courier_totals_for_two_stores():
    result = calculate_order_totals([CUP, MOUSE], shipping="COURIER")

    assert result.currency == "RON"
    assert result.subtotal_bani == 17980
    assert result.shipping_bani == 3000
    assert result.total_bani == 20980
    assert len(result.orders) == 2

    orders = {order.store_id: order for order in result.orders}
    assert orders[11].items == (CUP,)
    assert orders[11].subtotal_bani == 9980
    assert orders[11].shipping_bani == 1500
    assert orders[11].total_bani == 11480
    assert orders[22].items == (MOUSE,)
    assert orders[22].subtotal_bani == 8000
    assert orders[22].shipping_bani == 1500
    assert orders[22].total_bani == 9500


def test_two_products_from_one_store_pay_one_courier_fee_by_default():
    second_product = replace(MOUSE, store_id=CUP.store_id)
    result = calculate_order_totals([CUP, second_product])

    assert len(result.orders) == 1
    assert result.orders[0].items == (CUP, second_product)
    assert result.subtotal_bani == 17980
    assert result.shipping_bani == 1500
    assert result.total_bani == 19480


def test_non_adjacent_lines_are_grouped_without_changing_the_cart():
    third_product = CartLine(3, 11, "Farfurie", 1001, 3)
    items = [CUP, MOUSE, third_product]

    result = calculate_order_totals(items)

    assert items == [CUP, MOUSE, third_product]
    assert len(result.orders) == 2
    orders = {order.store_id: order for order in result.orders}
    assert orders[11].items == (CUP, third_product)
    assert orders[11].subtotal_bani == 12983
    assert result.shipping_bani == 3000
    assert result.total_bani == 23983


def test_pickup_is_free_for_every_store():
    result = calculate_order_totals([CUP, MOUSE], shipping="PICKUP")

    assert result.subtotal_bani == result.total_bani == 17980
    assert result.shipping_bani == 0
    assert all(order.shipping_bani == 0 for order in result.orders)
    assert {order.store_id: order.total_bani for order in result.orders} == {11: 9980, 22: 8000}


def test_empty_cart_cannot_be_ordered():
    with pytest.raises(ApiError) as error:
        calculate_order_totals([])

    assert (error.value.status_code, error.value.code) == (409, "EMPTY_CART")


@pytest.mark.parametrize("quantity", [0, -1, 1.5, "2", True])
def test_quantity_must_be_a_positive_integer(quantity):
    with pytest.raises(ApiError) as error:
        calculate_order_totals([CUP, replace(MOUSE, quantity=quantity)])

    assert (error.value.status_code, error.value.code) == (422, "INVALID_INPUT")


@pytest.mark.parametrize("price", [0, -100, 49.90, True])
def test_price_must_be_positive_integer_bani(price):
    with pytest.raises(ApiError) as error:
        calculate_order_totals([replace(CUP, unit_price_bani=price)])

    assert (error.value.status_code, error.value.code) == (422, "INVALID_INPUT")


def test_unknown_shipping_is_rejected():
    with pytest.raises(ApiError) as error:
        calculate_order_totals([CUP], shipping="EXPRESS")

    assert (error.value.status_code, error.value.code) == (422, "INVALID_INPUT")
