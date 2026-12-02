from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error_response import ApiErrorResponse
from ...models.api_quota_error_response import ApiQuotaErrorResponse
from ...models.api_request_error_response import ApiRequestErrorResponse
from ...models.note_image_upload_response import NoteImageUploadResponse
from ...models.upload_note_image_body import UploadNoteImageBody
from ...types import Response


def _get_kwargs(
    note_id: str,
    *,
    body: UploadNoteImageBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/notes/{note_id}/images".format(
            note_id=quote(str(note_id), safe=""),
        ),
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteImageUploadResponse
    | None
):
    if response.status_code == 201:
        response_201 = NoteImageUploadResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ApiRequestErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:

        def _parse_response_403(data: object) -> ApiErrorResponse | ApiRequestErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_403_type_0 = ApiErrorResponse.from_dict(data)

                return response_403_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_403_type_1 = ApiRequestErrorResponse.from_dict(data)

            return response_403_type_1

        response_403 = _parse_response_403(response.json())

        return response_403

    if response.status_code == 413:
        response_413 = ApiRequestErrorResponse.from_dict(response.json())

        return response_413

    if response.status_code == 415:
        response_415 = ApiRequestErrorResponse.from_dict(response.json())

        return response_415

    if response.status_code == 422:
        response_422 = ApiRequestErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:

        def _parse_response_429(
            data: object,
        ) -> ApiErrorResponse | ApiQuotaErrorResponse | ApiRequestErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_429_type_0 = ApiRequestErrorResponse.from_dict(data)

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
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteImageUploadResponse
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
    body: UploadNoteImageBody,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteImageUploadResponse
]:
    """Upload an image for a note.

    Args:
        note_id (str):
        body (UploadNoteImageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteImageUploadResponse]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    *,
    client: AuthenticatedClient,
    body: UploadNoteImageBody,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteImageUploadResponse
    | None
):
    """Upload an image for a note.

    Args:
        note_id (str):
        body (UploadNoteImageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteImageUploadResponse
    """

    return sync_detailed(
        note_id=note_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    *,
    client: AuthenticatedClient,
    body: UploadNoteImageBody,
) -> Response[
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteImageUploadResponse
]:
    """Upload an image for a note.

    Args:
        note_id (str):
        body (UploadNoteImageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteImageUploadResponse]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    *,
    client: AuthenticatedClient,
    body: UploadNoteImageBody,
) -> (
    ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | NoteImageUploadResponse
    | None
):
    """Upload an image for a note.

    Args:
        note_id (str):
        body (UploadNoteImageBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiRequestErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse | NoteImageUploadResponse
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
            body=body,
        )
    ).parsed
