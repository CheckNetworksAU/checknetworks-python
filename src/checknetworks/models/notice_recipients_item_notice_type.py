from typing import Literal

NoticeRecipientsItemNoticeType = Literal['carrierCease', 'connectionProblems', 'emergencyCall', 'hostedPbxOutage', 'hostedPbxSpendCap', 'hostedPbxSuspended', 'ontUpgrade', 'orderActionRequired', 'outage', 'recordingDeliveryFailing', 'serviceDegradation', 'serviceOffline', 'smsDeliveryFailing', 'transitDown', 'webhookEndpointDisabled']

NOTICE_RECIPIENTS_ITEM_NOTICE_TYPE_VALUES: set[NoticeRecipientsItemNoticeType] = { 'carrierCease', 'connectionProblems', 'emergencyCall', 'hostedPbxOutage', 'hostedPbxSpendCap', 'hostedPbxSuspended', 'ontUpgrade', 'orderActionRequired', 'outage', 'recordingDeliveryFailing', 'serviceDegradation', 'serviceOffline', 'smsDeliveryFailing', 'transitDown', 'webhookEndpointDisabled',  }

def check_notice_recipients_item_notice_type(value: str) -> NoticeRecipientsItemNoticeType:
    if value in NOTICE_RECIPIENTS_ITEM_NOTICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NOTICE_RECIPIENTS_ITEM_NOTICE_TYPE_VALUES!r}")
