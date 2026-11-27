from typing import Literal

PostServiceTestAvcBodyTest = Literal['DPU Port Reset', 'DPU Port Status', 'DPU Status', 'DSL Port Reset', 'Line Quality Diagnostic', 'Line State', 'Loopback Test', 'Metallic Line Test', 'NCD Port Reset', 'NCD Reset', 'NCD UNI-D Status', 'Network Performance Test', 'NTD Reset', 'NTD Status', 'Port Reset', 'Single End Line Test', 'UNI-D Status', 'UNI-V Status', 'WNTD Reset', 'WNTD Status']

POST_SERVICE_TEST_AVC_BODY_TEST_VALUES: set[PostServiceTestAvcBodyTest] = { 'DPU Port Reset', 'DPU Port Status', 'DPU Status', 'DSL Port Reset', 'Line Quality Diagnostic', 'Line State', 'Loopback Test', 'Metallic Line Test', 'NCD Port Reset', 'NCD Reset', 'NCD UNI-D Status', 'Network Performance Test', 'NTD Reset', 'NTD Status', 'Port Reset', 'Single End Line Test', 'UNI-D Status', 'UNI-V Status', 'WNTD Reset', 'WNTD Status',  }

def check_post_service_test_avc_body_test(value: str) -> PostServiceTestAvcBodyTest:
    if value in POST_SERVICE_TEST_AVC_BODY_TEST_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_SERVICE_TEST_AVC_BODY_TEST_VALUES!r}")
