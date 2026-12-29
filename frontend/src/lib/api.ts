export class ApiError extends Error {
  readonly status: number;
  readonly code: string;

  constructor(status: number, code: string) {
    super(code);
    this.status = status;
    this.code = code;
  }
}

// Calea primita este relativa la /api. Pentru 204 foloseste apiFetch<void>.
export async function apiFetch<T>(path: `/${string}`, init: RequestInit = {}): Promise<T> {
  const response = await fetch(`/api${path}`, {
    ...init,
    cache: "no-store",
    credentials: "same-origin",
  });

  if (!response.ok) {
    const error = await response.json().catch(() => null);
    const code = typeof error?.code === "string" ? error.code : "HTTP_ERROR";
    throw new ApiError(response.status, code);
  }

  if (response.status === 204) return undefined as T;
  return response.json();
}
