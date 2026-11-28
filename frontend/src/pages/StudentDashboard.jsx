import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { dashboardAPI, roadmapAPI } from '../services/api';
import { useAuth } from '../hooks/useAuth';
import {
  LayoutDashboard,
  Sparkles,
  TrendingUp,
  Target,
  BrainCircuit,
  BarChart3,
  Map,
  CheckCircle2,
  Circle,
  Briefcase,
  FolderGit2,
  ArrowRight,
  Clock,
  Award,
  Layers,
  ChevronRight,
  Zap
} from 'lucide-react';

export default function StudentDashboard() {
  const { user } = useAuth();
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    setLoading(true);
    try {
      const res = await dashboardAPI.getStats();
      setData(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleToggleTask = async (taskId, currentStatus) => {
    try {
      await roadmapAPI.updateTask(taskId, { is_completed: !currentStatus });
      fetchStats();
    } catch (err) {
      console.error(err);
    }
  };

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-20 text-center">
        <div className="w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin mx-auto mb-4" />
        <p className="text-slate-300 font-medium">Aggregating Real-Time Student Metrics...</p>
      </div>
    );
  }

  const metrics = data?.metrics || {};
  const profile = data?.profile || {};
  const skillGap = data?.skill_gap || {};
  const assessmentScores = data?.assessment_scores || [];
  const careerRecs = data?.career_recommendations || [];
  const projects = data?.projects || [];
  const roadmapTasks = data?.roadmap_tasks || [];

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Welcome Banner */}
      <div className="mb-8 p-6 sm:p-8 rounded-3xl bg-gradient-to-r from-indigo-950/70 via-purple-950/50 to-slate-900/80 border border-indigo-500/30 backdrop-blur-xl shadow-2xl relative overflow-hidden">
        <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-6 relative z-10">
          <div>
            <div className="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-400 text-xs font-semibold mb-3">
              <Sparkles className="w-3.5 h-3.5 text-indigo-400" />
              <span>SkillMap AI Student Intelligence</span>
            </div>
            <h1 className="text-2xl sm:text-4xl font-extrabold text-white">
              Welcome back, {data?.user?.name || 'Student'}! 👋
            </h1>
            <p className="text-sm text-slate-300 mt-1 max-w-2xl">
              Target Track: <strong className="text-indigo-400">{profile.career_goal || 'Select a career goal'}</strong> &bull;
              Department: <span className="text-slate-400">{profile.department || 'CS'}</span> ({profile.year_of_study || '3rd Year'})
            </p>
          </div>

          <div className="flex flex-wrap gap-2 w-full md:w-auto">
            <Link
              to="/gap-analysis"
              className="px-4 py-2.5 rounded-xl text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-500 shadow-lg shadow-indigo-600/30 flex items-center space-x-1.5 transition-all"
            >
              <span>View Gap Matrix</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </Link>
            <Link
              to="/assessment"
              className="px-4 py-2.5 rounded-xl text-xs font-bold text-slate-200 bg-white/5 hover:bg-white/10 border border-white/10 flex items-center space-x-1.5 transition-all"
            >
              <BrainCircuit className="w-3.5 h-3.5 text-indigo-400" />
              <span>Take Quiz</span>
            </Link>
          </div>
        </div>
      </div>

      {/* 4 Core KPI Metrics */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
        <div className="p-6 rounded-2xl bg-white/[0.03] border border-white/10">
          <div className="flex justify-between items-start mb-2">
            <p className="text-xs uppercase tracking-wider text-slate-400 font-semibold">Career Readiness</p>
            <Target className="w-4 h-4 text-indigo-400" />
          </div>
          <p className="text-3xl font-extrabold text-indigo-400">{metrics.career_readiness}%</p>
          <div className="w-full bg-white/10 h-1.5 rounded-full mt-3 overflow-hidden">
            <div className="bg-indigo-500 h-full rounded-full" style={{ width: `${metrics.career_readiness}%` }} />
          </div>
          <p className="text-[11px] text-slate-500 mt-2">Target: {profile.career_goal}</p>
        </div>

        <div className="p-6 rounded-2xl bg-white/[0.03] border border-white/10">
          <div className="flex justify-between items-start mb-2">
            <p className="text-xs uppercase tracking-wider text-slate-400 font-semibold">Overall Skill Score</p>
            <Award className="w-4 h-4 text-purple-400" />
          </div>
          <p className="text-3xl font-extrabold text-purple-400">{metrics.overall_skill_score}%</p>
          <div className="w-full bg-white/10 h-1.5 rounded-full mt-3 overflow-hidden">
            <div className="bg-purple-500 h-full rounded-full" style={{ width: `${metrics.overall_skill_score}%` }} />
          </div>
          <p className="text-[11px] text-slate-500 mt-2">From {metrics.assessments_taken} Verified Quizzes</p>
        </div>

        <div className="p-6 rounded-2xl bg-white/[0.03] border border-white/10">
          <div className="flex justify-between items-start mb-2">
            <p className="text-xs uppercase tracking-wider text-slate-400 font-semibold">Skill Gap Delta</p>
            <BarChart3 className="w-4 h-4 text-rose-400" />
          </div>
          <p className="text-3xl font-extrabold text-rose-400">{metrics.skill_gap_percentage}%</p>
          <div className="w-full bg-white/10 h-1.5 rounded-full mt-3 overflow-hidden">
            <div className="bg-rose-500 h-full rounded-full" style={{ width: `${metrics.skill_gap_percentage}%` }} />
          </div>
          <p className="text-[11px] text-slate-500 mt-2">Identified Core Missing Gaps</p>
        </div>

        <div className="p-6 rounded-2xl bg-white/[0.03] border border-white/10">
          <div className="flex justify-between items-start mb-2">
            <p className="text-xs uppercase tracking-wider text-slate-400 font-semibold">Roadmap Completed</p>
            <CheckCircle2 className="w-4 h-4 text-emerald-400" />
          </div>
          <p className="text-3xl font-extrabold text-emerald-400">
            {metrics.roadmap_completed}/{metrics.roadmap_total}
          </p>
          <div className="w-full bg-white/10 h-1.5 rounded-full mt-3 overflow-hidden">
            <div className="bg-emerald-500 h-full rounded-full" style={{ width: `${metrics.roadmap_progress}%` }} />
          </div>
          <p className="text-[11px] text-slate-500 mt-2">{metrics.roadmap_progress}% Weekly Progress</p>
        </div>
      </div>

      {/* Main Grid: Left Column (Gap + Roadmap) & Right Column (Assessments + Recommendations) */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Left Column (2 Cols wide on desktop) */}
        <div className="lg:col-span-2 space-y-8">
          {/* Skill Gap Matrix Snapshot */}
          <div className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl">
            <div className="flex justify-between items-center mb-6 pb-3 border-b border-white/5">
              <h3 className="text-lg font-bold text-white flex items-center space-x-2">
                <BarChart3 className="w-5 h-5 text-indigo-400" />
                <span>Skill Gap Snapshot for {profile.career_goal}</span>
              </h3>
              <Link to="/gap-analysis" className="text-xs text-indigo-400 hover:text-indigo-300 font-semibold flex items-center space-x-1">
                <span>Full Matrix</span>
                <ChevronRight className="w-3.5 h-3.5" />
              </Link>
            </div>

            {/* Quick Skills Met & Missing Chips */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div className="p-4 rounded-2xl bg-emerald-950/15 border border-emerald-500/20">
                <p className="text-xs font-bold text-emerald-400 uppercase tracking-wider mb-2.5 flex items-center space-x-1.5">
                  <CheckCircle2 className="w-4 h-4" />
                  <span>Existing Competencies ({skillGap.existing_skills?.length || 0})</span>
                </p>
                <div className="flex flex-wrap gap-1.5">
                  {skillGap.existing_skills?.map((s, i) => (
                    <span key={i} className="text-xs px-2.5 py-1 rounded-lg bg-emerald-500/10 text-emerald-300 border border-emerald-500/20">
                      {s.skill_name} ({s.current_score}%)
                    </span>
                  ))}
                </div>
              </div>

              <div className="p-4 rounded-2xl bg-rose-950/15 border border-rose-500/20">
                <p className="text-xs font-bold text-rose-400 uppercase tracking-wider mb-2.5 flex items-center space-x-1.5">
                  <TrendingUp className="w-4 h-4 text-rose-400" />
                  <span>Top Priority Gaps to Fill ({skillGap.missing_skills?.length || 0})</span>
                </p>
                <div className="flex flex-wrap gap-1.5">
                  {skillGap.missing_skills?.map((s, i) => (
                    <span key={i} className="text-xs px-2.5 py-1 rounded-lg bg-rose-500/10 text-rose-300 border border-rose-500/20">
                      {s.skill_name} (Req: {s.required_score}%)
                    </span>
                  ))}
                </div>
              </div>
            </div>
          </div>

          {/* Up Next in Roadmap */}
          <div className="p-6 sm:p-7 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl">
            <div className="flex justify-between items-center mb-6 pb-3 border-b border-white/5">
              <h3 className="text-lg font-bold text-white flex items-center space-x-2">
                <Map className="w-5 h-5 text-indigo-400" />
                <span>Upcoming Learning Tasks</span>
              </h3>
              <Link to="/roadmap" className="text-xs text-indigo-400 hover:text-indigo-300 font-semibold flex items-center space-x-1">
                <span>View Full Roadmap</span>
                <ChevronRight className="w-3.5 h-3.5" />
              </Link>
            </div>

            <div className="space-y-3">
              {roadmapTasks.length > 0 ? (
                roadmapTasks.map((t) => (
                  <div
                    key={t.id}
                    className="p-3.5 rounded-xl bg-black/20 border border-white/5 flex items-center justify-between gap-3 hover:border-white/10 transition-colors"
                  >
                    <div className="flex items-center space-x-3">
                      <button
                        type="button"
                        onClick={() => handleToggleTask(t.id, t.is_completed)}
                        className="text-slate-400 hover:text-indigo-400 transition-colors shrink-0"
                      >
                        {t.is_completed ? (
                          <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                        ) : (
                          <Circle className="w-5 h-5 text-slate-400" />
                        )}
                      </button>
                      <div>
                        <p className={`text-sm font-bold ${t.is_completed ? 'line-through text-slate-500' : 'text-white'}`}>
                          {t.title}
                        </p>
                        <div className="flex items-center space-x-2 mt-0.5">
                          <span className="text-[10px] font-semibold text-indigo-400 bg-indigo-500/10 px-2 py-0.5 rounded">
                            {t.skill}
                          </span>
                          <span className="text-[10px] text-slate-400">Week {t.week}</span>
                        </div>
                      </div>
                    </div>
                    <span className="text-xs text-slate-400 bg-white/5 px-2 py-1 rounded shrink-0">
                      {t.hours}h
                    </span>
                  </div>
                ))
              ) : (
                <p className="text-center text-slate-400 py-6">No tasks generated. Go to Roadmap to generate.</p>
              )}
            </div>
          </div>
        </div>

        {/* Right Column (1 Col wide) */}
        <div className="space-y-8">
          {/* Assessment Scores */}
          <div className="p-6 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl">
            <div className="flex justify-between items-center mb-4 pb-2 border-b border-white/5">
              <h3 className="text-base font-bold text-white flex items-center space-x-2">
                <BrainCircuit className="w-4 h-4 text-purple-400" />
                <span>Verified Skills</span>
              </h3>
              <Link to="/assessment" className="text-xs text-indigo-400 hover:text-indigo-300 font-semibold">
                + New Quiz
              </Link>
            </div>

            <div className="space-y-3">
              {assessmentScores.length > 0 ? (
                assessmentScores.map((s, idx) => (
                  <div key={idx} className="p-3 rounded-xl bg-black/20 border border-white/5 flex justify-between items-center">
                    <div>
                      <p className="text-xs font-bold text-white">{s.skill}</p>
                      <span className="text-[10px] text-purple-300 font-semibold">{s.level}</span>
                    </div>
                    <span className="text-sm font-extrabold text-indigo-400">{s.score}%</span>
                  </div>
                ))
              ) : (
                <p className="text-xs text-slate-400 py-4 text-center">No assessments taken yet.</p>
              )}
            </div>
          </div>

          {/* Recommended Careers */}
          <div className="p-6 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl">
            <div className="flex justify-between items-center mb-4 pb-2 border-b border-white/5">
              <h3 className="text-base font-bold text-white flex items-center space-x-2">
                <Briefcase className="w-4 h-4 text-cyan-400" />
                <span>Alternative Paths</span>
              </h3>
              <Link to="/careers" className="text-xs text-indigo-400 hover:text-indigo-300 font-semibold">
                View All
              </Link>
            </div>

            <div className="space-y-3">
              {careerRecs.map((c, i) => (
                <div key={i} className="p-3 rounded-xl bg-black/20 border border-white/5">
                  <div className="flex justify-between items-start mb-1">
                    <p className="text-xs font-bold text-white">{c.career}</p>
                    <span className="text-xs font-extrabold text-emerald-400">{c.readiness_score}%</span>
                  </div>
                  <p className="text-[11px] text-slate-400">{c.avg_salary}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Recommended Project Preview */}
          <div className="p-6 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl">
            <div className="flex justify-between items-center mb-4 pb-2 border-b border-white/5">
              <h3 className="text-base font-bold text-white flex items-center space-x-2">
                <FolderGit2 className="w-4 h-4 text-pink-400" />
                <span>Portfolio Project</span>
              </h3>
              <Link to="/projects" className="text-xs text-indigo-400 hover:text-indigo-300 font-semibold">
                Explore
              </Link>
            </div>

            {projects.length > 0 && (
              <div className="p-3.5 rounded-xl bg-black/20 border border-white/5">
                <span className="text-[10px] font-bold px-2 py-0.5 rounded uppercase bg-amber-500/10 text-amber-400 border border-amber-500/20">
                  {projects[0].difficulty}
                </span>
                <p className="text-xs font-bold text-white mt-2 mb-1">{projects[0].title}</p>
                <p className="text-[11px] text-slate-300 line-clamp-2 mb-2">{projects[0].description}</p>
                <div className="flex flex-wrap gap-1">
                  {projects[0].technologies?.slice(0, 3).map((t, idx) => (
                    <span key={idx} className="text-[10px] px-1.5 py-0.5 rounded bg-white/5 text-slate-400">
                      {t}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
