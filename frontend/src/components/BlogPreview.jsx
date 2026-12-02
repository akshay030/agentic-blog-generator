import ReactMarkdown from "react-markdown";
import {
  CheckCircle2,
  Copy,
  ExternalLink,
  Plus,
  Link2,
} from "lucide-react";

export default function BlogPreview({ blog, onNewBlog }) {
  if (!blog) return null;

  async function handleCopy() {
    if (navigator.clipboard) {
      await navigator.clipboard.writeText(blog.content);
    }
  }

  return (
    <section className="mt-10 overflow-hidden rounded-2xl border border-white/10 bg-[#12121c">
      {/* Header */}
      <div className="flex flex-wrap items-center justify-between gap-4 border-b border-white/10 px-5 py-4">
        <div className="flex items-center gap-2 text-sm font-medium text-emerald-400">
          <CheckCircle2 size={20} />
          Blog generated and saved successfully!
        </div>

        <div className="flex flex-wrap gap-2">
          <button
            onClick={handleCopy}
            className="flex items-center gap-2 rounded-lg border border-white/10 px-3 py-2 text-sm text-gray-300 hover:bg-white/5"
          >
            <Copy size={16} />
            Copy
          </button>

          <button
            onClick={onNewBlog}
            className="flex items-center gap-2 rounded-lg bg-purple-600 px-3 py-2 text-sm font-medium hover:bg-purple-500"
          >
            <Plus size={16} />
            New Blog
          </button>
        </div>
      </div>

      {/* Content */}
      <div className="grid grid-cols-1 xl:grid-cols-[1fr_380px]">
        <article className="min-w-0 p-6 md:p-8">
          <div className="prose prose-invert max-w-none prose-headings:text-white prose-p:text-gray-300 prose-li:text-gray-300 prose-a:text-purple-400">
            <ReactMarkdown>{blog.content}</ReactMarkdown>
          </div>
        </article>

        {/* Citations */}
        <aside className="border-t border-white/10 bg-white/[0.02] p-5 xl:border-l xl:border-t-0">
          <div className="mb-5 flex items-center gap-2">
            <Link2 size={20} className="text-purple-400" />
            <h3 className="font-semibold">
              Citations ({blog.citations?.length || 0})
            </h3>
          </div>

          <div className="space-y-3">
            {blog.citations?.map((citation, index) => (
              <div
                key={index}
                className="rounded-xl border border-white/10 bg-[#191925] p-4"
              >
                <h4 className="text-sm font-semibold text-gray-100">
                  {citation.title}
                </h4>

                {citation.source && (
                  <p className="mt-1 text-xs text-gray-400">
                    {citation.source}
                  </p>
                )}

                <a
                  href={citation.url}
                  target="_blank"
                  rel="noreferrer"
                  className="mt-3 flex items-center gap-1 break-all text-xs text-purple-400 hover:text-purple-300"
                >
                  Open source
                  <ExternalLink size={13} />
                </a>
              </div>
            ))}
          </div>
        </aside>
      </div>
    </section>
  );
}