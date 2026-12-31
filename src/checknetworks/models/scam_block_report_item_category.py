from typing import Literal

ScamBlockReportItemCategory = Literal['au_cli_from_intl_source', 'au_cli_no_rights_of_use', 'high_volume_short_duration', 'intl_cli_absent', 'intl_cli_invalid', 'service_number_as_cli', 'sms_from_other_cscp', 'sms_own_customer']

SCAM_BLOCK_REPORT_ITEM_CATEGORY_VALUES: set[ScamBlockReportItemCategory] = { 'au_cli_from_intl_source', 'au_cli_no_rights_of_use', 'high_volume_short_duration', 'intl_cli_absent', 'intl_cli_invalid', 'service_number_as_cli', 'sms_from_other_cscp', 'sms_own_customer',  }

def check_scam_block_report_item_category(value: str) -> ScamBlockReportItemCategory:
    if value in SCAM_BLOCK_REPORT_ITEM_CATEGORY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SCAM_BLOCK_REPORT_ITEM_CATEGORY_VALUES!r}")
