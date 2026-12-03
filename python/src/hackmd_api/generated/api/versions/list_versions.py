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
from ...models.get_note_versions import GetNoteVersions
from ...types import UNSET, Response, Unset


def _get_kwargs(
    note_id: str,
    *,
    named_only: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    page: float | Unset = 1.0,
    limit: float | Unset = 50.0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["named_only"] = named_only

    params["q"] = q

    params["created_by"] = created_by

    params["created_after"] = created_after

    params["created_before"] = created_before

    params["page"] = page

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/notes/{note_id}/versions".format(
            note_id=quote(str(note_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteVersions
    | None
):
    if response.status_code == 200:
        response_200 = GetNoteVersions.from_dict(response.json())

        return response_200

    if response.status_code == 400:

        def _parse_response_400(data: object) -> ApiError | ApiRequestErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = ApiError.from_dict(data)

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
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteVersions
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    note_id: str,
    *,
    client: AuthenticatedClient,
    named_only: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    page: float | Unset = 1.0,
    limit: float | Unset = 50.0,
) -> Response[
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteVersions
]:
    """List note versions

     List saved versions for a note.

    Args:
        note_id (str):
        named_only (bool | Unset):
        q (str | Unset):
        created_by (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        page (float | Unset):  Default: 1.0.
        limit (float | Unset):  Default: 50.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteVersions]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        named_only=named_only,
        q=q,
        created_by=created_by,
        created_after=created_after,
        created_before=created_before,
        page=page,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    *,
    client: AuthenticatedClient,
    named_only: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    page: float | Unset = 1.0,
    limit: float | Unset = 50.0,
) -> (
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteVersions
    | None
):
    """List note versions

     List saved versions for a note.

    Args:
        note_id (str):
        named_only (bool | Unset):
        q (str | Unset):
        created_by (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        page (float | Unset):  Default: 1.0.
        limit (float | Unset):  Default: 50.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteVersions
    """

    return sync_detailed(
        note_id=note_id,
        client=client,
        named_only=named_only,
        q=q,
        created_by=created_by,
        created_after=created_after,
        created_before=created_before,
        page=page,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    *,
    client: AuthenticatedClient,
    named_only: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    page: float | Unset = 1.0,
    limit: float | Unset = 50.0,
) -> Response[
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteVersions
]:
    """List note versions

     List saved versions for a note.

    Args:
        note_id (str):
        named_only (bool | Unset):
        q (str | Unset):
        created_by (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        page (float | Unset):  Default: 1.0.
        limit (float | Unset):  Default: 50.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteVersions]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        named_only=named_only,
        q=q,
        created_by=created_by,
        created_after=created_after,
        created_before=created_before,
        page=page,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    *,
    client: AuthenticatedClient,
    named_only: bool | Unset = UNSET,
    q: str | Unset = UNSET,
    created_by: str | Unset = UNSET,
    created_after: str | Unset = UNSET,
    created_before: str | Unset = UNSET,
    page: float | Unset = 1.0,
    limit: float | Unset = 50.0,
) -> (
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteVersions
    | None
):
    """List note versions

     List saved versions for a note.

    Args:
        note_id (str):
        named_only (bool | Unset):
        q (str | Unset):
        created_by (str | Unset):
        created_after (str | Unset):
        created_before (str | Unset):
        page (float | Unset):  Default: 1.0.
        limit (float | Unset):  Default: 50.0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteVersions
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
            named_only=named_only,
            q=q,
            created_by=created_by,
            created_after=created_after,
            created_before=created_before,
            page=page,
            limit=limit,
        )
    ).parsed
