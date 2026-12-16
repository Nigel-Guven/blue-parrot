from app.discount.discountTypeEnum import DiscountTypeEnum


def discountService(
    price: float,
    discountType: DiscountTypeEnum = DiscountTypeEnum.NO_DISCOUNT,
) -> float:
    return price * (1.0 - discountType.value)