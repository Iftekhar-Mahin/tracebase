export default function Dashboard() {
  return (
    <div className="space-y-6 max-w-6xl mx-auto">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight text-zinc-100">Tracebase Dashboard</h1>
          <p className="text-sm text-zinc-400 mt-1">
            Repository intelligence and memory engine for your current project.
          </p>
        </div>
        
        {/* Semantic Search Bar */}
        <div className="relative w-96">
          <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
            <svg className="w-4 h-4 text-zinc-500" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" /></svg>
          </div>
          <input
            type="text"
            className="w-full pl-9 pr-4 py-2 bg-zinc-900 border border-zinc-800 rounded-lg text-sm text-zinc-100 placeholder-zinc-500 focus:outline-none focus:ring-2 focus:ring-emerald-500/50 focus:border-emerald-500/50 transition-all"
            placeholder="Ask anything (e.g., 'Where is authentication?')"
          />
        </div>
      </div>

      {/* Metrics Row */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        {[
          { label: "Total Commits", value: "1", trend: "+1 this week" },
          { label: "Files Tracked", value: "35", trend: "+35 new files" },
          { label: "Contributors", value: "1", trend: "Active now" },
          { label: "Instability Score", value: "Low", trend: "Healthy architecture" },
        ].map((metric, i) => (
          <div key={i} className="p-4 rounded-lg bg-zinc-900 border border-zinc-800 shadow-sm relative overflow-hidden group">
            <div className="absolute inset-0 bg-gradient-to-br from-emerald-500/5 to-transparent opacity-0 group-hover:opacity-100 transition-opacity" />
            <div className="text-sm font-medium text-zinc-400 mb-1">{metric.label}</div>
            <div className="text-2xl font-semibold text-zinc-100">{metric.value}</div>
            <div className="text-xs text-zinc-500 mt-1">{metric.trend}</div>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {/* Hotspots Section */}
        <div className="md:col-span-1 space-y-4">
          <div className="p-4 rounded-lg bg-zinc-900 border border-zinc-800 shadow-sm">
            <h2 className="text-sm font-semibold text-zinc-100 mb-4 flex items-center gap-2">
              <div className="w-2 h-2 rounded-full bg-red-500 animate-pulse" />
              File Hotspots
            </h2>
            <div className="space-y-3">
              {[
                { file: "README.md", score: 1.0, changes: 1 },
                { file: "backend/models.py", score: 1.0, changes: 1 },
                { file: "backend/api/dashboard.py", score: 1.0, changes: 1 },
                { file: "frontend/app/page.tsx", score: 1.0, changes: 1 },
              ].map((hotspot, i) => (
                <div key={i} className="flex items-center justify-between group cursor-pointer">
                  <div className="flex items-center gap-2 overflow-hidden">
                    <svg className="w-4 h-4 text-zinc-500 flex-shrink-0" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 21h10a2 2 0 002-2V9.414a1 1 0 00-.293-.707l-5.414-5.414A1 1 0 0012.586 3H7a2 2 0 00-2 2v14a2 2 0 002 2z" /></svg>
                    <span className="text-sm text-zinc-300 truncate group-hover:text-emerald-400 transition-colors">{hotspot.file}</span>
                  </div>
                  <div className="text-xs text-zinc-500 font-medium">{hotspot.score}</div>
                </div>
              ))}
            </div>
            <button className="w-full mt-4 py-2 text-xs font-medium text-zinc-400 hover:text-zinc-100 bg-zinc-950 rounded border border-zinc-800 hover:border-zinc-700 transition-all">
              View All Hotspots
            </button>
          </div>

          <div className="p-4 rounded-lg bg-zinc-900 border border-zinc-800 shadow-sm">
            <h2 className="text-sm font-semibold text-zinc-100 mb-2">Memory Notes</h2>
            <p className="text-xs text-zinc-400 mb-4">You have no active architectural notes on this repository.</p>
            <button className="w-full py-2 text-xs font-medium text-emerald-400 bg-emerald-500/10 rounded border border-emerald-500/20 hover:bg-emerald-500/20 transition-all">
              + Add Note
            </button>
          </div>
        </div>

        {/* Recent Commits Feed */}
        <div className="md:col-span-2 p-4 rounded-lg bg-zinc-900 border border-zinc-800 shadow-sm">
          <h2 className="text-sm font-semibold text-zinc-100 mb-4 flex items-center gap-2">
            <svg className="w-4 h-4 text-emerald-500" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
            Recent Activity
          </h2>
          <div className="space-y-4">
            {/* Example Commit */}
            <div className="flex gap-4 relative">
              <div className="absolute left-[11px] top-6 bottom-[-20px] w-px bg-zinc-800" />
              <div className="w-6 h-6 mt-1 rounded-full bg-zinc-800 border-2 border-zinc-900 flex items-center justify-center flex-shrink-0 z-10">
                <div className="w-2 h-2 rounded-full bg-emerald-500" />
              </div>
              <div className="flex-1 bg-zinc-950/50 p-3 rounded border border-zinc-800 hover:border-zinc-700 transition-colors">
                <div className="flex justify-between items-start mb-1">
                  <div className="text-sm font-medium text-zinc-200">Initial commit for tracebase</div>
                  <div className="text-xs text-zinc-500">Just now</div>
                </div>
                <div className="text-xs text-zinc-400 mb-2">
                  Initialized standard folder structure, backend APIs, frontend framework, and docker-compose.
                </div>
                <div className="flex items-center gap-3">
                  <span className="flex items-center gap-1 text-xs text-zinc-500">
                    <div className="w-4 h-4 rounded-full bg-zinc-800 flex items-center justify-center text-[8px] text-zinc-300">D</div>
                    Developer
                  </span>
                  <span className="text-xs font-mono text-zinc-500">e1711b9</span>
                  <span className="text-xs text-zinc-500">35 files</span>
                </div>
              </div>
            </div>
            
            {/* Project Created */}
            <div className="flex gap-4 relative">
              <div className="w-6 h-6 mt-1 rounded-full bg-zinc-800 border-2 border-zinc-900 flex items-center justify-center flex-shrink-0 z-10">
                <svg className="w-3 h-3 text-zinc-400" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z" /></svg>
              </div>
              <div className="flex-1 py-1.5">
                <div className="text-sm text-zinc-400">
                  <span className="font-medium text-zinc-300">Project Initialized</span> • Tracebase repository connected
                </div>
              </div>
            </div>

          </div>
        </div>
      </div>
    </div>
  );
}
