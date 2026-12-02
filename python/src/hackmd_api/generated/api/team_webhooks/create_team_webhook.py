from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error_response import ApiErrorResponse
from ...models.api_quota_error_response import ApiQuotaErrorResponse
from ...models.api_request_error_response import ApiRequestErrorResponse
from ...models.api_validation_error import ApiValidationError
from ...models.create_api_webhook_body import CreateApiWebhookBody
from ...models.create_team_webhook_response_201 import CreateTeamWebhookResponse201
from ...models.webhook_api_error_response import WebhookApiErrorResponse
from ...types import Response


def _get_kwargs(
    teampath: str,
    *,
    body: CreateApiWebhookBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/teams/{teampath}/webhooks".format(
            teampath=quote(str(teampath), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | WebhookApiErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiValidationError
    | CreateTeamWebhookResponse201
    | None
):
    if response.status_code == 201:
        response_201 = CreateTeamWebhookResponse201.from_dict(response.json())

        return response_201

    if response.status_code == 400:

        def _parse_response_400(data: object) -> ApiRequestErrorResponse | WebhookApiErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = WebhookApiErrorResponse.from_dict(data)

                return response_400_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_400_type_1 = ApiRequestErrorResponse.from_dict(data)

            return response_400_type_1

        response_400 = _parse_response_400(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:

        def _parse_response_404(data: object) -> ApiErrorResponse | WebhookApiErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_404_type_0 = WebhookApiErrorResponse.from_dict(data)

                return response_404_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_404_type_1 = ApiErrorResponse.from_dict(data)

            return response_404_type_1

        response_404 = _parse_response_404(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = ApiValidationError.from_dict(response.json())

        return response_422

    if response.status_code == 429:

        def _parse_response_429(
            data: object,
        ) -> ApiErrorResponse | ApiQuotaErrorResponse | WebhookApiErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_429_type_0 = WebhookApiErrorResponse.from_dict(data)

                return response_429_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_rate_limit_error_response_type_0 = ApiErrorResponse.from_dict(
                    data
                )

                return componentsschemas_api_rate_limit_error_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_api_rate_limit_error_response_type_1 = (
                ApiQuotaErrorResponse.from_dict(data)
            )

            return componentsschemas_api_rate_limit_error_response_type_1

        response_429 = _parse_response_429(response.json())

        return response_429

    if response.status_code == 500:

        def _parse_response_500(data: object) -> ApiErrorResponse | ApiRequestErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_api_server_error_response_type_0 = ApiErrorResponse.from_dict(
                    data
                )

                return componentsschemas_api_server_error_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_api_server_error_response_type_1 = ApiRequestErrorResponse.from_dict(
                data
            )

            return componentsschemas_api_server_error_response_type_1

        response_500 = _parse_response_500(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | WebhookApiErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiValidationError
    | CreateTeamWebhookResponse201
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    teampath: str,
    *,
    client: AuthenticatedClient,
    body: CreateApiWebhookBody,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | WebhookApiErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiValidationError
    | CreateTeamWebhookResponse201
]:
    """Create a webhook in a team workspace.
    The signing secret is returned only once and cannot be retrieved later.

    Args:
        teampath (str):
        body (CreateApiWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | WebhookApiErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiValidationError | CreateTeamWebhookResponse201]
    """

    kwargs = _get_kwargs(
        teampath=teampath,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    teampath: str,
    *,
    client: AuthenticatedClient,
    body: CreateApiWebhookBody,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | WebhookApiErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiValidationError
    | CreateTeamWebhookResponse201
    | None
):
    """Create a webhook in a team workspace.
    The signing secret is returned only once and cannot be retrieved later.

    Args:
        teampath (str):
        body (CreateApiWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | WebhookApiErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiValidationError | CreateTeamWebhookResponse201
    """

    return sync_detailed(
        teampath=teampath,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    teampath: str,
    *,
    client: AuthenticatedClient,
    body: CreateApiWebhookBody,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | WebhookApiErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiValidationError
    | CreateTeamWebhookResponse201
]:
    """Create a webhook in a team workspace.
    The signing secret is returned only once and cannot be retrieved later.

    Args:
        teampath (str):
        body (CreateApiWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | WebhookApiErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiValidationError | CreateTeamWebhookResponse201]
    """

    kwargs = _get_kwargs(
        teampath=teampath,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    teampath: str,
    *,
    client: AuthenticatedClient,
    body: CreateApiWebhookBody,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | WebhookApiErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiValidationError
    | CreateTeamWebhookResponse201
    | None
):
    """Create a webhook in a team workspace.
    The signing secret is returned only once and cannot be retrieved later.

    Args:
        teampath (str):
        body (CreateApiWebhookBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | WebhookApiErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiValidationError | CreateTeamWebhookResponse201
    """

    return (
        await asyncio_detailed(
            teampath=teampath,
            client=client,
            body=body,
        )
    ).parsed
