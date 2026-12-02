from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_comment_error import ApiCommentError
from ...models.api_comment_status import ApiCommentStatus
from ...models.api_error_response import ApiErrorResponse
from ...models.api_quota_error_response import ApiQuotaErrorResponse
from ...models.api_request_error_response import ApiRequestErrorResponse
from ...models.get_note_comments import GetNoteComments
from ...models.list_note_comments_sort import ListNoteCommentsSort
from ...types import UNSET, Response, Unset


def _get_kwargs(
    note_id: str,
    *,
    page: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    sort: ListNoteCommentsSort | Unset = ListNoteCommentsSort.ASC,
    thread_id: UUID | Unset = UNSET,
    comment_status: ApiCommentStatus | Unset = UNSET,
    thread_status: ApiCommentStatus | Unset = UNSET,
    is_thread_head: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page"] = page

    params["limit"] = limit

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort.value

    params["sort"] = json_sort

    json_thread_id: str | Unset = UNSET
    if not isinstance(thread_id, Unset):
        json_thread_id = str(thread_id)
    params["threadId"] = json_thread_id

    json_comment_status: str | Unset = UNSET
    if not isinstance(comment_status, Unset):
        json_comment_status = comment_status.value

    params["commentStatus"] = json_comment_status

    json_thread_status: str | Unset = UNSET
    if not isinstance(thread_status, Unset):
        json_thread_status = thread_status.value

    params["threadStatus"] = json_thread_status

    params["isThreadHead"] = is_thread_head

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/notes/{note_id}/comments".format(
            note_id=quote(str(note_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApiCommentError
    | ApiCommentError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteComments
    | None
):
    if response.status_code == 200:
        response_200 = GetNoteComments.from_dict(response.json())

        return response_200

    if response.status_code == 400:

        def _parse_response_400(data: object) -> ApiCommentError | ApiRequestErrorResponse:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_400_type_0 = ApiCommentError.from_dict(data)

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
        response_403 = ApiCommentError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ApiCommentError.from_dict(response.json())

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
    ApiCommentError
    | ApiCommentError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteComments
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
    page: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    sort: ListNoteCommentsSort | Unset = ListNoteCommentsSort.ASC,
    thread_id: UUID | Unset = UNSET,
    comment_status: ApiCommentStatus | Unset = UNSET,
    thread_status: ApiCommentStatus | Unset = UNSET,
    is_thread_head: bool | Unset = UNSET,
) -> Response[
    ApiCommentError
    | ApiCommentError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteComments
]:
    """List comments and replies visible on a note.

    Args:
        note_id (str):
        page (int | Unset):
        limit (int | Unset):
        sort (ListNoteCommentsSort | Unset):  Default: ListNoteCommentsSort.ASC.
        thread_id (UUID | Unset):
        comment_status (ApiCommentStatus | Unset):
        thread_status (ApiCommentStatus | Unset):
        is_thread_head (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiCommentError | ApiCommentError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteComments]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        page=page,
        limit=limit,
        sort=sort,
        thread_id=thread_id,
        comment_status=comment_status,
        thread_status=thread_status,
        is_thread_head=is_thread_head,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    note_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    sort: ListNoteCommentsSort | Unset = ListNoteCommentsSort.ASC,
    thread_id: UUID | Unset = UNSET,
    comment_status: ApiCommentStatus | Unset = UNSET,
    thread_status: ApiCommentStatus | Unset = UNSET,
    is_thread_head: bool | Unset = UNSET,
) -> (
    ApiCommentError
    | ApiCommentError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteComments
    | None
):
    """List comments and replies visible on a note.

    Args:
        note_id (str):
        page (int | Unset):
        limit (int | Unset):
        sort (ListNoteCommentsSort | Unset):  Default: ListNoteCommentsSort.ASC.
        thread_id (UUID | Unset):
        comment_status (ApiCommentStatus | Unset):
        thread_status (ApiCommentStatus | Unset):
        is_thread_head (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiCommentError | ApiCommentError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteComments
    """

    return sync_detailed(
        note_id=note_id,
        client=client,
        page=page,
        limit=limit,
        sort=sort,
        thread_id=thread_id,
        comment_status=comment_status,
        thread_status=thread_status,
        is_thread_head=is_thread_head,
    ).parsed


async def asyncio_detailed(
    note_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    sort: ListNoteCommentsSort | Unset = ListNoteCommentsSort.ASC,
    thread_id: UUID | Unset = UNSET,
    comment_status: ApiCommentStatus | Unset = UNSET,
    thread_status: ApiCommentStatus | Unset = UNSET,
    is_thread_head: bool | Unset = UNSET,
) -> Response[
    ApiCommentError
    | ApiCommentError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteComments
]:
    """List comments and replies visible on a note.

    Args:
        note_id (str):
        page (int | Unset):
        limit (int | Unset):
        sort (ListNoteCommentsSort | Unset):  Default: ListNoteCommentsSort.ASC.
        thread_id (UUID | Unset):
        comment_status (ApiCommentStatus | Unset):
        thread_status (ApiCommentStatus | Unset):
        is_thread_head (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiCommentError | ApiCommentError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteComments]
    """

    kwargs = _get_kwargs(
        note_id=note_id,
        page=page,
        limit=limit,
        sort=sort,
        thread_id=thread_id,
        comment_status=comment_status,
        thread_status=thread_status,
        is_thread_head=is_thread_head,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    note_id: str,
    *,
    client: AuthenticatedClient,
    page: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    sort: ListNoteCommentsSort | Unset = ListNoteCommentsSort.ASC,
    thread_id: UUID | Unset = UNSET,
    comment_status: ApiCommentStatus | Unset = UNSET,
    thread_status: ApiCommentStatus | Unset = UNSET,
    is_thread_head: bool | Unset = UNSET,
) -> (
    ApiCommentError
    | ApiCommentError
    | ApiRequestErrorResponse
    | ApiErrorResponse
    | ApiErrorResponse
    | ApiQuotaErrorResponse
    | ApiErrorResponse
    | ApiRequestErrorResponse
    | GetNoteComments
    | None
):
    """List comments and replies visible on a note.

    Args:
        note_id (str):
        page (int | Unset):
        limit (int | Unset):
        sort (ListNoteCommentsSort | Unset):  Default: ListNoteCommentsSort.ASC.
        thread_id (UUID | Unset):
        comment_status (ApiCommentStatus | Unset):
        thread_status (ApiCommentStatus | Unset):
        is_thread_head (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiCommentError | ApiCommentError | ApiRequestErrorResponse | ApiErrorResponse | ApiErrorResponse | ApiQuotaErrorResponse | ApiErrorResponse | ApiRequestErrorResponse | GetNoteComments
    """

    return (
        await asyncio_detailed(
            note_id=note_id,
            client=client,
            page=page,
            limit=limit,
            sort=sort,
            thread_id=thread_id,
            comment_status=comment_status,
            thread_status=thread_status,
            is_thread_head=is_thread_head,
        )
    ).parsed
