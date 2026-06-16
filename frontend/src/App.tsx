import { BrainCircuit, CheckCircle2, Loader2, Users } from "lucide-react";
import { useEffect, useState } from "react";

import { Dashboard } from "./components/Dashboard";
import { ProfileForm } from "./components/ProfileForm";
import { RoadmapDetails } from "./components/RoadmapDetails";
import { RoadmapTimeline } from "./components/RoadmapTimeline";
import { generateRoadmap, listStudents } from "./lib/api";
import type { RoadmapResponse, Student, StudentProfile } from "./types";

function App() {
  const [roadmap, setRoadmap] = useState<RoadmapResponse | null>(null);
  const [students, setStudents] = useState<Student[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    listStudents()
      .then(setStudents)
      .catch(() => setStudents([]));
  }, []);

  async function handleGenerate(profile: StudentProfile) {
    setIsLoading(true);
    setError(null);
    try {
      const generated = await generateRoadmap(profile);
      setRoadmap(generated);
      setStudents((current) => [generated.student, ...current.filter((student) => student.id !== generated.student.id)]);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to generate roadmap");
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="min-h-screen overflow-hidden bg-[radial-gradient(circle_at_top_left,#dbeafe,transparent_36%),linear-gradient(135deg,#f8fbff,#e0f2fe_45%,#eef2ff)]">
      <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
        <header className="mb-10 grid gap-8 lg:grid-cols-[1.2fr_0.8fr] lg:items-end">
          <div>
            <div className="mb-5 inline-flex items-center gap-2 rounded-full bg-white/80 px-4 py-2 text-sm font-bold text-blue-700 shadow-sm ring-1 ring-blue-100">
              <BrainCircuit size={18} />
              AI-powered career planning
            </div>
            <h1 className="max-w-4xl text-4xl font-black tracking-tight text-slate-950 sm:text-6xl">
              Smart Career Roadmap Generator
            </h1>
            <p className="mt-5 max-w-2xl text-lg leading-8 text-slate-600">
              Turn student skills, education, interests, and career goals into a practical roadmap with learning
              milestones, project ideas, certifications, and placement preparation.
            </p>
          </div>

          <div className="glass-card rounded-3xl p-5">
            <div className="flex items-center gap-3">
              <div className="rounded-2xl bg-emerald-50 p-3 text-emerald-600">
                <CheckCircle2 size={22} />
              </div>
              <div>
                <p className="text-sm font-semibold text-slate-500">Supported roles</p>
                <p className="text-lg font-bold text-slate-950">DS, SWE, AI, Analyst, Cybersecurity, PM</p>
              </div>
            </div>
          </div>
        </header>

        <div className="grid gap-8 lg:grid-cols-[420px_1fr]">
          <aside className="space-y-6">
            <ProfileForm isLoading={isLoading} onGenerate={handleGenerate} />
            <RecentStudents students={students} />
          </aside>

          <section className="space-y-6">
            {error && (
              <div className="rounded-3xl border border-red-100 bg-red-50 p-5 font-semibold text-red-700">{error}</div>
            )}

            {isLoading && (
              <div className="glass-card flex min-h-[420px] flex-col items-center justify-center rounded-3xl p-8 text-center">
                <Loader2 className="animate-spin text-blue-600" size={44} />
                <h2 className="mt-5 text-2xl font-black text-slate-950">Building your roadmap</h2>
                <p className="mt-2 max-w-md text-slate-600">
                  The AI mentor is analyzing role expectations, missing skills, and portfolio opportunities.
                </p>
              </div>
            )}

            {!isLoading && !roadmap && <EmptyState />}

            {!isLoading && roadmap && (
              <>
                <section className="glass-card rounded-3xl p-6">
                  <p className="text-sm font-black uppercase tracking-[0.25em] text-blue-600">
                    {roadmap.career_role} roadmap
                  </p>
                  <h2 className="mt-2 text-3xl font-black text-slate-950">{roadmap.student.name}</h2>
                  <p className="mt-3 max-w-3xl text-slate-600">{roadmap.content.summary}</p>
                </section>
                <Dashboard roadmap={roadmap} />
                <RoadmapTimeline milestones={roadmap.content.learning_timeline} />
                <RoadmapDetails content={roadmap.content} />
              </>
            )}
          </section>
        </div>
      </div>
    </main>
  );
}

function EmptyState() {
  return (
    <div className="glass-card flex min-h-[520px] items-center justify-center rounded-3xl p-8 text-center">
      <div>
        <div className="mx-auto mb-5 flex h-16 w-16 items-center justify-center rounded-3xl bg-blue-600 text-white">
          <BrainCircuit size={30} />
        </div>
        <h2 className="text-3xl font-black text-slate-950">Ready to map a career path?</h2>
        <p className="mx-auto mt-3 max-w-lg text-slate-600">
          Submit the student profile to generate a dashboard with readiness scoring, skill gaps, timeline milestones,
          projects, certifications, internships, and interview preparation.
        </p>
      </div>
    </div>
  );
}

function RecentStudents({ students }: { students: Student[] }) {
  return (
    <div className="glass-card rounded-3xl p-6">
      <div className="mb-4 flex items-center gap-3">
        <div className="rounded-2xl bg-slate-100 p-3 text-slate-700">
          <Users size={20} />
        </div>
        <div>
          <p className="text-sm font-bold text-slate-500">Saved profiles</p>
          <h3 className="text-lg font-black text-slate-950">{students.length} students</h3>
        </div>
      </div>
      <div className="space-y-3">
        {students.slice(0, 5).map((student) => (
          <div key={student.id} className="rounded-2xl bg-white p-4 ring-1 ring-slate-100">
            <p className="font-bold text-slate-950">{student.name}</p>
            <p className="text-sm text-slate-500">
              {student.degree} - {student.target_career_role}
            </p>
          </div>
        ))}
        {students.length === 0 && <p className="text-sm text-slate-500">No profiles saved yet.</p>}
      </div>
    </div>
  );
}

export default App;
