import React, { useState, useEffect } from 'react';
import { analysisAPI } from '../services/api';
import { useAuth } from '../hooks/useAuth';
import {
  FolderGit2,
  Sparkles,
  Layers,
  CheckCircle2,
  Clock,
  ArrowRight,
  Code2,
  ExternalLink,
  Laptop
} from 'lucide-react';

export default function ProjectRecommendations() {
  const { profile } = useAuth();
  const [projects, setProjects] = useState([]);
  const [loading, setLoading] = useState(true);
  const [difficultyFilter, setDifficultyFilter] = useState('all');

  useEffect(() => {
    fetchProjects();
  }, []);

  const fetchProjects = async () => {
    setLoading(true);
    try {
      const res = await analysisAPI.getProjects();
      setProjects(res.data.projects || []);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const filteredProjects = projects.filter(
    p => difficultyFilter === 'all' || p.difficulty.toLowerCase() === difficultyFilter.toLowerCase()
  );

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-20 text-center">
        <div className="w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin mx-auto mb-4" />
        <p className="text-slate-300 font-medium">Matching Practical Projects to Your Competencies...</p>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-8">
        <div>
          <div className="flex items-center space-x-2">
            <h1 className="text-3xl font-extrabold text-white flex items-center space-x-3">
              <FolderGit2 className="w-8 h-8 text-indigo-400" />
              <span>Recommended Portfolio Projects</span>
            </h1>
            <span className="px-2.5 py-0.5 rounded-full text-xs font-bold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
              Hands-On
            </span>
          </div>
          <p className="text-sm text-slate-400 mt-1">
            Build recruiter-ready evidence by completing end-to-end applications calibrated to your skill tier.
          </p>
        </div>

        {/* Difficulty Filter */}
        <div className="flex space-x-1.5 p-1 bg-white/[0.03] rounded-xl border border-white/10 self-start md:self-auto">
          {['all', 'beginner', 'intermediate', 'advanced'].map((lvl) => (
            <button
              key={lvl}
              onClick={() => setDifficultyFilter(lvl)}
              className={`px-3 py-1.5 rounded-lg text-xs font-semibold capitalize transition-all ${
                difficultyFilter === lvl
                  ? 'bg-indigo-600 text-white shadow-sm'
                  : 'text-slate-400 hover:text-white'
              }`}
            >
              {lvl}
            </button>
          ))}
        </div>
      </div>

      {/* Projects Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredProjects.map((proj, idx) => (
          <div
            key={idx}
            className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] border border-white/10 hover:border-indigo-500/40 backdrop-blur-xl transition-all duration-200 flex flex-col justify-between group"
          >
            <div>
              {/* Card Meta */}
              <div className="flex justify-between items-start mb-4">
                <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold uppercase tracking-wider ${
                  proj.difficulty === 'Beginner'
                    ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20'
                    : proj.difficulty === 'Intermediate'
                    ? 'bg-amber-500/10 text-amber-400 border border-amber-500/20'
                    : 'bg-rose-500/10 text-rose-400 border border-rose-500/20'
                }`}>
                  {proj.difficulty}
                </span>

                <span className="inline-flex items-center space-x-1 text-xs text-slate-400">
                  <Clock className="w-3.5 h-3.5 text-indigo-400" />
                  <span>{proj.duration}</span>
                </span>
              </div>

              <h3 className="text-xl font-bold text-white mb-2 group-hover:text-indigo-300 transition-colors">
                {proj.title}
              </h3>
              <p className="text-xs text-slate-300 leading-relaxed mb-5">
                {proj.description}
              </p>

              {/* Required Tech Stack */}
              <div className="mb-4">
                <p className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-2 flex items-center space-x-1">
                  <Code2 className="w-3.5 h-3.5 text-indigo-400" />
                  <span>Tech Stack:</span>
                </p>
                <div className="flex flex-wrap gap-1.5">
                  {proj.technologies?.map((t, i) => (
                    <span key={i} className="text-xs px-2.5 py-0.5 rounded-md bg-black/40 border border-white/5 text-slate-200 font-mono">
                      {t}
                    </span>
                  ))}
                </div>
              </div>

              {/* Skills Developed */}
              <div className="mb-4">
                <p className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider mb-2 flex items-center space-x-1">
                  <Sparkles className="w-3.5 h-3.5 text-purple-400" />
                  <span>Competencies Gained:</span>
                </p>
                <div className="flex flex-wrap gap-1.5">
                  {proj.skills_developed?.map((s, i) => (
                    <span key={i} className="text-[11px] px-2 py-0.5 rounded bg-indigo-500/10 text-indigo-300 border border-indigo-500/20">
                      {s}
                    </span>
                  ))}
                </div>
              </div>

              {/* Expected Outcome */}
              <div className="p-3 bg-white/[0.02] border border-white/5 rounded-xl mb-6">
                <p className="text-[11px] text-slate-300">
                  <strong className="text-emerald-400">Expected Outcome:</strong> {proj.outcome}
                </p>
              </div>
            </div>

            {/* Action Button */}
            <a
              href="/roadmap"
              className="w-full py-2.5 rounded-xl text-xs font-bold text-indigo-300 bg-indigo-600/10 hover:bg-indigo-600 hover:text-white border border-indigo-500/30 flex items-center justify-center space-x-1.5 transition-all"
            >
              <Laptop className="w-4 h-4" />
              <span>Add to My Roadmap</span>
            </a>
          </div>
        ))}
      </div>
    </div>
  );
}
