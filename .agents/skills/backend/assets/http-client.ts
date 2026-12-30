const IDEMPOTENT = new Set(["GET", "HEAD", "PUT", "DELETE", "OPTIONS"]);

interface OutboundOptions extends Omit<RequestInit, "signal"> {
  timeoutMs?: number;
  retries?: number;
}

const backoff = (attempt: number) =>
  // timer-reason: jittered delay between retry attempts
  new Promise<void>((resolve) => setTimeout(resolve, Math.random() * 200 * 2 ** attempt));

export async function outboundFetch(url: string, options: OutboundOptions = {}): Promise<Response> {
  const { timeoutMs = 5_000, retries = 2, ...init } = options;
  const attempts = IDEMPOTENT.has((init.method ?? "GET").toUpperCase()) ? retries : 0;

  for (let attempt = 0; ; attempt++) {
    try {
      const response = await fetch(url, { ...init, signal: AbortSignal.timeout(timeoutMs) });
      const transient = response.status === 429 || response.status >= 500;
      if (!transient || attempt >= attempts) return response;
      await response.body?.cancel();
    } catch (error) {
      if (attempt >= attempts) throw error;
    }
    await backoff(attempt);
  }
}
