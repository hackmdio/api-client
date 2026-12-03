from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.api_error_response import ApiErrorResponse
from ...models.api_quota_error_response import ApiQuotaErrorResponse
from ...models.api_request_error_response import ApiRequestErrorResponse
from ...models.note_version import NoteVersion
from ...types import Response


def _get_kwargs(
    note_id: str,
    version_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/notes/{note_id}/versions/{version_id}".format(
            note_id=quote(str(note_id), safe=""),
            version_id=quote(str(version_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApiError
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteVersion
    | None
):
    if response.status_code == 200:
        response_200 = NoteVersion.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiRequestErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiError.from_dict(response.json())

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
    ApiError
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteVersion
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    note_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    ApiError
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteVersion
]:
    """Get a note version

     Get one saved version with reconstructed content when available.

    Args:
        note_id (str):
        version_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteVersion]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        version_id=version_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    ApiError
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteVersion
    | None
):
    """Get a note version

     Get one saved version with reconstructed content when available.

    Args:
        note_id (str):
        version_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteVersion
    """

    return sync_detailed(
        note_id=note_id,
        version_id=version_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[
    ApiError
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteVersion
]:
    """Get a note version

     Get one saved version with reconstructed content when available.

    Args:
        note_id (str):
        version_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteVersion]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        version_id=version_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    version_id: str,
    *,
    client: AuthenticatedClient,
) -> (
    ApiError
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteVersion
    | None
):
    """Get a note version

     Get one saved version with reconstructed content when available.

    Args:
        note_id (str):
        version_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteVersion
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            version_id=version_id,
            client=client,
        )
    ).parsed
