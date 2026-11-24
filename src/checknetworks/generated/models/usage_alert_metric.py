from typing import Literal

UsageAlertMetric = Literal['callSpendMonth', 'callSpendToday', 'minutesMonth', 'smsMonth']

USAGE_ALERT_METRIC_VALUES: set[UsageAlertMetric] = { 'callSpendMonth', 'callSpendToday', 'minutesMonth', 'smsMonth',  }

def check_usage_alert_metric(value: str) -> UsageAlertMetric:
    if value in USAGE_ALERT_METRIC_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {USAGE_ALERT_METRIC_VALUES!r}")
