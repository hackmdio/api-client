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
from ...models.create_note_version_body import CreateNoteVersionBody
from ...models.no_content_change_error import NoContentChangeError
from ...models.note_version_metadata import NoteVersionMetadata
from ...models.version_already_named_error import VersionAlreadyNamedError
from ...types import Response


def _get_kwargs(
    note_id: str,
    *,
    body: CreateNoteVersionBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/notes/{note_id}/versions".format(
            note_id=quote(str(note_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    | NoContentChangeError
    | VersionAlreadyNamedError
    | NoteVersionMetadata
    | None
):
    if response.status_code == 201:
        response_201 = NoteVersionMetadata.from_dict(response.json())

        return response_201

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

    if response.status_code == 409:

        def _parse_response_409(data: object) -> NoContentChangeError | VersionAlreadyNamedError:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_create_note_version_conflict_error_type_0 = (
                    NoContentChangeError.from_dict(data)
                )

                return componentsschemas_create_note_version_conflict_error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_create_note_version_conflict_error_type_1 = (
                VersionAlreadyNamedError.from_dict(data)
            )

            return componentsschemas_create_note_version_conflict_error_type_1

        response_409 = _parse_response_409(response.json())

        return response_409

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
    | NoContentChangeError
    | VersionAlreadyNamedError
    | NoteVersionMetadata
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
    body: CreateNoteVersionBody,
) -> Response[
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | NoContentChangeError
    | VersionAlreadyNamedError
    | NoteVersionMetadata
]:
    """Create a named note version

     Create a named version from live note content or an existing saved version. When
    live note content has changed, this creates and names a new saved version. When
    live content matches the latest system version, that version is named in place and
    returned with 201. When it matches the latest user-named version, the response is
    409 `no_content_change`. Naming an already named `version:{id}` returns 409
    `version_already_named`.

    Args:
        note_id (str):
        body (CreateNoteVersionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | NoContentChangeError | VersionAlreadyNamedError | NoteVersionMetadata]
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
    body: CreateNoteVersionBody,
) -> (
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | NoContentChangeError
    | VersionAlreadyNamedError
    | NoteVersionMetadata
    | None
):
    """Create a named note version

     Create a named version from live note content or an existing saved version. When
    live note content has changed, this creates and names a new saved version. When
    live content matches the latest system version, that version is named in place and
    returned with 201. When it matches the latest user-named version, the response is
    409 `no_content_change`. Naming an already named `version:{id}` returns 409
    `version_already_named`.

    Args:
        note_id (str):
        body (CreateNoteVersionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | NoContentChangeError | VersionAlreadyNamedError | NoteVersionMetadata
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
    body: CreateNoteVersionBody,
) -> Response[
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | NoContentChangeError
    | VersionAlreadyNamedError
    | NoteVersionMetadata
]:
    """Create a named note version

     Create a named version from live note content or an existing saved version. When
    live note content has changed, this creates and names a new saved version. When
    live content matches the latest system version, that version is named in place and
    returned with 201. When it matches the latest user-named version, the response is
    409 `no_content_change`. Naming an already named `version:{id}` returns 409
    `version_already_named`.

    Args:
        note_id (str):
        body (CreateNoteVersionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | NoContentChangeError | VersionAlreadyNamedError | NoteVersionMetadata]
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
    body: CreateNoteVersionBody,
) -> (
    ApiError
    | ApiError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | NoContentChangeError
    | VersionAlreadyNamedError
    | NoteVersionMetadata
    | None
):
    """Create a named note version

     Create a named version from live note content or an existing saved version. When
    live note content has changed, this creates and names a new saved version. When
    live content matches the latest system version, that version is named in place and
    returned with 201. When it matches the latest user-named version, the response is
    409 `no_content_change`. Naming an already named `version:{id}` returns 409
    `version_already_named`.

    Args:
        note_id (str):
        body (CreateNoteVersionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApiError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | NoContentChangeError | VersionAlreadyNamedError | NoteVersionMetadata
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
            body=body,
        )
    ).parsed
