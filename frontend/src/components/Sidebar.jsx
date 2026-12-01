import { FileText, Plus, Clock } from "lucide-react";

export default function Sidebar({ blogs, isLoading, onNewBlog, onSelectBlog }) {
  return (
    <aside className="hidden w-72 shrink-0 border-r border-white/10 p-6 lg:block">
      <div className="mb-5 flex items-center justify-between">
        <h2 className="text-lg font-semibold">Recent Blogs</h2>

        <button
          onClick={onNewBlog}
          className="rounded-lg p-2 text-gray-400 transition hover:bg-purple-500/10 hover:text-purple-400"
          title="New Blog"
        >
          <Plus size={18} />
        </button>
      </div>

      {isLoading ? (
        <p className="text-sm text-gray-500">Loading blogs...</p>
      ) : blogs.length === 0 ? (
        <div className="rounded-xl border border-white/5 bg-white/[0.03] p-4">
          <FileText className="mb-3 text-gray-500" size={20} />
          <p className="text-sm text-gray-400">No blogs generated yet.</p>
        </div>
      ) : (
        <div className="space-y-3">
          {blogs.map((blog) => (
            <button
              key={blog.id}
              onClick={() => onSelectBlog(blog)}
              className="w-full rounded-xl border border-white/5 bg-white/[0.03] p-4 text-left transition hover:border-purple-500/30 hover:bg-purple-500/5"
            >
              <p className="line-clamp-2 text-sm font-medium text-gray-200">
                {blog.topic}
              </p>

              <div className="mt-2 flex items-center gap-2 text-xs text-gray-500">
                <Clock size={12} />
                {new Date(blog.created_at).toLocaleDateString()}
              </div>
            </button>
          ))}
        </div>
      )}
    </aside>
  );
}