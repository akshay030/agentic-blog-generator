import { useState } from "react";
import {
  CalendarDays,
  Globe,
  Pencil,
  Quote,
  Sparkles,
  ArrowRight,
} from "lucide-react";

export default function BlogGenerator({ onGenerate, isLoading }) {
  const [topic, setTopic] = useState("");

  const features = [
    { icon: CalendarDays, label: "Agentic Planning" },
    { icon: Globe, label: "Web Research" },
    { icon: Pencil, label: "Structured Writing" },
    { icon: Quote, label: "Citations" },
  ];
  
  function handleSubmit(e) {
    e.preventDefault();

    if (!topic.trim()) return;

    onGenerate(topic.trim());
  }

  return (
    <section className="mt-12">
      {/* Topic Input */}
      <form
        onSubmit={handleSubmit}
        className="rounded-2xl border border-purple-500/20 bg-[#12121c] p-4 shadow-[0_0_40px_rgba(139,92,246,0.05)]"
      >
        <div className="flex flex-col gap-3 sm:flex-row">
          <div className="flex flex-1 items-center gap-3 rounded-xl border border-white/10 bg-[#1b1b29] px-5 py-4">
            <Sparkles className="shrink-0 text-purple-400" size={22} />

            <input
              type="text"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              placeholder="Write a blog on Python..."
              disabled={isLoading}
              className="w-full bg-transparent text-white outline-none placeholder:text-gray-500 disabled:opacity-50"
            />
          </div>

          <button
            type="submit"
            disabled={!topic.trim() || isLoading}
            className="flex items-center justify-center gap-2 rounded-xl bg-purple-600 px-6 py-4 font-medium transition hover:bg-purple-500 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {isLoading ? (
              <>
                <span className="h-5 w-5 animate-spin rounded-full border-2 border-white/30 border-t-white" />
                Generating...
              </>
            ) : (
              <>
                <Sparkles size={18} />
                Generate Blog
                <ArrowRight size={18} />
              </>
            )}
          </button>
        </div>
      </form>

      {/* Workflow Features */}
      <div className="mt-6 flex flex-wrap justify-center gap-4">
        {features.map(({ icon: Icon, label }) => (
          <div
            key={label}
            className="flex items-center gap-2 rounded-full border border-white/5 bg-[#171724] px-5 py-3 text-sm text-gray-300"
          >
            <Icon size={17} className="text-purple-400" />
            {label}
          </div>
        ))}
      </div>
    </section>
  );
}