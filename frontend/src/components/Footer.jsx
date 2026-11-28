import React from 'react';
import { Compass, Heart, Github, Sparkles } from 'lucide-react';

export default function Footer() {
  return (
    <footer className="bg-[#070A13] border-t border-white/5 py-12 px-4 sm:px-6 lg:px-8 mt-20">
      <div className="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center space-y-6 md:space-y-0">
        <div className="flex items-center space-x-3">
          <div className="w-8 h-8 rounded-lg bg-gradient-to-tr from-indigo-500 to-purple-600 flex items-center justify-center">
            <Compass className="w-5 h-5 text-white" />
          </div>
          <span className="text-lg font-bold text-white">
            SkillMap <span className="text-indigo-400">AI</span>
          </span>
          <span className="text-xs text-slate-500 pl-2 border-l border-white/10">
            Hackathon Edition Prototype
          </span>
        </div>

        <div className="text-center md:text-right">
          <p className="text-xs text-slate-400 flex items-center justify-center md:justify-end space-x-1">
            <span>Powered by Intelligent Skill Matching & Knowledge Engine</span>
            <Sparkles className="w-3.5 h-3.5 text-indigo-400 ml-1 inline" />
          </p>
          <p className="text-[11px] text-slate-500 mt-1">
            Designed for students to bridge the gap between academic learning and high-impact tech careers.
          </p>
        </div>
      </div>
    </footer>
  );
}
