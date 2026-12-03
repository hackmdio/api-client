from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error_response import ApiErrorResponse
from ...models.api_quota_error_response import ApiQuotaErrorResponse
from ...models.api_request_error_response import ApiRequestErrorResponse
from ...models.note import Note
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: float | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/history",
        "params": params,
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
    | ApiRequestErrorResponse
    | list[Note]
    | None
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for componentsschemas_get_user_history_item_data in _response_200:
            componentsschemas_get_user_history_item = Note.from_dict(
                componentsschemas_get_user_history_item_data
            )

            response_200.append(componentsschemas_get_user_history_item)

        return response_200

    if response.status_code == 400:
        response_400 = ApiRequestErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiErrorResponse.from_dict(response.json())

        return response_401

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
    | ApiRequestErrorResponse
    | list[Note]
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: float | Unset = UNSET,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | list[Note]
]:
    """Get note history for the current user

    Args:
        limit (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | list[Note]]
    """

    kwargs = _get_kwargs(
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    limit: float | Unset = UNSET,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | list[Note]
    | None
):
    """Get note history for the current user

    Args:
        limit (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | list[Note]
    """

    return sync_detailed(
        client=client,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: float | Unset = UNSET,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | list[Note]
]:
    """Get note history for the current user

    Args:
        limit (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | list[Note]]
    """

    kwargs = _get_kwargs(
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: float | Unset = UNSET,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | list[Note]
    | None
):
    """Get note history for the current user

    Args:
        limit (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | list[Note]
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
        )
    ).parsed
