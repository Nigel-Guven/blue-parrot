from enum import Enum

class DiscountTypeEnum(Enum):
    SUMMER_SALE = 0.2
    WINTER_SALE = 0.3
    STAFFDISCOUNT = 0.5
    BLACKFRIDAYSALE = 0.6
    EVERYTHING_MUST_GO = 0.9
    NO_DISCOUNT = 1.0
    