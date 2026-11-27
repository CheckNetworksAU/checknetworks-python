from typing import Literal

CreateRetailPlanBodyMarginType0TypeType3Type1 = Literal['fixed', 'percent']

CREATE_RETAIL_PLAN_BODY_MARGIN_TYPE_0_TYPE_TYPE_3_TYPE_1_VALUES: set[CreateRetailPlanBodyMarginType0TypeType3Type1] = { 'fixed', 'percent',  }

def check_create_retail_plan_body_margin_type_0_type_type_3_type_1(value: str) -> CreateRetailPlanBodyMarginType0TypeType3Type1:
    if value in CREATE_RETAIL_PLAN_BODY_MARGIN_TYPE_0_TYPE_TYPE_3_TYPE_1_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_RETAIL_PLAN_BODY_MARGIN_TYPE_0_TYPE_TYPE_3_TYPE_1_VALUES!r}")
