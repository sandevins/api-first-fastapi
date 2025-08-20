# coding: utf-8

from typing import ClassVar, Dict, List, Tuple  # noqa: F401

from typing import Any
from openapi_server.models.version_response import VersionResponse


class BaseDefaultApi:
    subclasses: ClassVar[Tuple] = ()

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        BaseDefaultApi.subclasses = BaseDefaultApi.subclasses + (cls,)
    async def test_get(
        self,
    ) -> None:
        ...


    async def version_get(
        self,
    ) -> VersionResponse:
        """Return a JSON object with the service version"""
        ...
