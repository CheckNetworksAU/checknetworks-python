from typing import Literal

PostDataServiceRoutedPrefixBodyPrefixLength = Literal[27, 28, 29, 30, 32]

POST_DATA_SERVICE_ROUTED_PREFIX_BODY_PREFIX_LENGTH_VALUES: set[PostDataServiceRoutedPrefixBodyPrefixLength] = { 27, 28, 29, 30, 32,  }

def check_post_data_service_routed_prefix_body_prefix_length(value: int) -> PostDataServiceRoutedPrefixBodyPrefixLength:
    if value in POST_DATA_SERVICE_ROUTED_PREFIX_BODY_PREFIX_LENGTH_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_DATA_SERVICE_ROUTED_PREFIX_BODY_PREFIX_LENGTH_VALUES!r}")
