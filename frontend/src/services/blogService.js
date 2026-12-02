import { apiRequest } from "./api";

export async function generateBlog(topic) {
  return apiRequest("/blogs/generate", {
    method: "POST",
    body: JSON.stringify({ topic }),
  });
}

export async function getBlogs() {
  return apiRequest("/blogs");
}