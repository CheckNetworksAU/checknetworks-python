from typing import Literal

WebhookOrderEventDataEnterpriseEthernetStep = Literal['accepted', 'appointmentScheduled', 'cancelled', 'carrierAccepted', 'carrierAcknowledged', 'completed', 'constructionStarted', 'placed', 'rejected', 'rescheduled', 'scheduled', 'serviceTestCompleted', 'siteSurveyCompleted', 'siteSurveyScheduled', 'submitted']

WEBHOOK_ORDER_EVENT_DATA_ENTERPRISE_ETHERNET_STEP_VALUES: set[WebhookOrderEventDataEnterpriseEthernetStep] = { 'accepted', 'appointmentScheduled', 'cancelled', 'carrierAccepted', 'carrierAcknowledged', 'completed', 'constructionStarted', 'placed', 'rejected', 'rescheduled', 'scheduled', 'serviceTestCompleted', 'siteSurveyCompleted', 'siteSurveyScheduled', 'submitted',  }

def check_webhook_order_event_data_enterprise_ethernet_step(value: str) -> WebhookOrderEventDataEnterpriseEthernetStep:
    if value in WEBHOOK_ORDER_EVENT_DATA_ENTERPRISE_ETHERNET_STEP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WEBHOOK_ORDER_EVENT_DATA_ENTERPRISE_ETHERNET_STEP_VALUES!r}")
