import * as publicAPI from '../src'
import * as errors from '../src/error'
import { http, HttpResponse } from 'msw'
import { server } from './mock'

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }))
afterEach(() => server.resetHandlers())
afterAll(() => server.close())

test.each(Object.keys(errors) as Array<keyof typeof errors>)(
  'exports %s from the public entry without changing its identity',
  name => {
    expect(Reflect.get(publicAPI, name)).toBe(errors[name])
  }
)

test('public error classes match errors thrown by the client', async () => {
  const client = new publicAPI.API('synthetic-token', undefined, {
    wrapResponseErrors: true,
    retryConfig: undefined,
  })
  const makeHandler = (status: number) => http.get('https://api.hackmd.io/v1/me', () =>
    HttpResponse.json({}, { status, headers: {
      'x-ratelimit-userlimit': '100',
      'x-ratelimit-userremaining': '0',
      'x-ratelimit-userreset': '12345',
    } }))
  expect(() => new publicAPI.API('')).toThrow(Reflect.get(publicAPI, 'MissingRequiredArgument'))
  server.use(makeHandler(429))
  await expect(client.getMe()).rejects.toBeInstanceOf(Reflect.get(publicAPI, 'TooManyRequestsError'))
  await expect(client.getMe()).rejects.toMatchObject({ code: 429, userLimit: 100, userRemaining: 0, resetAfter: 12345 })
  server.use(makeHandler(500))
  await expect(client.getMe()).rejects.toBeInstanceOf(Reflect.get(publicAPI, 'InternalServerError'))
  server.use(makeHandler(404))
  await expect(client.getMe()).rejects.toBeInstanceOf(Reflect.get(publicAPI, 'HttpResponseError'))
})
