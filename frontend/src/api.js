// Thin fetch wrappers around the FastAPI backend.

async function request(path, options = {}) {
  const response = await fetch(path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    const message = data.detail || `Request failed (${response.status})`;
    throw new Error(typeof message === "string" ? message : JSON.stringify(message));
  }
  return data;
}

export function getOptions() {
  return request("/api/options");
}

export function saveConfig(patch) {
  return request("/api/config", { method: "POST", body: JSON.stringify(patch) });
}

export function runGoal(payload) {
  return request("/api/run", { method: "POST", body: JSON.stringify(payload) });
}
