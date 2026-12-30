/**
 * Base class shared by all 30 gigstack API v2 resource modules.
 */

import type { HttpTransport, QueryParams } from "../http.js";

export abstract class Resource {
  protected readonly transport: HttpTransport;

  constructor(transport: HttpTransport) {
    this.transport = transport;
  }
}

/**
 * Split a combined params object into URL query params and request body fields
 * for endpoints that accept both query parameters and a request body.
 */
export function splitQueryAndBody(
  params: Record<string, unknown> | undefined,
  queryKeys: readonly string[],
  bodyKeys: readonly string[],
): { query: QueryParams; body: Record<string, unknown> | undefined } {
  if (!params) {
    return { query: {}, body: undefined };
  }
  const querySet = new Set(queryKeys);
  const bodySet = new Set(bodyKeys);
  const query: QueryParams = {};
  const body: Record<string, unknown> = {};
  let hasBodyEntries = false;

  for (const [key, value] of Object.entries(params)) {
    if (value === undefined) continue;
    const isQuery = querySet.has(key);
    const isBody = bodySet.has(key);
    if (isQuery) {
      query[key] = value as QueryParams[string];
      if (isBody) {
        body[key] = value;
        hasBodyEntries = true;
      }
    } else {
      body[key] = value;
      hasBodyEntries = true;
    }
  }

  return {
    query,
    body: hasBodyEntries ? body : undefined,
  };
}
