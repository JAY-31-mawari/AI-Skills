export class ApiError extends Error {
  constructor(readonly status: number, readonly code: string, message: string) {
    super(message);
    this.name = "ApiError";
  }
}

interface RequestOptions extends RequestInit {
  timeoutMs?: number;
  idempotencyKey?: string;
}

export async function apiRequest<T>(url: string, parse: (body: unknown) => T, options: RequestOptions = {}): Promise<T> {
  const { timeoutMs = 10_000, idempotencyKey, signal, headers, ...init } = options;
  const merged = new Headers(headers);
  if (init.body && !merged.has("content-type")) merged.set("content-type", "application/json");
  if (idempotencyKey) merged.set("idempotency-key", idempotencyKey);

  const timeout = AbortSignal.timeout(timeoutMs);
  const response = await fetch(url, {
    credentials: "same-origin",
    ...init,
    headers: merged,
    signal: signal ? AbortSignal.any([signal, timeout]) : timeout,
  });

  const body: unknown = response.status === 204 ? undefined : await response.json().catch(() => undefined);
  if (!response.ok) {
    const error = body as { code?: string; message?: string } | undefined;
    throw new ApiError(response.status, error?.code ?? "UNKNOWN", error?.message ?? "Request failed");
  }
  return parse(body);
}
