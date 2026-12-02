from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_comment_error import ApiCommentError
from ...models.api_comment_resolution_conflict_error import ApiCommentResolutionConflictError
from ...models.api_comment_resolution_response import ApiCommentResolutionResponse
from ...models.api_error_response import ApiErrorResponse
from ...models.api_quota_error_response import ApiQuotaErrorResponse
from ...models.api_request_error_response import ApiRequestErrorResponse
from ...types import Response


def _get_kwargs(
    note_id: str,
    comment_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/notes/{note_id}/comments/{comment_id}/resolution".format(
            note_id=quote(str(note_id), safe=""),
            comment_id=quote(str(comment_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApiCommentError
    | ApiCommentResolutionConflictError
    | ApiCommentResolutionResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | None
):
    if response.status_code == 200:
        response_200 = ApiCommentResolutionResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ApiRequestErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ApiCommentError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiCommentError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ApiCommentResolutionConflictError.from_dict(response.json())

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
    ApiCommentError
    | ApiCommentResolutionConflictError
    | ApiCommentResolutionResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    note_id: str,
    comment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    ApiCommentError
    | ApiCommentResolutionConflictError
    | ApiCommentResolutionResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
]:
    """Unresolve a comment or thread.

    Args:
        note_id (str):
        comment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiCommentError | ApiCommentResolutionConflictError | ApiCommentResolutionResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        comment_id=comment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    comment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> (
    ApiCommentError
    | ApiCommentResolutionConflictError
    | ApiCommentResolutionResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | None
):
    """Unresolve a comment or thread.

    Args:
        note_id (str):
        comment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiCommentError | ApiCommentResolutionConflictError | ApiCommentResolutionResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse
    """

    return sync_detailed(
        note_id=note_id,
        comment_id=comment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    comment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    ApiCommentError
    | ApiCommentResolutionConflictError
    | ApiCommentResolutionResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
]:
    """Unresolve a comment or thread.

    Args:
        note_id (str):
        comment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiCommentError | ApiCommentResolutionConflictError | ApiCommentResolutionResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        comment_id=comment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    comment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> (
    ApiCommentError
    | ApiCommentResolutionConflictError
    | ApiCommentResolutionResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | ApiRequestErrorResponse
    | None
):
    """Unresolve a comment or thread.

    Args:
        note_id (str):
        comment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiCommentError | ApiCommentResolutionConflictError | ApiCommentResolutionResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | ApiRequestErrorResponse
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            comment_id=comment_id,
            client=client,
        )
    ).parsed
