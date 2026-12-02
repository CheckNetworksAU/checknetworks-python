from typing import Literal

ReceiveSandboxTestFaxResponse202ResultStatus = Literal['queued']

RECEIVE_SANDBOX_TEST_FAX_RESPONSE_202_RESULT_STATUS_VALUES: set[ReceiveSandboxTestFaxResponse202ResultStatus] = { 'queued',  }

def check_receive_sandbox_test_fax_response_202_result_status(value: str) -> ReceiveSandboxTestFaxResponse202ResultStatus:
    if value in RECEIVE_SANDBOX_TEST_FAX_RESPONSE_202_RESULT_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RECEIVE_SANDBOX_TEST_FAX_RESPONSE_202_RESULT_STATUS_VALUES!r}")
