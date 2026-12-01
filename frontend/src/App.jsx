import { useEffect, useState } from "react";
import { Routes, Route, Navigate } from "react-router-dom";

import BlogGenerator from "./components/BlogGenerator";
import BlogPreview from "./components/BlogPreview";
import Navbar from "./components/Navbar";
import Sidebar from "./components/Sidebar";
import Login from "./pages/Login";
import Register from "./pages/Register";
import { generateBlog, getBlogs } from "./services/blogService";
import ProtectedRoute from "./components/ProtectedRoute";
import { useAuth } from "./context/AuthContext";

function BlogApp() {
  const [isLoading, setIsLoading] = useState(false);
  const [generatedBlog, setGeneratedBlog] = useState(null);
  const [error, setError] = useState(null);

  const [blogs, setBlogs] = useState([]);
  const [blogsLoading, setBlogsLoading] = useState(true);

  // Fetch blogs when the app loads
  useEffect(() => {
    async function fetchBlogs() {
      try {
        const data = await getBlogs();
        setBlogs(data);
      } catch (err) {
        console.error("Failed to fetch blogs:", err);
      } finally {
        setBlogsLoading(false);
      }
    }

    fetchBlogs();
  }, []);

  // Generate blog
  async function handleGenerate(topic) {
    try {
      setIsLoading(true);
      setError(null);
      setGeneratedBlog(null);

      const blog = await generateBlog(topic);

      setGeneratedBlog(blog);

      // Refresh sidebar
      const updatedBlogs = await getBlogs();
      setBlogs(updatedBlogs);
    } catch (err) {
      setError(err.message);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-[#0c0c14] text-white">
      <Navbar />

      <div className="flex">
        <Sidebar
          blogs={blogs}
          isLoading={blogsLoading}
          onNewBlog={() => setGeneratedBlog(null)}
          onSelectBlog={(blog) => setGeneratedBlog(blog)}
        />

        <main className="min-w-0 flex-1 p-6 md:p-10">
          <div className="mx-auto max-w-6xl">
            <div className="text-center">
              <h2 className="text-3xl font-bold tracking-tight md:text-4xl">
                Generate Research-Backed Blogs with{" "}
                <span className="bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">
                  AI Agents
                </span>
              </h2>

              <p className="mt-4 text-gray-400">
                Plan, research, write, and cite automatically using an agentic
                workflow.
              </p>
            </div>
          </div>

          <BlogGenerator
            onGenerate={handleGenerate}
            isLoading={isLoading}
          />

          {error && (
            <p className="mt-6 text-center text-red-400">
              {error}
            </p>
          )}

          {generatedBlog && (
            <BlogPreview
              blog={generatedBlog}
              onNewBlog={() => setGeneratedBlog(null)}
            />
          )}
        </main>
      </div>
    </div>
  );
}




function App() {
  const { isAuthenticated } = useAuth();

  return (
    <Routes>
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <BlogApp />
          </ProtectedRoute>
        }
      />

      <Route
        path="/login"
        element={
          isAuthenticated ? <Navigate to="/" replace /> : <Login />
        }
      />

      <Route
        path="/register"
        element={
          isAuthenticated ? <Navigate to="/" replace /> : <Register />
        }
      />

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export default App;