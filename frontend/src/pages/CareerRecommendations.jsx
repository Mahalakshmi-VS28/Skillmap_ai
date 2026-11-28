import React, { useState, useEffect } from 'react';
import { analysisAPI, profileAPI, roadmapAPI } from '../services/api';
import { useAuth } from '../hooks/useAuth';
import {
  Briefcase,
  TrendingUp,
  DollarSign,
  Building2,
  CheckCircle2,
  XCircle,
  ArrowRight,
  Sparkles,
  Award,
  Check,
  Target
} from 'lucide-react';

export default function CareerRecommendations() {
  const { profile, refreshProfile } = useAuth();
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [updatingGoal, setUpdatingGoal] = useState(null);
  const [message, setMessage] = useState('');

  useEffect(() => {
    fetchRecommendations();
  }, []);

  const fetchRecommendations = async () => {
    setLoading(true);
    try {
      const res = await analysisAPI.getCareerRecs();
      setRecommendations(res.data.recommendations || []);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleSetGoal = async (careerName) => {
    setUpdatingGoal(careerName);
    setMessage('');
    try {
      // Update profile with new career goal
      await profileAPI.createOrUpdate({
        ...profile,
        career_goal: careerName,
      });
      // Automatically regenerate roadmap for the new career goal
      await roadmapAPI.generate();
      await refreshProfile();
      setMessage(`🎯 Goal changed to ${careerName}! New personalized roadmap generated.`);
      setTimeout(() => setMessage(''), 4000);
    } catch (err) {
      console.error(err);
      alert("Failed to update career goal.");
    } finally {
      setUpdatingGoal(null);
    }
  };

  if (loading) {
    return (
      <div className="max-w-7xl mx-auto px-4 py-20 text-center">
        <div className="w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin mx-auto mb-4" />
        <p className="text-slate-300 font-medium">Analyzing Multi-Track Career Suitability...</p>
      </div>
    );
  }

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-extrabold text-white flex items-center space-x-3">
          <Briefcase className="w-8 h-8 text-indigo-400" />
          <span>AI Career Recommendations</span>
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Ranked career paths calculated based on your validated technical skills, assessment scores, and stated interests.
        </p>
      </div>

      {message && (
        <div className="mb-6 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-300 text-sm flex items-center space-x-2 shadow-lg">
          <Check className="w-5 h-5 text-emerald-400 shrink-0" />
          <span>{message}</span>
        </div>
      )}

      {/* Grid of Recommended Careers */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {recommendations.map((rec, idx) => {
          const isCurrentGoal = profile?.career_goal === rec.career;
          const isTopMatch = idx === 0;

          return (
            <div
              key={rec.career}
              className={`p-6 sm:p-8 rounded-3xl border backdrop-blur-xl transition-all duration-200 relative flex flex-col justify-between ${
                isCurrentGoal
                  ? 'bg-gradient-to-br from-indigo-950/40 via-purple-950/30 to-slate-900/60 border-indigo-500 shadow-xl shadow-indigo-950/50 ring-1 ring-indigo-500'
                  : 'bg-white/[0.03] border-white/10 hover:border-white/20'
              }`}
            >
              <div>
                {/* Header badges */}
                <div className="flex justify-between items-start gap-2 mb-3">
                  <div className="flex items-center space-x-2">
                    <span className="text-xs font-bold text-slate-400">#{idx + 1} Match</span>
                    {rec.interest_aligned && (
                      <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-pink-500/10 text-pink-300 border border-pink-500/20 flex items-center space-x-1">
                        <Sparkles className="w-3 h-3 text-pink-400" />
                        <span>Interest Match</span>
                      </span>
                    )}
                    {isCurrentGoal && (
                      <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                        Current Goal
                      </span>
                    )}
                  </div>

                  <div className="text-right">
                    <span className="text-2xl font-black text-indigo-400">{rec.readiness_score}%</span>
                    <p className="text-[10px] text-slate-400 font-medium uppercase">Readiness</p>
                  </div>
                </div>

                <h3 className="text-xl font-bold text-white mb-2">{rec.career}</h3>
                <p className="text-xs text-slate-300 leading-relaxed mb-4">{rec.description}</p>

                {/* Salary & Growth info */}
                <div className="grid grid-cols-2 gap-2 p-3 bg-black/30 rounded-xl border border-white/5 text-xs text-slate-300 mb-5">
                  <div className="flex items-center space-x-1.5">
                    <DollarSign className="w-4 h-4 text-emerald-400 shrink-0" />
                    <span>Avg Salary: <strong className="text-white">{rec.avg_salary}</strong></span>
                  </div>
                  <div className="flex items-center space-x-1.5">
                    <TrendingUp className="w-4 h-4 text-cyan-400 shrink-0" />
                    <span>Market Growth: <strong className="text-white">{rec.job_growth}</strong></span>
                  </div>
                </div>

                {/* Skills Matched vs Missing */}
                <div className="space-y-3 mb-6 text-xs">
                  <div>
                    <p className="font-semibold text-emerald-400 mb-1.5 flex items-center space-x-1">
                      <CheckCircle2 className="w-3.5 h-3.5" />
                      <span>Matching Skills ({rec.matching_skills?.length || 0})</span>
                    </p>
                    <div className="flex flex-wrap gap-1.5">
                      {rec.matching_skills?.length > 0 ? (
                        rec.matching_skills.map((s, i) => (
                          <span key={i} className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-300 border border-emerald-500/20">
                            {s}
                          </span>
                        ))
                      ) : (
                        <span className="text-slate-500">None assessed yet</span>
                      )}
                    </div>
                  </div>

                  <div>
                    <p className="font-semibold text-rose-400 mb-1.5 flex items-center space-x-1">
                      <XCircle className="w-3.5 h-3.5" />
                      <span>Key Missing Skills ({rec.missing_skills?.length || 0})</span>
                    </p>
                    <div className="flex flex-wrap gap-1.5">
                      {rec.missing_skills?.map((s, i) => (
                        <span key={i} className="px-2 py-0.5 rounded bg-rose-500/10 text-rose-300 border border-rose-500/20">
                          {s}
                        </span>
                      ))}
                    </div>
                  </div>
                </div>

                {/* AI Advice */}
                <div className="p-3 bg-white/[0.02] border border-white/5 rounded-xl mb-6">
                  <p className="text-[11px] text-slate-300">
                    <strong className="text-indigo-400">AI Recommendation:</strong> {rec.recommendation_reason}
                  </p>
                </div>
              </div>

              {/* Set as Goal Button */}
              <div>
                {isCurrentGoal ? (
                  <button
                    disabled
                    className="w-full py-2.5 rounded-xl text-xs font-bold text-indigo-300 bg-indigo-600/20 border border-indigo-500/30 flex items-center justify-center space-x-1.5 cursor-default"
                  >
                    <Check className="w-4 h-4 text-indigo-400" />
                    <span>Active Target Career Goal</span>
                  </button>
                ) : (
                  <button
                    onClick={() => handleSetGoal(rec.career)}
                    disabled={updatingGoal === rec.career}
                    className="w-full py-2.5 rounded-xl text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-500 shadow-lg shadow-indigo-600/20 flex items-center justify-center space-x-1.5 transition-all"
                  >
                    <Target className="w-4 h-4" />
                    <span>{updatingGoal === rec.career ? 'Regenerating Roadmap...' : 'Set as My Goal & Generate Roadmap'}</span>
                  </button>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
