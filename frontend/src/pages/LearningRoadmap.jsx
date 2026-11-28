import React, { useState, useEffect } from 'react';
import { roadmapAPI } from '../services/api';
import { useAuth } from '../hooks/useAuth';
import {
  Map,
  CheckCircle2,
  Circle,
  ExternalLink,
  BookOpen,
  Code,
  FolderGit2,
  Clock,
  Sparkles,
  RefreshCw,
  Filter,
  Check,
  Calendar,
  Layers
} from 'lucide-react';

export default function LearningRoadmap() {
  const { profile } = useAuth();
  const [tasks, setTasks] = useState([]);
  const [tasksByWeek, setTasksByWeek] = useState({});
  const [stats, setStats] = useState({ total: 0, completed: 0, progress_percentage: 0 });
  const [loading, setLoading] = useState(true);
  const [regenerating, setRegenerating] = useState(false);
  const [filterType, setFilterType] = useState('all'); // all, learn, practice, project

  useEffect(() => {
    fetchRoadmap();
  }, []);

  const fetchRoadmap = async () => {
    setLoading(true);
    try {
      const res = await roadmapAPI.getTasks();
      setTasks(res.data.tasks || []);
      setTasksByWeek(res.data.tasks_by_week || {});
      setStats({
        total: res.data.total || 0,
        completed: res.data.completed || 0,
        progress_percentage: res.data.progress_percentage || 0,
      });
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleRegenerate = async () => {
    if (!window.confirm("Regenerate roadmap based on latest skill gap analysis? This will refresh your learning sequence.")) {
      return;
    }
    setRegenerating(true);
    try {
      await roadmapAPI.generate();
      await fetchRoadmap();
    } catch (err) {
      console.error(err);
      alert("Failed to regenerate roadmap.");
    } finally {
      setRegenerating(false);
    }
  };

  const handleToggleTask = async (taskId, currentStatus) => {
    // Optimistic UI update
    const updatedStatus = !currentStatus;
    const newTasks = tasks.map(t => t.id === taskId ? { ...t, is_completed: updatedStatus } : t);
    setTasks(newTasks);

    const completedCount = newTasks.filter(t => t.is_completed).length;
    setStats({
      total: newTasks.length,
      completed: completedCount,
      progress_percentage: Math.round((completedCount / newTasks.length) * 100),
    });

    try {
      await roadmapAPI.updateTask(taskId, { is_completed: updatedStatus });
    } catch (err) {
      console.error(err);
      fetchRoadmap(); // Revert on failure
    }
  };

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-20 text-center">
        <div className="w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin mx-auto mb-4" />
        <p className="text-slate-300 font-medium">Synthesizing Personalized Learning Roadmap...</p>
      </div>
    );
  }

  // Weeks sorted numerically
  const sortedWeeks = Object.keys(tasksByWeek).map(Number).sort((a, b) => a - b);

  return (
    <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4 mb-8">
        <div>
          <div className="flex items-center space-x-2">
            <h1 className="text-3xl font-extrabold text-white flex items-center space-x-3">
              <Map className="w-8 h-8 text-indigo-400" />
              <span>Personalized Learning Roadmap</span>
            </h1>
            <span className="px-2.5 py-0.5 rounded-full text-xs font-bold bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
              {profile?.career_goal || 'Career Track'}
            </span>
          </div>
          <p className="text-sm text-slate-400 mt-1">
            Weekly sequenced milestone targets with curated free courses, exercises, and projects.
          </p>
        </div>

        <button
          onClick={handleRegenerate}
          disabled={regenerating}
          className="self-start md:self-auto px-4 py-2 rounded-xl text-xs font-semibold text-slate-300 bg-white/5 hover:bg-white/10 border border-white/10 flex items-center space-x-2 transition-colors disabled:opacity-50"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${regenerating ? 'animate-spin' : ''}`} />
          <span>{regenerating ? 'Regenerating...' : 'Regenerate Roadmap'}</span>
        </button>
      </div>

      {/* Progress Overview Card */}
      <div className="mb-8 p-6 sm:p-8 rounded-3xl bg-gradient-to-r from-indigo-950/60 via-purple-950/40 to-slate-900/60 border border-indigo-500/30 backdrop-blur-xl shadow-2xl">
        <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-4">
          <div>
            <span className="text-xs font-bold uppercase tracking-wider text-indigo-400">Roadmap Progress</span>
            <h3 className="text-2xl font-extrabold text-white mt-0.5">
              {stats.completed} of {stats.total} Milestones Completed
            </h3>
          </div>
          <div className="text-right">
            <span className="text-4xl font-extrabold text-indigo-400">{stats.progress_percentage}%</span>
          </div>
        </div>

        {/* Global Progress Bar */}
        <div className="w-full bg-black/40 h-3 rounded-full overflow-hidden p-0.5 border border-white/10">
          <div
            className="bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 h-full rounded-full transition-all duration-500"
            style={{ width: `${stats.progress_percentage}%` }}
          />
        </div>
      </div>

      {/* Task Type Filters */}
      <div className="flex flex-wrap items-center justify-between gap-4 mb-8">
        <div className="flex items-center space-x-1.5 p-1 bg-white/[0.03] rounded-xl border border-white/10">
          {[
            { id: 'all', label: 'All Tasks', icon: Layers },
            { id: 'learn', label: 'Learn', icon: BookOpen },
            { id: 'practice', label: 'Practice', icon: Code },
            { id: 'project', label: 'Projects', icon: FolderGit2 },
          ].map((f) => {
            const Icon = f.icon;
            return (
              <button
                key={f.id}
                onClick={() => setFilterType(f.id)}
                className={`flex items-center space-x-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold transition-all ${
                  filterType === f.id
                    ? 'bg-indigo-600 text-white shadow-sm'
                    : 'text-slate-400 hover:text-white'
                }`}
              >
                <Icon className="w-3.5 h-3.5" />
                <span>{f.label}</span>
              </button>
            );
          })}
        </div>

        <p className="text-xs text-slate-400">
          💡 Click any checkbox to mark a task as completed and update progress!
        </p>
      </div>

      {/* Roadmap Timeline by Weeks */}
      {sortedWeeks.length > 0 ? (
        <div className="space-y-8 relative before:absolute before:inset-0 before:left-4 sm:before:left-6 before:w-0.5 before:bg-white/10 before:-z-0">
          {sortedWeeks.map((week) => {
            const weekTasks = (tasksByWeek[week] || []).filter(
              t => filterType === 'all' || t.task_type === filterType
            );

            if (weekTasks.length === 0) return null;

            return (
              <div key={week} className="relative z-10 pl-10 sm:pl-14">
                {/* Week Marker Pin */}
                <div className="absolute left-1.5 sm:left-3.5 top-0 -translate-x-1/2 w-6 h-6 rounded-full bg-indigo-600 border-4 border-[#070A13] flex items-center justify-center shadow-lg shadow-indigo-600/50">
                  <span className="w-1.5 h-1.5 rounded-full bg-white" />
                </div>

                {/* Week Title */}
                <div className="flex items-center space-x-2 mb-4">
                  <Calendar className="w-4 h-4 text-indigo-400" />
                  <h3 className="text-base font-bold text-white uppercase tracking-wider">
                    Week {week} Targets
                  </h3>
                </div>

                {/* Week Tasks List */}
                <div className="space-y-4">
                  {weekTasks.map((task) => {
                    const isDone = task.is_completed;
                    return (
                      <div
                        key={task.id}
                        className={`p-5 sm:p-6 rounded-2xl border transition-all duration-200 backdrop-blur-md ${
                          isDone
                            ? 'bg-emerald-950/15 border-emerald-500/30'
                            : 'bg-white/[0.03] border-white/10 hover:border-white/20'
                        }`}
                      >
                        <div className="flex items-start justify-between gap-4">
                          <div className="flex items-start space-x-3.5">
                            {/* Checkbox */}
                            <button
                              type="button"
                              onClick={() => handleToggleTask(task.id, isDone)}
                              className="mt-0.5 text-slate-400 hover:text-indigo-400 transition-colors shrink-0"
                            >
                              {isDone ? (
                                <CheckCircle2 className="w-5 h-5 text-emerald-400" />
                              ) : (
                                <Circle className="w-5 h-5 text-slate-400 hover:text-indigo-400" />
                              )}
                            </button>

                            <div>
                              <div className="flex flex-wrap items-center gap-2 mb-1">
                                <h4 className={`text-base font-bold ${isDone ? 'line-through text-slate-400' : 'text-white'}`}>
                                  {task.task_title}
                                </h4>
                                <span className="text-[10px] font-bold px-2 py-0.5 rounded uppercase bg-indigo-500/10 text-indigo-400 border border-indigo-500/20">
                                  {task.skill_name}
                                </span>
                                <span className={`text-[10px] font-bold px-2 py-0.5 rounded uppercase ${
                                  task.task_type === 'project'
                                    ? 'bg-purple-500/10 text-purple-400 border border-purple-500/20'
                                    : task.task_type === 'practice'
                                    ? 'bg-amber-500/10 text-amber-400 border border-amber-500/20'
                                    : 'bg-blue-500/10 text-blue-400 border border-blue-500/20'
                                }`}>
                                  {task.task_type}
                                </span>
                              </div>

                              <p className="text-xs text-slate-300 whitespace-pre-line leading-relaxed mb-4">
                                {task.task_description}
                              </p>

                              {/* Resources List */}
                              {task.resources && task.resources.length > 0 && (
                                <div className="space-y-1.5 pt-2 border-t border-white/5">
                                  <p className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">
                                    Learning Resources:
                                  </p>
                                  <div className="flex flex-wrap gap-2">
                                    {task.resources.map((res, rIdx) => (
                                      <a
                                        key={rIdx}
                                        href={res.url}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        className="inline-flex items-center space-x-1.5 px-3 py-1 rounded-lg bg-white/5 hover:bg-white/10 border border-white/10 text-xs text-indigo-300 hover:text-white transition-colors"
                                      >
                                        <BookOpen className="w-3 h-3 text-indigo-400" />
                                        <span>{res.title}</span>
                                        <ExternalLink className="w-2.5 h-2.5 text-slate-400" />
                                      </a>
                                    ))}
                                  </div>
                                </div>
                              )}
                            </div>
                          </div>

                          <div className="text-right shrink-0">
                            <span className="inline-flex items-center space-x-1 text-xs text-slate-400 bg-black/30 px-2.5 py-1 rounded-lg border border-white/5">
                              <Clock className="w-3 h-3 text-indigo-400" />
                              <span>{task.estimated_hours}h</span>
                            </span>
                          </div>
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>
            );
          })}
        </div>
      ) : (
        <div className="p-12 rounded-3xl bg-white/[0.03] border border-white/10 text-center">
          <p className="text-slate-400 mb-4">No roadmap generated yet.</p>
          <button
            onClick={handleRegenerate}
            className="px-6 py-2.5 bg-indigo-600 text-white rounded-xl text-xs font-bold shadow-lg"
          >
            Generate AI Roadmap Now
          </button>
        </div>
      )}
    </div>
  );
}
