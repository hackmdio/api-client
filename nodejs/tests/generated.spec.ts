import { http, HttpResponse } from 'msw'

import { API, CommentPermissionType, NotePermissionRole, NotePublishType, TeamVisibilityType } from '../src'
import * as generatedSdk from '../src/generated/sdk.gen'
import { client, createClient, getMe, operationRegistry } from '../src/raw'
import * as openApiDocument from '../spec/hackmd-openapi.json'
import { server } from './mock'

const HTTP_METHODS = ['get', 'post', 'put', 'patch', 'delete'] as const

/**
 * Operations exposed only through `@hackmd/api/raw`, without an `API` method.
 * Use the raw function name, for example `getNote`.
 */
const RAW_ONLY: readonly string[] = []

type OpenApiOperation = {
  operationId?: string
  responses?: Record<string, unknown>
}
type OpenApiPath = Partial<Record<typeof HTTP_METHODS[number], OpenApiOperation>>

function operationNamesFromSpec (): string[] {
  const paths = openApiDocument.paths as Record<string, OpenApiPath>
  return Object.values(paths)
    .flatMap(path => HTTP_METHODS.flatMap(method => {
      const operationId = path[method]?.operationId
      if (!operationId) return []
      return [operationId.charAt(0).toLowerCase() + operationId.slice(1)]
    }))
    .sort()
}

describe('generated raw API', () => {
  beforeAll(() => server.listen())
  afterEach(() => server.resetHandlers())
  afterAll(() => server.close())

  test('raw SDK matches every operation in the vendored spec', () => {
    const expected = operationNamesFromSpec()
    expect(expected.length).toBeGreaterThan(0)
    expect(Object.keys(generatedSdk).sort()).toEqual(expected)
  })

  test('registry covers every spec operation and generated raw function', () => {
    const operations = Object.entries(openApiDocument.paths).flatMap(([path, item]) =>
      HTTP_METHODS.flatMap(method => {
        const operation = (item as OpenApiPath)[method]
        return operation?.operationId ? [{ path, method, operation }] : []
      }),
    )
    expect(Object.keys(operationRegistry).sort()).toEqual(operations.map(({ operation }) => operation.operationId).sort())
    for (const { path, method, operation } of operations) {
      const id = operation.operationId as keyof typeof operationRegistry
      const entry = operationRegistry[id]
      expect(entry.method).toBe(method.toUpperCase())
      expect(entry.path).toBe(path)
      expect(entry.call).toBe(generatedSdk[id[0].toLowerCase() + id.slice(1) as keyof typeof generatedSdk])
    }
  })

  test('team ownerId is required but nullable in the shared spec', () => {
    const team = openApiDocument.components.schemas.Team
    expect(team.required).toContain('ownerId')
    expect(team.properties.ownerId).toEqual({ type: 'string', nullable: true })
  })

  test('keeps the existing runtime enum values', () => {
    expect(TeamVisibilityType).toEqual({ PUBLIC: 'public', PRIVATE: 'private' })
    expect(NotePublishType).toEqual({ EDIT: 'edit', VIEW: 'view', SLIDE: 'slide', BOOK: 'book' })
    expect(CommentPermissionType).toEqual({
      DISABLED: 'disabled', FORBIDDEN: 'forbidden', OWNERS: 'owners',
      SIGNED_IN_USERS: 'signed_in_users', EVERYONE: 'everyone',
    })
    expect(NotePermissionRole).toEqual({ OWNER: 'owner', SIGNED_IN: 'signed_in', GUEST: 'guest' })
  })

  test('the compatibility API covers every raw operation not marked raw-only', () => {
    const apiMethods = new Set(Object.getOwnPropertyNames(API.prototype))
    const missing = operationNamesFromSpec().filter(name => !apiMethods.has(name))
    expect(missing).toEqual([...RAW_ONLY].sort())
  })

  test('detail GETs have only the documented 200 success response', () => {
    const paths = openApiDocument.paths as Record<string, OpenApiPath>
    for (const path of [
      '/notes/{noteId}',
      '/teams/{teampath}/notes/{noteId}',
      '/folders/{folderId}',
      '/teams/{teampath}/folders/{folderId}',
    ]) {
      const responses = paths[path]?.get?.responses ?? {}
      const successStatuses = Object.keys(responses).filter(status => /^2\d\d$/.test(status))
      expect(successStatuses).toEqual(['200'])
    }
  })

  test('note detail GETs document a bodyless 304 and ETag headers', () => {
    const paths = openApiDocument.paths as Record<string, OpenApiPath>
    for (const path of ['/notes/{noteId}', '/teams/{teampath}/notes/{noteId}']) {
      const responses = paths[path]?.get?.responses as Record<string, {
        content?: unknown
        headers?: Record<string, unknown>
      }>
      expect(responses['200'].headers).toHaveProperty('ETag')
      expect(responses['304'].headers).toHaveProperty('ETag')
      expect(responses['304']).not.toHaveProperty('content')
    }
  })

  test('raw operations default to the public API without an explicit client', async () => {
    expect(client.buildUrl({ url: '/me' })).toBe('https://api.hackmd.io/v1/me')
    let authorization: string | null = null
    server.use(http.get('https://api.hackmd.io/v1/me', ({ request }) => {
      authorization = request.headers.get('authorization')
      return HttpResponse.json({ id: 'user-id' })
    }))

    const response = await getMe({ auth: 'test-token', throwOnError: true })

    expect(response.status).toBe(200)
    expect(response.data).toEqual({ id: 'user-id' })
    expect(authorization).toBe('Bearer test-token')
  })

  test('supports an authenticated custom Axios client', async () => {
    let authorization: string | null = null
    server.use(
      http.get('https://custom.hackmd.test/custom/v1/me', ({ request }) => {
        authorization = request.headers.get('authorization')
        return HttpResponse.json({ id: 'user-id', name: 'Test User' })
      }),
    )
    const client = createClient({
      auth: 'test-token',
      baseURL: 'https://custom.hackmd.test/custom/v1',
    })

    const response = await getMe({ client, throwOnError: true })

    expect(authorization).toBe('Bearer test-token')
    expect(response.status).toBe(200)
    expect(response.data).toMatchObject({ id: 'user-id', name: 'Test User' })
  })
})
