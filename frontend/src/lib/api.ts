import type { RoadmapResponse, Student, StudentProfile } from "../types";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

async function request<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...options?.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => ({ detail: "Request failed" }));
    throw new Error(errorBody.detail ?? "Request failed");
  }

  return response.json() as Promise<T>;
}

export function listStudents(): Promise<Student[]> {
  return request<Student[]>("/students");
}

export function generateRoadmap(profile: StudentProfile): Promise<RoadmapResponse> {
  return request<RoadmapResponse>("/generate-roadmap", {
    method: "POST",
    body: JSON.stringify({ profile }),
  });
}

export function getRoadmap(id: number): Promise<RoadmapResponse> {
  return request<RoadmapResponse>(`/roadmap/${id}`);
}
