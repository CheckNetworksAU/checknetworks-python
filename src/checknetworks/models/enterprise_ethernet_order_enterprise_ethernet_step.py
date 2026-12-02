from typing import Literal

EnterpriseEthernetOrderEnterpriseEthernetStep = Literal['accepted', 'appointmentScheduled', 'cancelled', 'carrierAccepted', 'carrierAcknowledged', 'completed', 'constructionStarted', 'placed', 'rejected', 'rescheduled', 'scheduled', 'serviceTestCompleted', 'siteSurveyCompleted', 'siteSurveyScheduled', 'submitted']

ENTERPRISE_ETHERNET_ORDER_ENTERPRISE_ETHERNET_STEP_VALUES: set[EnterpriseEthernetOrderEnterpriseEthernetStep] = { 'accepted', 'appointmentScheduled', 'cancelled', 'carrierAccepted', 'carrierAcknowledged', 'completed', 'constructionStarted', 'placed', 'rejected', 'rescheduled', 'scheduled', 'serviceTestCompleted', 'siteSurveyCompleted', 'siteSurveyScheduled', 'submitted',  }

def check_enterprise_ethernet_order_enterprise_ethernet_step(value: str) -> EnterpriseEthernetOrderEnterpriseEthernetStep:
    if value in ENTERPRISE_ETHERNET_ORDER_ENTERPRISE_ETHERNET_STEP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ENTERPRISE_ETHERNET_ORDER_ENTERPRISE_ETHERNET_STEP_VALUES!r}")
