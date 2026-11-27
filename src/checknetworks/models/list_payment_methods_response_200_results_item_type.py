from typing import Literal

ListPaymentMethodsResponse200ResultsItemType = Literal['card', 'direct_debit']

LIST_PAYMENT_METHODS_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES: set[ListPaymentMethodsResponse200ResultsItemType] = { 'card', 'direct_debit',  }

def check_list_payment_methods_response_200_results_item_type(value: str) -> ListPaymentMethodsResponse200ResultsItemType:
    if value in LIST_PAYMENT_METHODS_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {LIST_PAYMENT_METHODS_RESPONSE_200_RESULTS_ITEM_TYPE_VALUES!r}")
