import { Sparkles } from "lucide-react";
import { FaGithub } from "react-icons/fa";
export default function Navbar() {
  return (
    <nav className="h-18 border-b border-white/10 bg-[#11111b]/80 backdrop-blur-xl flex items-center justify-between px-6 md:px-10">
      {/* Logo */}
      <div className="flex items-center gap-3">
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-purple-500/15 text-purple-400">
          <Sparkles size={22} />
        </div>

        <h1 className="text-lg font-semibold tracking-tight text-white">
          Agentic <span className="text-purple-400">Blog Generator</span>
        </h1>
      </div>

      {/* Navigation */}
      <div className="flex items-center gap-6">
        <button className="rounded-xl bg-purple-600 px-5 py-2.5 text-sm font-medium text-white transition hover:bg-purple-500">
          Generate
        </button>

        <button className="text-sm text-gray-400 transition hover:text-white">
          My Blogs
        </button>

        <a
          href="https://github.com"
          target="_blank"
          rel="noreferrer"
          className="text-gray-400 transition hover:text-white"
        >
          <FaGithub size={22} />
        </a>
      </div>
    </nav>
  );
}
