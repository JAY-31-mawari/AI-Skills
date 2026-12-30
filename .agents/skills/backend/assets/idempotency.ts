export type Claim =
  | { state: "claimed" }
  | { state: "pending" }
  | { state: "done"; result: unknown }
  | { state: "mismatch" };

export interface IdempotencyStore {
  claim(key: string, requestHash: string): Promise<Claim>;
  complete(key: string, result: unknown): Promise<void>;
  release(key: string): Promise<void>;
}

export class NoSideEffectError extends Error {}

export class IdempotencyConflictError extends Error {
  constructor(readonly reason: "pending" | "mismatch") {
    super(`Idempotency conflict: ${reason}`);
  }
}

export async function runOnce<T>(
  store: IdempotencyStore,
  key: string,
  requestHash: string,
  operation: () => Promise<T>,
): Promise<T> {
  const claim = await store.claim(key, requestHash);
  if (claim.state === "done") return claim.result as T;
  if (claim.state !== "claimed") throw new IdempotencyConflictError(claim.state);

  try {
    const result = await operation();
    await store.complete(key, result);
    return result;
  } catch (error) {
    if (error instanceof NoSideEffectError) await store.release(key);
    throw error;
  }
}
