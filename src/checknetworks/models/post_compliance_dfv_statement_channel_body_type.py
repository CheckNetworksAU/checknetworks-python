from typing import Literal

PostComplianceDfvStatementChannelBodyType = Literal['email', 'in_person', 'online_chat', 'phone_line', 'webform']

POST_COMPLIANCE_DFV_STATEMENT_CHANNEL_BODY_TYPE_VALUES: set[PostComplianceDfvStatementChannelBodyType] = { 'email', 'in_person', 'online_chat', 'phone_line', 'webform',  }

def check_post_compliance_dfv_statement_channel_body_type(value: str) -> PostComplianceDfvStatementChannelBodyType:
    if value in POST_COMPLIANCE_DFV_STATEMENT_CHANNEL_BODY_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {POST_COMPLIANCE_DFV_STATEMENT_CHANNEL_BODY_TYPE_VALUES!r}")
