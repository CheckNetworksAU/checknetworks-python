from typing import Literal

GiveEndUserHardshipCreditActionNoticeBodyAction = Literal['disconnection', 'restriction', 'suspension']

GIVE_END_USER_HARDSHIP_CREDIT_ACTION_NOTICE_BODY_ACTION_VALUES: set[GiveEndUserHardshipCreditActionNoticeBodyAction] = { 'disconnection', 'restriction', 'suspension',  }

def check_give_end_user_hardship_credit_action_notice_body_action(value: str) -> GiveEndUserHardshipCreditActionNoticeBodyAction:
    if value in GIVE_END_USER_HARDSHIP_CREDIT_ACTION_NOTICE_BODY_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GIVE_END_USER_HARDSHIP_CREDIT_ACTION_NOTICE_BODY_ACTION_VALUES!r}")
