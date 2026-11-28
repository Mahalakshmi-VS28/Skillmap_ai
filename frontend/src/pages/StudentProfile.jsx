import React, { useState, useEffect } from 'react';
import { useAuth } from '../hooks/useAuth';
import { profileAPI } from '../services/api';
import {
  User,
  GraduationCap,
  BookOpen,
  Briefcase,
  Star,
  Sparkles,
  Check,
  Plus,
  X,
  Save,
  AlertCircle,
  Clock
} from 'lucide-react';

export default function StudentProfile() {
  const { user, profile, refreshProfile } = useAuth();

  const [education, setEducation] = useState('');
  const [department, setDepartment] = useState('');
  const [yearOfStudy, setYearOfStudy] = useState('3rd Year');
  const [careerGoal, setCareerGoal] = useState('AI/ML Engineer');
  const [skillLevel, setSkillLevel] = useState('Intermediate');
  const [bio, setBio] = useState('');

  const [skills, setSkills] = useState([]);
  const [allAvailableSkills, setAllAvailableSkills] = useState([]);
  const [customSkillInput, setCustomSkillInput] = useState('');

  const [interests, setInterests] = useState([]);
  const [customInterestInput, setCustomInterestInput] = useState('');

  const [careerOptions, setCareerOptions] = useState([]);
  const [saving, setSaving] = useState(false);
  const [successMessage, setSuccessMessage] = useState('');
  const [errorMessage, setErrorMessage] = useState('');

  useEffect(() => {
    // Load skills & careers catalogs
    profileAPI.getSkillsList().then(res => setAllAvailableSkills(res.data.skills || [])).catch(() => {});
    profileAPI.getCareersList().then(res => setCareerOptions(res.data.careers || [])).catch(() => {});

    // Populate current profile
    if (profile) {
      setEducation(profile.education || 'B.Tech');
      setDepartment(profile.department || 'Computer Science & Engineering');
      setYearOfStudy(profile.year_of_study || '3rd Year');
      setCareerGoal(profile.career_goal || 'AI/ML Engineer');
      setSkillLevel(profile.skill_level || 'Intermediate');
      setBio(profile.bio || '');
      setSkills(profile.skills || []);
      setInterests(profile.interests || []);
    }
  }, [profile]);

  const handleToggleSkill = (skill) => {
    if (skills.includes(skill)) {
      setSkills(skills.filter(s => s !== skill));
    } else {
      setSkills([...skills, skill]);
    }
  };

  const handleAddCustomSkill = (e) => {
    e.preventDefault();
    if (customSkillInput.trim() && !skills.includes(customSkillInput.trim())) {
      setSkills([...skills, customSkillInput.trim()]);
      setCustomSkillInput('');
    }
  };

  const handleAddInterest = (e) => {
    e.preventDefault();
    if (customInterestInput.trim() && !interests.includes(customInterestInput.trim())) {
      setInterests([...interests, customInterestInput.trim()]);
      setCustomInterestInput('');
    }
  };

  const handleRemoveInterest = (item) => {
    setInterests(interests.filter(i => i !== item));
  };

  const handleSave = async (e) => {
    e.preventDefault();
    setSaving(true);
    setSuccessMessage('');
    setErrorMessage('');

    try {
      await profileAPI.createOrUpdate({
        education,
        department,
        year_of_study: yearOfStudy,
        skills,
        interests,
        career_goal: careerGoal,
        skill_level: skillLevel,
        bio,
      });
      await refreshProfile();
      setSuccessMessage('Profile updated successfully! AI recommendation engine re-synced.');
      setTimeout(() => setSuccessMessage(''), 4000);
    } catch (err) {
      console.error(err);
      setErrorMessage(err.response?.data?.detail || 'Failed to save profile changes.');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-extrabold text-white flex items-center space-x-3">
          <User className="w-8 h-8 text-indigo-400" />
          <span>Student Profile & Career Target</span>
        </h1>
        <p className="text-sm text-slate-400 mt-1">
          Keep your academic qualifications, verified skills, and desired career up-to-date for accurate gap calculations.
        </p>
      </div>

      {successMessage && (
        <div className="mb-6 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/30 text-emerald-300 text-sm flex items-center space-x-2 shadow-lg">
          <Check className="w-5 h-5 text-emerald-400 shrink-0" />
          <span>{successMessage}</span>
        </div>
      )}

      {errorMessage && (
        <div className="mb-6 p-4 rounded-xl bg-rose-500/10 border border-rose-500/30 text-rose-300 text-sm flex items-center space-x-2">
          <AlertCircle className="w-5 h-5 text-rose-400 shrink-0" />
          <span>{errorMessage}</span>
        </div>
      )}

      <form onSubmit={handleSave} className="space-y-8">
        {/* Section 1: Basic & Academic Information */}
        <div className="p-6 sm:p-8 rounded-2xl bg-white/[0.03] border border-white/10 backdrop-blur-md">
          <h2 className="text-lg font-bold text-white mb-6 flex items-center space-x-2 border-b border-white/5 pb-3">
            <GraduationCap className="w-5 h-5 text-indigo-400" />
            <span>Academic Background</span>
          </h2>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5 uppercase">
                Student Name
              </label>
              <input
                type="text"
                disabled
                value={user?.name || ''}
                className="w-full px-4 py-2.5 bg-black/40 border border-white/5 rounded-xl text-sm text-slate-400 cursor-not-allowed"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5 uppercase">
                Email Address
              </label>
              <input
                type="email"
                disabled
                value={user?.email || ''}
                className="w-full px-4 py-2.5 bg-black/40 border border-white/5 rounded-xl text-sm text-slate-400 cursor-not-allowed"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5 uppercase">
                Degree / Qualification
              </label>
              <select
                value={education}
                onChange={(e) => setEducation(e.target.value)}
                className="w-full px-4 py-2.5 bg-black/30 border border-white/10 rounded-xl text-sm text-white focus:outline-none focus:border-indigo-500 transition-colors"
              >
                <option value="B.Tech">B.Tech / B.E.</option>
                <option value="BCA">BCA (Bachelor of Computer Applications)</option>
                <option value="B.Sc CS">B.Sc Computer Science / IT</option>
                <option value="MCA">MCA (Master of Computer Applications)</option>
                <option value="M.Tech">M.Tech / M.E.</option>
                <option value="Other">Other Degree</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5 uppercase">
                Department / Specialization
              </label>
              <input
                type="text"
                value={department}
                onChange={(e) => setDepartment(e.target.value)}
                placeholder="e.g. Computer Science & Engineering"
                className="w-full px-4 py-2.5 bg-black/30 border border-white/10 rounded-xl text-sm text-white focus:outline-none focus:border-indigo-500 transition-colors"
              />
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5 uppercase">
                Year of Study
              </label>
              <select
                value={yearOfStudy}
                onChange={(e) => setYearOfStudy(e.target.value)}
                className="w-full px-4 py-2.5 bg-black/30 border border-white/10 rounded-xl text-sm text-white focus:outline-none focus:border-indigo-500 transition-colors"
              >
                <option value="1st Year">1st Year</option>
                <option value="2nd Year">2nd Year</option>
                <option value="3rd Year">3rd Year</option>
                <option value="4th Year">4th Year (Final Year)</option>
                <option value="Recent Graduate">Recent Graduate</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5 uppercase">
                Current Self-Assessed Skill Level
              </label>
              <select
                value={skillLevel}
                onChange={(e) => setSkillLevel(e.target.value)}
                className="w-full px-4 py-2.5 bg-black/30 border border-white/10 rounded-xl text-sm text-white focus:outline-none focus:border-indigo-500 transition-colors"
              >
                <option value="Beginner">Beginner (Foundations & Syntax)</option>
                <option value="Intermediate">Intermediate (Building Applications)</option>
                <option value="Advanced">Advanced (Production & Architecture)</option>
              </select>
            </div>
          </div>
        </div>

        {/* Section 2: Career Goal Target */}
        <div className="p-6 sm:p-8 rounded-2xl bg-white/[0.03] border border-white/10 backdrop-blur-md">
          <h2 className="text-lg font-bold text-white mb-6 flex items-center space-x-2 border-b border-white/5 pb-3">
            <Briefcase className="w-5 h-5 text-purple-400" />
            <span>Target Career Goal</span>
          </h2>

          <div className="space-y-4">
            <label className="block text-xs font-semibold text-slate-300 uppercase">
              Select Your Target Career Path
            </label>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
              {careerOptions.length > 0 ? (
                careerOptions.map((c) => {
                  const isSelected = careerGoal === c.name;
                  return (
                    <div
                      key={c.name}
                      onClick={() => setCareerGoal(c.name)}
                      className={`p-4 rounded-xl cursor-pointer border transition-all ${
                        isSelected
                          ? 'bg-indigo-600/20 border-indigo-500 shadow-md shadow-indigo-600/20 ring-1 ring-indigo-500'
                          : 'bg-black/20 border-white/5 hover:border-white/20 hover:bg-white/[0.02]'
                      }`}
                    >
                      <div className="flex justify-between items-center mb-1">
                        <p className="text-sm font-bold text-white">{c.name}</p>
                        {isSelected && <Check className="w-4 h-4 text-indigo-400" />}
                      </div>
                      <p className="text-xs text-slate-400 line-clamp-2">{c.description}</p>
                      <p className="text-[11px] font-semibold text-indigo-400 mt-2">{c.avg_salary}</p>
                    </div>
                  );
                })
              ) : (
                <select
                  value={careerGoal}
                  onChange={(e) => setCareerGoal(e.target.value)}
                  className="w-full px-4 py-2.5 bg-black/30 border border-white/10 rounded-xl text-sm text-white"
                >
                  <option value="AI/ML Engineer">AI/ML Engineer</option>
                  <option value="Full Stack Developer">Full Stack Developer</option>
                  <option value="Data Analyst">Data Analyst</option>
                  <option value="Python Developer">Python Developer</option>
                  <option value="Cybersecurity Analyst">Cybersecurity Analyst</option>
                  <option value="Cloud Engineer">Cloud Engineer</option>
                </select>
              )}
            </div>
          </div>
        </div>

        {/* Section 3: Technical Skills Selection */}
        <div className="p-6 sm:p-8 rounded-2xl bg-white/[0.03] border border-white/10 backdrop-blur-md">
          <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-6 border-b border-white/5 pb-3">
            <h2 className="text-lg font-bold text-white flex items-center space-x-2">
              <Star className="w-5 h-5 text-yellow-400" />
              <span>Current Technical Skills ({skills.length} Selected)</span>
            </h2>
            <span className="text-xs text-slate-400 mt-1 sm:mt-0">Click any skill to toggle selection</span>
          </div>

          {/* Quick Skill Selector Grid */}
          <div className="flex flex-wrap gap-2 mb-6 max-h-56 overflow-y-auto pr-2">
            {allAvailableSkills.map((skill) => {
              const isSelected = skills.includes(skill);
              return (
                <button
                  key={skill}
                  type="button"
                  onClick={() => handleToggleSkill(skill)}
                  className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
                    isSelected
                      ? 'bg-indigo-600 text-white border border-indigo-400 shadow-sm'
                      : 'bg-white/5 text-slate-300 border border-white/10 hover:bg-white/10'
                  }`}
                >
                  {isSelected ? `✓ ${skill}` : `+ ${skill}`}
                </button>
              );
            })}
          </div>

          {/* Custom Skill Input */}
          <div className="flex space-x-2">
            <input
              type="text"
              value={customSkillInput}
              onChange={(e) => setCustomSkillInput(e.target.value)}
              placeholder="Add other skill (e.g. Next.js, GraphQL, Rust)..."
              className="flex-1 px-4 py-2 bg-black/30 border border-white/10 rounded-xl text-xs text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500"
            />
            <button
              type="button"
              onClick={handleAddCustomSkill}
              className="px-4 py-2 bg-white/10 hover:bg-white/15 text-white text-xs font-semibold rounded-xl border border-white/10 flex items-center space-x-1"
            >
              <Plus className="w-3.5 h-3.5" />
              <span>Add</span>
            </button>
          </div>
        </div>

        {/* Section 4: Interests & Bio */}
        <div className="p-6 sm:p-8 rounded-2xl bg-white/[0.03] border border-white/10 backdrop-blur-md">
          <h2 className="text-lg font-bold text-white mb-6 flex items-center space-x-2 border-b border-white/5 pb-3">
            <Sparkles className="w-5 h-5 text-cyan-400" />
            <span>Interests & Bio</span>
          </h2>

          <div className="space-y-6">
            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-2 uppercase">
                Interests & Passions ({interests.length})
              </label>
              <div className="flex flex-wrap gap-2 mb-3">
                {interests.map((item) => (
                  <span
                    key={item}
                    className="inline-flex items-center space-x-1.5 px-3 py-1 rounded-full bg-cyan-500/10 border border-cyan-500/20 text-cyan-300 text-xs"
                  >
                    <span>{item}</span>
                    <button
                      type="button"
                      onClick={() => handleRemoveInterest(item)}
                      className="hover:text-rose-400"
                    >
                      <X className="w-3 h-3" />
                    </button>
                  </span>
                ))}
              </div>
              <div className="flex space-x-2">
                <input
                  type="text"
                  value={customInterestInput}
                  onChange={(e) => setCustomInterestInput(e.target.value)}
                  placeholder="e.g. Computer Vision, Robotics, DeFi, Web3, Distributed Systems..."
                  className="flex-1 px-4 py-2 bg-black/30 border border-white/10 rounded-xl text-xs text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500"
                />
                <button
                  type="button"
                  onClick={handleAddInterest}
                  className="px-4 py-2 bg-white/10 hover:bg-white/15 text-white text-xs font-semibold rounded-xl border border-white/10 flex items-center space-x-1"
                >
                  <Plus className="w-3.5 h-3.5" />
                  <span>Add Interest</span>
                </button>
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-300 mb-1.5 uppercase">
                Short Student Bio
              </label>
              <textarea
                rows={3}
                value={bio}
                onChange={(e) => setBio(e.target.value)}
                placeholder="Share your background, learning aspirations, and what drives you..."
                className="w-full px-4 py-2.5 bg-black/30 border border-white/10 rounded-xl text-sm text-white placeholder-slate-500 focus:outline-none focus:border-indigo-500 transition-colors"
              />
            </div>
          </div>
        </div>

        {/* Submit Button */}
        <div className="flex justify-end">
          <button
            type="submit"
            disabled={saving}
            className="px-8 py-3.5 bg-gradient-to-r from-indigo-600 via-purple-600 to-pink-600 hover:from-indigo-500 hover:to-pink-500 text-white font-bold rounded-xl shadow-xl shadow-indigo-600/30 flex items-center space-x-2 transition-all disabled:opacity-50"
          >
            <Save className="w-5 h-5" />
            <span>{saving ? 'Syncing with AI Engine...' : 'Save & Update Career Gap Analysis'}</span>
          </button>
        </div>
      </form>
    </div>
  );
}
