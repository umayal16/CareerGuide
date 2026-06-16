import { Sparkles } from "lucide-react";
import { FormEvent, useState } from "react";

import type { StudentProfile } from "../types";

const roles = [
  "Data Scientist",
  "Software Engineer",
  "AI Engineer",
  "Data Analyst",
  "Cybersecurity Analyst",
  "Product Manager",
];

const initialProfile: StudentProfile = {
  name: "Aarav Mehta",
  degree: "B.Tech Computer Science",
  year_of_study: "3rd Year",
  current_skills: ["Python", "SQL", "Git"],
  interests: ["AI products", "Data visualization", "Healthcare"],
  target_career_role: "AI Engineer",
};

function splitList(value: string): string[] {
  return value
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);
}

type Props = {
  isLoading: boolean;
  onGenerate: (profile: StudentProfile) => void;
};

export function ProfileForm({ isLoading, onGenerate }: Props) {
  const [profile, setProfile] = useState<StudentProfile>(initialProfile);
  const [skillsText, setSkillsText] = useState(initialProfile.current_skills.join(", "));
  const [interestsText, setInterestsText] = useState(initialProfile.interests.join(", "));

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    onGenerate({
      ...profile,
      current_skills: splitList(skillsText),
      interests: splitList(interestsText),
    });
  }

  return (
    <form onSubmit={handleSubmit} className="glass-card rounded-3xl p-6">
      <div className="mb-6 flex items-center gap-3">
        <div className="rounded-2xl bg-blue-600 p-3 text-white">
          <Sparkles size={22} />
        </div>
        <div>
          <p className="text-sm font-semibold uppercase tracking-[0.25em] text-blue-600">Student profile</p>
          <h2 className="text-2xl font-bold text-slate-950">Generate a personalized roadmap</h2>
        </div>
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        <label className="space-y-2">
          <span className="text-sm font-semibold text-slate-700">Name</span>
          <input
            required
            value={profile.name}
            onChange={(event) => setProfile({ ...profile, name: event.target.value })}
            className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 outline-none ring-blue-500 transition focus:ring-2"
          />
        </label>

        <label className="space-y-2">
          <span className="text-sm font-semibold text-slate-700">Degree</span>
          <input
            required
            value={profile.degree}
            onChange={(event) => setProfile({ ...profile, degree: event.target.value })}
            className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 outline-none ring-blue-500 transition focus:ring-2"
          />
        </label>

        <label className="space-y-2">
          <span className="text-sm font-semibold text-slate-700">Year of Study</span>
          <input
            required
            value={profile.year_of_study}
            onChange={(event) => setProfile({ ...profile, year_of_study: event.target.value })}
            className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 outline-none ring-blue-500 transition focus:ring-2"
          />
        </label>

        <label className="space-y-2">
          <span className="text-sm font-semibold text-slate-700">Target Career Role</span>
          <select
            value={profile.target_career_role}
            onChange={(event) => setProfile({ ...profile, target_career_role: event.target.value })}
            className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 outline-none ring-blue-500 transition focus:ring-2"
          >
            {roles.map((role) => (
              <option key={role} value={role}>
                {role}
              </option>
            ))}
          </select>
        </label>
      </div>

      <label className="mt-4 block space-y-2">
        <span className="text-sm font-semibold text-slate-700">Current Skills</span>
        <textarea
          required
          value={skillsText}
          onChange={(event) => setSkillsText(event.target.value)}
          rows={3}
          placeholder="Python, SQL, React, Communication"
          className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 outline-none ring-blue-500 transition focus:ring-2"
        />
      </label>

      <label className="mt-4 block space-y-2">
        <span className="text-sm font-semibold text-slate-700">Interests</span>
        <textarea
          required
          value={interestsText}
          onChange={(event) => setInterestsText(event.target.value)}
          rows={3}
          placeholder="Fintech, AI products, Cybersecurity, Analytics"
          className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 outline-none ring-blue-500 transition focus:ring-2"
        />
      </label>

      <button
        type="submit"
        disabled={isLoading}
        className="mt-6 w-full rounded-2xl bg-gradient-to-r from-blue-600 to-cyan-500 px-5 py-4 font-bold text-white shadow-lg shadow-blue-500/30 transition hover:-translate-y-0.5 hover:shadow-xl disabled:cursor-not-allowed disabled:opacity-70"
      >
        {isLoading ? "Generating roadmap..." : "Generate AI Career Roadmap"}
      </button>
    </form>
  );
}
