import { HackMDError, HttpResponseError, InternalServerError, MissingRequiredArgument, TooManyRequestsError } from '@hackmd/api'

/** Type-only consumer contract: no requests are sent. */
export function errorDetails (error: unknown): [number, number | undefined] | string | undefined {
  if (error instanceof TooManyRequestsError) {
    return [error.userRemaining, error.resetAfter]
  }
  if (error instanceof HttpResponseError) {
    return error.statusText
  }
  if (error instanceof MissingRequiredArgument || error instanceof InternalServerError || error instanceof HackMDError) {
    return error.message
  }
}
