# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from typing import Any, Optional
from openapi_server.models.error_info import ErrorInfo
from openapi_server.models.sum_operation_request import SumOperationRequest
from openapi_server.models.sum_operation_response import SumOperationResponse
from openapi_server.models.version_response import VersionResponse


class BaseApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseApi.subclasses = BaseApi.subclasses + (cls,)

    async def operations_sum_post(
        self,
        sum_operation_request: Optional[SumOperationRequest],
    ) -> SumOperationResponse:
        """Adds the two numbers given in request body"""
        if not sum_operation_request:
            raise ValueError("Invalid request")
        return SumOperationResponse(result=sum_operation_request.num1 + sum_operation_request.num2)

    async def test_get(
        self,
    ) -> None:
        ...


    async def version_get(
        self,
    ) -> VersionResponse:
        return VersionResponse(version="1.0.0")
        ...
