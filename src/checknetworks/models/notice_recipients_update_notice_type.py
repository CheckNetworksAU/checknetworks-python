from typing import Literal

NoticeRecipientsUpdateNoticeType = Literal['carrierCease', 'connectionProblems', 'emergencyCall', 'hostedPbxOutage', 'hostedPbxSpendCap', 'hostedPbxSuspended', 'ontUpgrade', 'orderActionRequired', 'outage', 'recordingDeliveryFailing', 'serviceDegradation', 'serviceOffline', 'smsDeliveryFailing', 'transitDown', 'webhookEndpointDisabled']

NOTICE_RECIPIENTS_UPDATE_NOTICE_TYPE_VALUES: set[NoticeRecipientsUpdateNoticeType] = { 'carrierCease', 'connectionProblems', 'emergencyCall', 'hostedPbxOutage', 'hostedPbxSpendCap', 'hostedPbxSuspended', 'ontUpgrade', 'orderActionRequired', 'outage', 'recordingDeliveryFailing', 'serviceDegradation', 'serviceOffline', 'smsDeliveryFailing', 'transitDown', 'webhookEndpointDisabled',  }

def check_notice_recipients_update_notice_type(value: str) -> NoticeRecipientsUpdateNoticeType:
    if value in NOTICE_RECIPIENTS_UPDATE_NOTICE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {NOTICE_RECIPIENTS_UPDATE_NOTICE_TYPE_VALUES!r}")
