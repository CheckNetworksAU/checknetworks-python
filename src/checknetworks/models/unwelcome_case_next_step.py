from typing import Literal

UnwelcomeCaseNextStep = Literal['acknowledge', 'askConsent', 'disconnect', 'done', 'firstWarning', 'noConsent', 'otherProvider', 'secondWarning', 'senderHidden', 'suspend', 'undertaking', 'watch', 'withUs']

UNWELCOME_CASE_NEXT_STEP_VALUES: set[UnwelcomeCaseNextStep] = { 'acknowledge', 'askConsent', 'disconnect', 'done', 'firstWarning', 'noConsent', 'otherProvider', 'secondWarning', 'senderHidden', 'suspend', 'undertaking', 'watch', 'withUs',  }

def check_unwelcome_case_next_step(value: str) -> UnwelcomeCaseNextStep:
    if value in UNWELCOME_CASE_NEXT_STEP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UNWELCOME_CASE_NEXT_STEP_VALUES!r}")
