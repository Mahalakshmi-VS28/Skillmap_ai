import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';
import {
  Compass,
  BrainCircuit,
  BarChart3,
  Map,
  Briefcase,
  FolderGit2,
  CheckCircle2,
  Sparkles,
  ArrowRight,
  TrendingUp,
  Cpu,
  Layers,
  Award,
  Zap,
  Target
} from 'lucide-react';

export default function LandingPage() {
  const { user, login } = useAuth();
  const navigate = useNavigate();

  const handleDemoLogin = async (email) => {
    try {
      await login(email, "demo1234");
      navigate('/dashboard');
    } catch (err) {
      console.error("Demo login error", err);
      navigate('/login');
    }
  };

  const features = [
    {
      icon: BrainCircuit,
      color: "from-blue-500 to-indigo-600",
      title: "AI Skill Assessment",
      desc: "Interactive technical quizzes evaluate your proficiency in real-time and categorize your level from Beginner to Advanced with detailed question diagnostics."
    },
    {
      icon: BarChart3,
      color: "from-purple-500 to-pink-600",
      title: "Skill Gap Analysis",
      desc: "The core engine compares your current proficiency against market requirements for target careers, calculating exact gap percentages and career readiness."
    },
    {
      icon: Map,
      color: "from-emerald-500 to-teal-600",
      title: "Dynamic Learning Roadmap",
      desc: "Sequenced week-by-week learning targets with curated free courses, interactive sandboxes, exercises, and milestones you can check off as you learn."
    },
    {
      icon: Briefcase,
      color: "from-amber-500 to-orange-600",
      title: "Intelligent Career Matching",
      desc: "Evaluates your skill overlap and interests to rank high-growth tech paths like AI/ML, Full Stack, Data Analyst, Cloud, and Cybersecurity with salary benchmarks."
    },
    {
      icon: FolderGit2,
      color: "from-cyan-500 to-blue-600",
      title: "Practical Project Generator",
      desc: "Hands-on mini-projects matched specifically to your skill tier to build production-grade portfolio evidence that recruiters look for."
    },
    {
      icon: TrendingUp,
      color: "from-rose-500 to-red-600",
      title: "Real-time Progress Tracker",
      desc: "Persistent SQLite analytics keep track of completed learning tasks, reassessments, and continuous readiness score improvements."
    }
  ];

  const careers = [
    { title: "AI/ML Engineer", salary: "₹8-25 LPA", growth: "+35% Growth", skills: ["Python", "Machine Learning", "Deep Learning", "TensorFlow/PyTorch"] },
    { title: "Full Stack Developer", salary: "₹6-20 LPA", growth: "+25% Growth", skills: ["React.js", "Node.js", "TypeScript", "REST APIs", "SQL"] },
    { title: "Data Analyst", salary: "₹5-15 LPA", growth: "+23% Growth", skills: ["SQL", "Python", "Data Visualization", "NumPy/Pandas"] },
    { title: "Cybersecurity Analyst", salary: "₹6-22 LPA", growth: "+32% Growth", skills: ["Networking", "Linux", "Security Fundamentals", "Ethical Hacking"] },
  ];

  return (
    <div className="relative overflow-hidden">
      {/* Background Glows */}
      <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[800px] h-[500px] bg-gradient-to-tr from-indigo-600/20 via-purple-600/20 to-pink-500/10 blur-[130px] -z-10 pointer-events-none" />
      <div className="absolute top-96 right-0 w-[400px] h-[400px] bg-cyan-500/10 blur-[120px] -z-10 pointer-events-none" />

      {/* Hero Section */}
      <section className="pt-20 pb-16 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto text-center">
        {/* Hackathon Badge */}
        <div className="inline-flex items-center space-x-2 px-3 py-1.5 rounded-full bg-indigo-500/10 border border-indigo-500/20 text-indigo-300 text-xs sm:text-sm font-medium mb-8 animate-pulse">
          <Sparkles className="w-4 h-4 text-indigo-400" />
          <span>Hackathon MVP Prototype &bull; AI-Powered Career Guidance</span>
        </div>

        <h1 className="text-4xl sm:text-6xl lg:text-7xl font-extrabold tracking-tight text-white max-w-5xl mx-auto leading-tight sm:leading-none">
          Bridge the Gap Between <br className="hidden sm:inline" />
          <span className="bg-gradient-to-r from-indigo-400 via-purple-300 to-pink-400 bg-clip-text text-transparent">
            Where You Are
          </span>{" "}
          and{" "}
          <span className="bg-gradient-to-r from-cyan-400 via-teal-300 to-indigo-300 bg-clip-text text-transparent">
            Your Dream Career
          </span>
        </h1>

        <p className="mt-6 text-lg sm:text-xl text-slate-300 max-w-3xl mx-auto leading-relaxed">
          Students struggle to know which skills they lack and how to acquire them.
          <strong className="text-white font-semibold"> SkillMap AI</strong> analyzes your existing knowledge,
          pinpoints missing technical competencies, and synthesizes a step-by-step personalized learning roadmap.
        </p>

        {/* CTA Buttons */}
        <div className="mt-10 flex flex-col sm:flex-row items-center justify-center gap-4">
          {user ? (
            <Link
              to="/dashboard"
              className="w-full sm:w-auto px-8 py-3.5 text-base font-semibold text-white bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 hover:from-indigo-500 hover:to-pink-500 rounded-xl shadow-xl shadow-indigo-600/30 flex items-center justify-center space-x-2 transition-all hover:scale-[1.02]"
            >
              <LayoutIcon className="w-5 h-5" />
              <span>Go to Your Dashboard</span>
              <ArrowRight className="w-4 h-4" />
            </Link>
          ) : (
            <>
              <Link
                to="/login?mode=register"
                className="w-full sm:w-auto px-8 py-3.5 text-base font-semibold text-white bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 hover:from-indigo-500 hover:to-pink-500 rounded-xl shadow-xl shadow-indigo-600/30 flex items-center justify-center space-x-2 transition-all hover:scale-[1.02]"
              >
                <Zap className="w-5 h-5 text-yellow-300" />
                <span>Get Started Free</span>
                <ArrowRight className="w-4 h-4" />
              </Link>

              {/* Instant 1-Click Demo for Judges */}
              <button
                onClick={() => handleDemoLogin("demo@skillmap.ai")}
                className="w-full sm:w-auto px-6 py-3.5 text-base font-semibold text-indigo-300 bg-indigo-950/60 hover:bg-indigo-900/60 border border-indigo-500/30 rounded-xl hover:border-indigo-400 transition-all flex items-center justify-center space-x-2 shadow-lg"
              >
                <Sparkles className="w-5 h-5 text-indigo-400" />
                <span>⚡ Instant Judge Demo (Arjun - AI/ML)</span>
              </button>
            </>
          )}
        </div>

        {/* Key Metrics Strip */}
        <div className="mt-16 grid grid-cols-2 sm:grid-cols-4 gap-4 max-w-4xl mx-auto pt-8 border-t border-white/10">
          <div className="p-4 rounded-xl bg-white/[0.02] border border-white/5">
            <p className="text-3xl font-extrabold text-indigo-400">100%</p>
            <p className="text-xs text-slate-400 mt-1 uppercase tracking-wider font-medium">Algorithmic Match</p>
          </div>
          <div className="p-4 rounded-xl bg-white/[0.02] border border-white/5">
            <p className="text-3xl font-extrabold text-purple-400">40+</p>
            <p className="text-xs text-slate-400 mt-1 uppercase tracking-wider font-medium">Technical Skills</p>
          </div>
          <div className="p-4 rounded-xl bg-white/[0.02] border border-white/5">
            <p className="text-3xl font-extrabold text-cyan-400">6+</p>
            <p className="text-xs text-slate-400 mt-1 uppercase tracking-wider font-medium">Career Pathways</p>
          </div>
          <div className="p-4 rounded-xl bg-white/[0.02] border border-white/5">
            <p className="text-3xl font-extrabold text-emerald-400">0s</p>
            <p className="text-xs text-slate-400 mt-1 uppercase tracking-wider font-medium">Instant Roadmap</p>
          </div>
        </div>
      </section>

      {/* Problem vs Solution Comparison */}
      <section className="py-16 px-4 sm:px-6 lg:px-8 max-w-6xl mx-auto">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <div className="p-8 rounded-2xl bg-rose-950/20 border border-rose-500/20 backdrop-blur-sm">
            <div className="inline-flex items-center space-x-2 text-rose-400 text-sm font-semibold mb-4">
              <span className="w-2 h-2 rounded-full bg-rose-500" />
              <span>THE PROBLEM</span>
            </div>
            <h3 className="text-2xl font-bold text-white mb-4">The Student Career Paradox</h3>
            <ul className="space-y-3 text-slate-300 text-sm">
              <li className="flex items-start space-x-2">
                <span className="text-rose-400 font-bold">&times;</span>
                <span>Uncertainty about which specific technologies recruiters actually expect for tech roles.</span>
              </li>
              <li className="flex items-start space-x-2">
                <span className="text-rose-400 font-bold">&times;</span>
                <span>Tutorial hell: Jumping from random YouTube videos without a structured sequence or goals.</span>
              </li>
              <li className="flex items-start space-x-2">
                <span className="text-rose-400 font-bold">&times;</span>
                <span>No quantitative feedback on current readiness vs target job benchmarks.</span>
              </li>
            </ul>
          </div>

          <div className="p-8 rounded-2xl bg-indigo-950/20 border border-indigo-500/30 backdrop-blur-sm shadow-xl shadow-indigo-950/50">
            <div className="inline-flex items-center space-x-2 text-indigo-400 text-sm font-semibold mb-4">
              <span className="w-2 h-2 rounded-full bg-indigo-400" />
              <span>THE SOLUTION</span>
            </div>
            <h3 className="text-2xl font-bold text-white mb-4">The SkillMap AI Engine</h3>
            <ul className="space-y-3 text-slate-300 text-sm">
              <li className="flex items-start space-x-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                <span>Weighted skill gap analysis comparing your skills against real job requirements.</span>
              </li>
              <li className="flex items-start space-x-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                <span>Personalized weekly roadmap with milestones, free high-quality resources, and projects.</span>
              </li>
              <li className="flex items-start space-x-2">
                <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                <span>Transparent scoring algorithm showing exact career readiness percentage.</span>
              </li>
            </ul>
          </div>
        </div>
      </section>

      {/* Core Features Grid */}
      <section id="features" className="py-16 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div className="text-center mb-16">
          <h2 className="text-xs uppercase tracking-widest text-indigo-400 font-bold mb-2">Capabilities</h2>
          <p className="text-3xl sm:text-4xl font-extrabold text-white">Engineered for Real Career Outcomes</p>
          <p className="mt-3 text-slate-400 max-w-2xl mx-auto text-sm sm:text-base">
            Every component is designed to turn ambiguous career anxiety into daily actionable steps.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((feat, idx) => {
            const Icon = feat.icon;
            return (
              <div
                key={idx}
                className="p-6 rounded-2xl bg-white/[0.03] border border-white/10 hover:border-indigo-500/40 hover:bg-white/[0.05] transition-all duration-200 group"
              >
                <div className={`w-12 h-12 rounded-xl bg-gradient-to-tr ${feat.color} flex items-center justify-center mb-5 shadow-lg group-hover:scale-110 transition-transform duration-200`}>
                  <Icon className="w-6 h-6 text-white" />
                </div>
                <h3 className="text-lg font-bold text-white mb-2">{feat.title}</h3>
                <p className="text-sm text-slate-400 leading-relaxed">{feat.desc}</p>
              </div>
            );
          })}
        </div>
      </section>

      {/* Career Tracks Preview */}
      <section id="careers" className="py-16 px-4 sm:px-6 lg:px-8 max-w-7xl mx-auto">
        <div className="text-center mb-12">
          <h2 className="text-xs uppercase tracking-widest text-indigo-400 font-bold mb-2">Pathways</h2>
          <p className="text-3xl font-extrabold text-white">Supported High-Growth Career Tracks</p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {careers.map((career, idx) => (
            <div key={idx} className="p-6 rounded-2xl bg-gradient-to-b from-white/[0.04] to-transparent border border-white/10 flex flex-col justify-between">
              <div>
                <div className="flex justify-between items-start mb-3">
                  <h4 className="text-lg font-bold text-white">{career.title}</h4>
                  <span className="text-[10px] font-semibold px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">
                    {career.growth}
                  </span>
                </div>
                <p className="text-sm font-semibold text-indigo-400 mb-4">{career.salary}</p>
                <div className="space-y-1.5">
                  <p className="text-xs text-slate-400 uppercase font-medium">Core Stack:</p>
                  <div className="flex flex-wrap gap-1.5">
                    {career.skills.map((s, i) => (
                      <span key={i} className="text-xs px-2 py-0.5 rounded bg-white/5 border border-white/10 text-slate-300">
                        {s}
                      </span>
                    ))}
                  </div>
                </div>
              </div>
              <button
                onClick={() => handleDemoLogin("demo@skillmap.ai")}
                className="mt-6 w-full py-2 text-xs font-semibold text-indigo-300 bg-indigo-600/10 hover:bg-indigo-600/20 border border-indigo-500/20 rounded-lg transition-colors flex items-center justify-center space-x-1"
              >
                <span>Analyze My Gap</span>
                <ArrowRight className="w-3.5 h-3.5" />
              </button>
            </div>
          ))}
        </div>
      </section>

      {/* Judge Quick Action Banner */}
      <section className="py-12 px-4 sm:px-6 lg:px-8 max-w-5xl mx-auto">
        <div className="p-8 sm:p-12 rounded-3xl bg-gradient-to-r from-indigo-900/60 via-purple-900/40 to-slate-900/80 border border-indigo-500/30 text-center relative overflow-hidden shadow-2xl">
          <div className="relative z-10">
            <h3 className="text-2xl sm:text-3xl font-extrabold text-white">
              Ready to See SkillMap AI in Action?
            </h3>
            <p className="mt-3 text-slate-300 max-w-xl mx-auto text-sm sm:text-base">
              Explore the full interactive system with seeded student profiles, live quizzes, skill gap visualizations, and roadmap generation.
            </p>
            <div className="mt-8 flex flex-col sm:flex-row items-center justify-center gap-4">
              <button
                onClick={() => handleDemoLogin("demo@skillmap.ai")}
                className="w-full sm:w-auto px-6 py-3 text-sm font-bold text-white bg-indigo-600 hover:bg-indigo-500 rounded-xl shadow-lg shadow-indigo-600/30 flex items-center justify-center space-x-2"
              >
                <Sparkles className="w-4 h-4 text-yellow-300" />
                <span>Demo Student 1 (AI/ML Track)</span>
              </button>
              <button
                onClick={() => handleDemoLogin("demo2@skillmap.ai")}
                className="w-full sm:w-auto px-6 py-3 text-sm font-bold text-white bg-purple-600 hover:bg-purple-500 rounded-xl shadow-lg shadow-purple-600/30 flex items-center justify-center space-x-2"
              >
                <Sparkles className="w-4 h-4 text-cyan-300" />
                <span>Demo Student 2 (Full Stack Track)</span>
              </button>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}

function LayoutIcon(props) {
  return (
    <svg {...props} fill="none" viewBox="0 0 24 24" stroke="currentColor">
      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2V6zM14 6a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2V6zM4 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2H6a2 2 0 01-2-2v-2zM14 16a2 2 0 012-2h2a2 2 0 012 2v2a2 2 0 01-2 2h-2a2 2 0 01-2-2v-2z" />
    </svg>
  );
}
