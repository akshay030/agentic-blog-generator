const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function generateBlog(topic) {
  const response = await fetch(`${API_URL}/blogs/generate`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ topic }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Failed to generate blog");
  }

  return response.json();
}

export async function getBlogs() {
  const response = await fetch(`${API_URL}/blogs`);

  if (!response.ok) {
    throw new Error("Failed to fetch blogs");
  }

  return response.json();
}