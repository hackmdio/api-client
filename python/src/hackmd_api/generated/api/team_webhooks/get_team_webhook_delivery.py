from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error_response import ApiErrorResponse
from ...models.api_quota_error_response import ApiQuotaErrorResponse
from ...models.api_request_error_response import ApiRequestErrorResponse
from ...models.api_webhook_delivery import ApiWebhookDelivery
from ...models.webhook_api_error_response import WebhookApiErrorResponse
from ...types import Response


def _get_kwargs(
    teampath: str,
    hook_id: str,
    delivery_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/teams/{teampath}/webhooks/{hook_id}/deliveries/{delivery_id}".format(
            teampath=quote(str(teampath), safe=""),
            hook_id=quote(str(hook_id), safe=""),
            delivery_id=quote(str(delivery_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiWebhookDelivery
    | None
):
    if response.status_code == 200:
        response_200 = ApiWebhookDelivery.from_dict(response.json())

        return response_200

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

    if response.status_code == 429:

        def _parse_response_429(data: object) -> ApiErrorResponse | ApiQuotaErrorResponse:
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
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiWebhookDelivery
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    teampath: str,
    hook_id: str,
    delivery_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiWebhookDelivery
]:
    """Get a team webhook delivery within the plan's retention window.

    Args:
        teampath (str):
        hook_id (str):
        delivery_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiWebhookDelivery]
    """

    kwargs = _get_kwargs(
        teampath=teampath,
        hook_id=hook_id,
        delivery_id=delivery_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    teampath: str,
    hook_id: str,
    delivery_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiWebhookDelivery
    | None
):
    """Get a team webhook delivery within the plan's retention window.

    Args:
        teampath (str):
        hook_id (str):
        delivery_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiWebhookDelivery
    """

    return sync_detailed(
        teampath=teampath,
        hook_id=hook_id,
        delivery_id=delivery_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    teampath: str,
    hook_id: str,
    delivery_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiWebhookDelivery
]:
    """Get a team webhook delivery within the plan's retention window.

    Args:
        teampath (str):
        hook_id (str):
        delivery_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiWebhookDelivery]
    """

    kwargs = _get_kwargs(
        teampath=teampath,
        hook_id=hook_id,
        delivery_id=delivery_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    teampath: str,
    hook_id: str,
    delivery_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | WebhookApiErrorResponse
    | ApiRequestErrorResponse
    | WebhookApiErrorResponse
    | ApiWebhookDelivery
    | None
):
    """Get a team webhook delivery within the plan's retention window.

    Args:
        teampath (str):
        hook_id (str):
        delivery_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | WebhookApiErrorResponse | ApiRequestErrorResponse | WebhookApiErrorResponse | ApiWebhookDelivery
    """

    return (
        await asyncio_detailed(
            teampath=teampath,
            hook_id=hook_id,
            delivery_id=delivery_id,
            client=client,
        )
    ).parsed
