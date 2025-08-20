# coding: utf-8

from typing import Dict, List  # noqa: F401
import importlib
import pkgutil

from openapi_server.apis.api_base import BaseApi
import openapi_server.impl

from fastapi import (  # noqa: F401
    APIRouter,
    Body,
    Cookie,
    Depends,
    Form,
    Header,
    HTTPException,
    Path,
    Query,
    Response,
    Security,
    status,
)

from openapi_server.models.extra_models import TokenModel  # noqa: F401
from typing import Any, Optional
from openapi_server.models.error_info import ErrorInfo
from openapi_server.models.sum_operation_request import SumOperationRequest
from openapi_server.models.sum_operation_response import SumOperationResponse
from openapi_server.models.version_response import VersionResponse


router = APIRouter()

ns_pkg = openapi_server.impl
for _, name, _ in pkgutil.iter_modules(ns_pkg.__path__, ns_pkg.__name__ + "."):
    importlib.import_module(name)


@router.post(
    "/operations/sum",
    responses={
        200: {"model": SumOperationResponse, "description": "The sum of the two numbers is returned"},
        400: {"model": ErrorInfo, "description": "The request parameters are invalid"},
    },
    tags=["default"],
    summary="Adds two numbers",
    response_model_by_alias=True,
)
async def operations_sum_post(
    sum_operation_request: Optional[SumOperationRequest] = Body(None, description=""),
) -> SumOperationResponse:
    """Adds the two numbers given in request body"""
    if not BaseApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseApi.subclasses[0]().operations_sum_post(sum_operation_request)


@router.get(
    "/test",
    responses={
        200: {"description": "OK"},
    },
    tags=["default"],
    response_model_by_alias=True,
)
async def test_get(
) -> None:
    if not BaseApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseApi.subclasses[0]().test_get()


@router.get(
    "/version",
    responses={
        200: {"model": VersionResponse, "description": "The version is returned correctly"},
    },
    tags=["default"],
    summary="Retrieve service version",
    response_model_by_alias=True,
)
async def version_get(
) -> VersionResponse:
    """Return a JSON object with the service version"""
    if not BaseApi.subclasses:
        raise HTTPException(status_code=500, detail="Not implemented")
    return await BaseApi.subclasses[0]().version_get()
