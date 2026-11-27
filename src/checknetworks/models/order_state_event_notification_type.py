from typing import Literal

OrderStateEventNotificationType = Literal['AppointmentRescheduled', 'AppointmentScheduled', 'ConstructionCompleted', 'ConstructionStarted', 'InformationRequiredReminder', 'LocationChanged', 'OrderAccepted', 'OrderAcknowledged', 'OrderCancelled', 'OrderCompleted', 'OrderOnSchedule', 'OrderRejected', 'OrderRescheduled', 'OrderScheduled', 'RSPActionCompleted', 'RSPActionRequired', 'ServiceTestCompleted', 'SiteSurveyComplete']

ORDER_STATE_EVENT_NOTIFICATION_TYPE_VALUES: set[OrderStateEventNotificationType] = { 'AppointmentRescheduled', 'AppointmentScheduled', 'ConstructionCompleted', 'ConstructionStarted', 'InformationRequiredReminder', 'LocationChanged', 'OrderAccepted', 'OrderAcknowledged', 'OrderCancelled', 'OrderCompleted', 'OrderOnSchedule', 'OrderRejected', 'OrderRescheduled', 'OrderScheduled', 'RSPActionCompleted', 'RSPActionRequired', 'ServiceTestCompleted', 'SiteSurveyComplete',  }

def check_order_state_event_notification_type(value: str) -> OrderStateEventNotificationType:
    if value in ORDER_STATE_EVENT_NOTIFICATION_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ORDER_STATE_EVENT_NOTIFICATION_TYPE_VALUES!r}")
