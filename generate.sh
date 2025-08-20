#!/bin/bash

docker run --rm -v "${PWD}:/local" openapitools/openapi-generator-cli generate -i /local/openapi/openapi2.yml -g python-fastapi -o /local/.