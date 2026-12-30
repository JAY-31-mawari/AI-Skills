import type { UseQueryResult } from "@tanstack/react-query";
import type { ReactNode } from "react";
import "./query-view.css";

interface QueryViewProps<T> {
  query: UseQueryResult<T>;
  skeleton: ReactNode;
  empty: ReactNode;
  isEmpty: (data: T) => boolean;
  children: (data: T) => ReactNode;
}

export function QueryView<T>({ query, skeleton, empty, isEmpty, children }: QueryViewProps<T>) {
  const { data, isLoading, isError, isFetching, fetchStatus, refetch } = query;

  if (data === undefined) {
    if (isError) {
      return (
        <div role="alert">
          <p>This could not be loaded.</p>
          <button type="button" onClick={() => void refetch()} disabled={isFetching}>Try again</button>
        </div>
      );
    }
    if (fetchStatus === "paused") return <p role="status">You are offline. This will load when you reconnect.</p>;
    return isLoading ? <div className="query-loading" aria-busy="true" aria-label="Loading">{skeleton}</div> : null;
  }

  return (
    <div aria-busy={isFetching}>
      {isFetching && <div className="query-refreshing" />}
      {isError && <p role="status">Showing saved data. The latest update failed.</p>}
      {isEmpty(data) ? empty : children(data)}
    </div>
  );
}
