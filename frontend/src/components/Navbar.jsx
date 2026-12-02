import { Sparkles, LogOut } from "lucide-react";
import { FaGithub } from "react-icons/fa";
import { useAuth } from "../context/useAuth";
import { useNavigate } from "react-router-dom";

export default function Navbar() {
  const { logout } = useAuth();
  const navigate = useNavigate();

  function handleLogout() {
    logout();
    navigate("/login");
  }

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
        <button
          onClick={() => window.scrollTo({ top: 0, behavior: "smooth" })}
          className="rounded-xl bg-purple-600 px-5 py-2.5 text-sm font-medium text-white transition hover:bg-purple-500"
        >
          Generate
        </button>

        <button
          onClick={() => document.querySelector("aside")?.scrollIntoView({ behavior: "smooth" })}
          className="text-sm text-gray-400 transition hover:text-white"
        >
          My Blogs
        </button>

        {/* GitHub */}
        <a
          href="https://github.com/akshay030/agentic-blog-generator"
          target="_blank"
          rel="noreferrer"
          className="text-gray-400 transition hover:text-white"
        >
          <FaGithub size={22} />
        </a>

        {/* Logout */}
        <button
          onClick={handleLogout}
          title="Logout"
          className="flex items-center gap-2 rounded-xl border border-white/10 px-4 py-2.5 text-sm text-gray-400 transition hover:border-red-500/30 hover:bg-red-500/10 hover:text-red-400"
        >
          <LogOut size={17} />
          <span>Logout</span>
        </button>
      </div>
    </nav>
  );
}