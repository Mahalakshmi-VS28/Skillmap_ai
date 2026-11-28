import React, { useState, useEffect } from 'react';
import { assessmentAPI, profileAPI } from '../services/api';
import { useAuth } from '../hooks/useAuth';
import {
  BrainCircuit,
  CheckCircle2,
  XCircle,
  HelpCircle,
  Award,
  ChevronRight,
  RotateCcw,
  Sparkles,
  TrendingUp,
  BarChart2,
  AlertCircle
} from 'lucide-react';

export default function SkillAssessment() {
  const { profile } = useAuth();
  const [selectedSkill, setSelectedSkill] = useState('Python');
  const [availableSkills, setAvailableSkills] = useState([
    'Python', 'Machine Learning', 'JavaScript', 'React.js', 'SQL',
    'Data Science', 'Git', 'Docker', 'HTML/CSS', 'Deep Learning'
  ]);

  const [questions, setQuestions] = useState([]);
  const [currentQIndex, setCurrentQIndex] = useState(0);
  const [userAnswers, setUserAnswers] = useState({});
  const [loadingQuestions, setLoadingQuestions] = useState(false);

  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState(null);
  const [previousResults, setPreviousResults] = useState([]);

  useEffect(() => {
    loadPreviousResults();
    loadQuestions(selectedSkill);
  }, []);

  const loadPreviousResults = async () => {
    try {
      const res = await assessmentAPI.getResults();
      setPreviousResults(res.data.all_results || []);
    } catch (err) {
      console.error(err);
    }
  };

  const loadQuestions = async (skill) => {
    setLoadingQuestions(true);
    setResult(null);
    setCurrentQIndex(0);
    setUserAnswers({});
    try {
      const res = await assessmentAPI.getQuestions(skill);
      setQuestions(res.data.questions || []);
    } catch (err) {
      console.error(err);
    } finally {
      setLoadingQuestions(false);
    }
  };

  const handleSkillChange = (skill) => {
    setSelectedSkill(skill);
    loadQuestions(skill);
  };

  const handleSelectOption = (optIndex) => {
    setUserAnswers({
      ...userAnswers,
      [currentQIndex]: optIndex,
    });
  };

  const handleSubmit = async () => {
    if (Object.keys(userAnswers).length < questions.length) {
      if (!window.confirm("You haven't answered all questions. Submit anyway?")) {
        return;
      }
    }

    setSubmitting(true);
    try {
      const answersArray = questions.map((_, idx) => userAnswers[idx] ?? -1);
      const res = await assessmentAPI.submit({
        skill_name: selectedSkill,
        answers: answersArray,
      });
      setResult(res.data);
      loadPreviousResults();
    } catch (err) {
      console.error(err);
      alert("Failed to submit assessment.");
    } finally {
      setSubmitting(false);
    }
  };

  const answeredCount = Object.keys(userAnswers).length;
  const currentQ = questions[currentQIndex];

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-extrabold text-white flex items-center space-x-3">
          <BrainCircuit className="w-8 h-8 text-indigo-400" />
          <span>Interactive Skill Assessment</span>
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Validate your technical proficiency through weighted adaptive questions. Real-time scores calibrate your skill gap analysis.
        </p>
      </div>

      {/* Skill Selector Tabs */}
      <div className="mb-8 p-3 rounded-2xl bg-white/[0.03] border border-white/10 overflow-x-auto">
        <p className="text-xs font-semibold text-slate-400 uppercase tracking-wider mb-2.5 px-1">
          Select Technology to Test:
        </p>
        <div className="flex space-x-2">
          {availableSkills.map((skill) => (
            <button
              key={skill}
              onClick={() => handleSkillChange(skill)}
              className={`px-4 py-2 rounded-xl text-xs font-bold whitespace-nowrap transition-all ${
                selectedSkill === skill
                  ? 'bg-gradient-to-r from-indigo-600 to-purple-600 text-white shadow-lg shadow-indigo-600/30'
                  : 'bg-white/5 text-slate-300 hover:bg-white/10 border border-white/5'
              }`}
            >
              {skill}
            </button>
          ))}
        </div>
      </div>

      {/* Main Assessment Container */}
      {!result ? (
        <div className="p-6 sm:p-8 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl shadow-2xl relative">
          {loadingQuestions ? (
            <div className="text-center py-20">
              <div className="w-12 h-12 border-4 border-indigo-500 border-t-transparent rounded-full animate-spin mx-auto mb-4" />
              <p className="text-slate-300 text-sm">Loading verified {selectedSkill} assessment questions...</p>
            </div>
          ) : questions.length > 0 && currentQ ? (
            <div>
              {/* Question Meta Header */}
              <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-3 mb-6 pb-4 border-b border-white/10">
                <div className="flex items-center space-x-3">
                  <span className="px-3 py-1 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-400 text-xs font-bold">
                    Question {currentQIndex + 1} of {questions.length}
                  </span>
                  <span className={`px-2.5 py-0.5 rounded-full text-xs font-semibold uppercase ${
                    currentQ.difficulty === 'advanced'
                      ? 'bg-rose-500/10 text-rose-400 border border-rose-500/20'
                      : currentQ.difficulty === 'intermediate'
                      ? 'bg-amber-500/10 text-amber-400 border border-amber-500/20'
                      : 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20'
                  }`}>
                    {currentQ.difficulty}
                  </span>
                </div>
                <div className="text-xs text-slate-400 font-medium">
                  {answeredCount}/{questions.length} Answered
                </div>
              </div>

              {/* Progress bar */}
              <div className="w-full bg-white/5 h-1.5 rounded-full mb-8 overflow-hidden">
                <div
                  className="bg-gradient-to-r from-indigo-500 to-purple-500 h-full transition-all duration-300"
                  style={{ width: `${((currentQIndex + 1) / questions.length) * 100}%` }}
                />
              </div>

              {/* Question Prompt */}
              <div className="mb-8">
                <h3 className="text-xl font-bold text-white leading-relaxed">
                  {currentQ.question}
                </h3>
              </div>

              {/* Options */}
              <div className="space-y-3 mb-10">
                {currentQ.options.map((opt, optIdx) => {
                  const isSelected = userAnswers[currentQIndex] === optIdx;
                  return (
                    <div
                      key={optIdx}
                      onClick={() => handleSelectOption(optIdx)}
                      className={`p-4 rounded-xl cursor-pointer border transition-all flex items-center space-x-3 ${
                        isSelected
                          ? 'bg-indigo-600/20 border-indigo-500 ring-1 ring-indigo-500 text-white shadow-md shadow-indigo-600/15'
                          : 'bg-black/20 border-white/5 hover:border-white/20 hover:bg-white/[0.03] text-slate-300'
                      }`}
                    >
                      <div className={`w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold shrink-0 ${
                        isSelected
                          ? 'bg-indigo-600 text-white'
                          : 'bg-white/10 text-slate-400'
                      }`}>
                        {String.fromCharCode(65 + optIdx)}
                      </div>
                      <span className="text-sm font-medium">{opt}</span>
                    </div>
                  );
                })}
              </div>

              {/* Navigation Bar */}
              <div className="flex justify-between items-center pt-4 border-t border-white/10">
                <button
                  type="button"
                  disabled={currentQIndex === 0}
                  onClick={() => setCurrentQIndex(currentQIndex - 1)}
                  className="px-4 py-2 rounded-xl text-xs font-semibold text-slate-400 hover:text-white bg-white/5 disabled:opacity-30 disabled:cursor-not-allowed transition-colors"
                >
                  Previous
                </button>

                <div className="flex space-x-2">
                  {currentQIndex < questions.length - 1 ? (
                    <button
                      type="button"
                      onClick={() => setCurrentQIndex(currentQIndex + 1)}
                      className="px-5 py-2.5 rounded-xl text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-500 shadow-md shadow-indigo-600/20 transition-all flex items-center space-x-1"
                    >
                      <span>Next</span>
                      <ChevronRight className="w-4 h-4" />
                    </button>
                  ) : (
                    <button
                      type="button"
                      disabled={submitting}
                      onClick={handleSubmit}
                      className="px-6 py-2.5 rounded-xl text-xs font-bold text-white bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 shadow-lg shadow-emerald-600/30 transition-all flex items-center space-x-1.5"
                    >
                      <Award className="w-4 h-4" />
                      <span>{submitting ? 'Calculating Score...' : 'Submit Assessment'}</span>
                    </button>
                  )}
                </div>
              </div>
            </div>
          ) : (
            <p className="text-center text-slate-400 py-12">No questions found for {selectedSkill}.</p>
          )}
        </div>
      ) : (
        /* Results View */
        <div className="p-6 sm:p-10 rounded-3xl bg-white/[0.03] border border-white/10 backdrop-blur-xl shadow-2xl">
          <div className="text-center mb-8">
            <div className="inline-flex w-16 h-16 rounded-2xl bg-gradient-to-tr from-indigo-600 to-purple-600 items-center justify-center shadow-xl shadow-indigo-600/30 mb-4">
              <Award className="w-9 h-9 text-yellow-300" />
            </div>
            <h2 className="text-2xl sm:text-3xl font-extrabold text-white">
              Assessment Completed: {result.skill_name}
            </h2>
            <p className="text-sm text-slate-400 mt-1">{result.message}</p>
          </div>

          {/* Score Stats Strip */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4 mb-8">
            <div className="p-5 rounded-2xl bg-black/30 border border-white/10 text-center">
              <p className="text-xs uppercase tracking-wider text-slate-400 font-medium">Calculated Score</p>
              <p className="text-4xl font-extrabold text-indigo-400 mt-1">{result.score}%</p>
              <p className="text-[11px] text-slate-500 mt-1">{result.correct_count} of {result.total_questions} Correct</p>
            </div>
            <div className="p-5 rounded-2xl bg-black/30 border border-white/10 text-center">
              <p className="text-xs uppercase tracking-wider text-slate-400 font-medium">Proficiency Tier</p>
              <p className="text-3xl font-extrabold text-purple-400 mt-1">{result.level}</p>
              <span className="inline-block mt-1 px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-purple-500/10 text-purple-300 border border-purple-500/20">
                AI Evaluated
              </span>
            </div>
            <div className="p-5 rounded-2xl bg-black/30 border border-white/10 text-center">
              <p className="text-xs uppercase tracking-wider text-slate-400 font-medium">Database Status</p>
              <p className="text-sm font-bold text-emerald-400 mt-3 flex items-center justify-center space-x-1">
                <CheckCircle2 className="w-4 h-4" />
                <span>Saved to Profile</span>
              </p>
              <p className="text-[11px] text-slate-500 mt-1">Roadmap Recalibrated</p>
            </div>
          </div>

          {/* Question Breakdown Diagnostics */}
          <div className="mb-8">
            <h3 className="text-sm font-bold text-white uppercase tracking-wider mb-4 flex items-center space-x-2">
              <BarChart2 className="w-4 h-4 text-indigo-400" />
              <span>Diagnostic Review & Knowledge Gaps</span>
            </h3>
            <div className="space-y-3">
              {result.per_question_results?.map((pq, idx) => (
                <div
                  key={idx}
                  className={`p-4 rounded-xl border ${
                    pq.is_correct
                      ? 'bg-emerald-950/20 border-emerald-500/30'
                      : 'bg-rose-950/20 border-rose-500/30'
                  }`}
                >
                  <div className="flex items-start justify-between gap-2">
                    <div className="flex items-start space-x-2.5">
                      {pq.is_correct ? (
                        <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                      ) : (
                        <XCircle className="w-4 h-4 text-rose-400 shrink-0 mt-0.5" />
                      )}
                      <div>
                        <p className="text-sm font-semibold text-white">Q{idx + 1}: {pq.question}</p>
                        {!pq.is_correct && (
                          <div className="mt-1.5 text-xs space-y-0.5">
                            <p className="text-rose-300">
                              Your answer: {pq.user_answer >= 0 ? `Option ${String.fromCharCode(65 + pq.user_answer)}` : 'Unanswered'}
                            </p>
                            <p className="text-emerald-300 font-medium">
                              Correct answer: Option {String.fromCharCode(65 + pq.correct_answer)}
                            </p>
                          </div>
                        )}
                      </div>
                    </div>
                    <span className="text-[10px] font-semibold px-2 py-0.5 rounded uppercase bg-white/5 text-slate-400">
                      {pq.difficulty}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Action buttons */}
          <div className="flex flex-col sm:flex-row justify-center gap-3">
            <button
              onClick={() => loadQuestions(selectedSkill)}
              className="px-6 py-2.5 rounded-xl text-xs font-bold text-slate-300 bg-white/5 hover:bg-white/10 border border-white/10 flex items-center justify-center space-x-2 transition-colors"
            >
              <RotateCcw className="w-4 h-4" />
              <span>Retake Assessment</span>
            </button>
            <a
              href="/gap-analysis"
              className="px-6 py-2.5 rounded-xl text-xs font-bold text-white bg-indigo-600 hover:bg-indigo-500 shadow-lg shadow-indigo-600/30 flex items-center justify-center space-x-2 transition-all"
            >
              <span>View Updated Skill Gap Analysis</span>
              <ChevronRight className="w-4 h-4" />
            </a>
          </div>
        </div>
      )}

      {/* Historical Assessment Records */}
      {previousResults.length > 0 && (
        <div className="mt-12 p-6 rounded-2xl bg-white/[0.02] border border-white/5">
          <h3 className="text-sm font-bold text-slate-300 uppercase tracking-wider mb-4 flex items-center space-x-2">
            <Sparkles className="w-4 h-4 text-purple-400" />
            <span>Previous Assessment History ({previousResults.length})</span>
          </h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
            {previousResults.map((r, i) => (
              <div key={i} className="p-3.5 rounded-xl bg-black/20 border border-white/5 flex justify-between items-center">
                <div>
                  <p className="text-sm font-bold text-white">{r.skill_name}</p>
                  <p className="text-[11px] text-slate-400">{new Date(r.taken_at).toLocaleDateString()}</p>
                </div>
                <div className="text-right">
                  <p className="text-sm font-extrabold text-indigo-400">{r.score}%</p>
                  <span className="text-[10px] font-semibold text-purple-300">{r.level}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
