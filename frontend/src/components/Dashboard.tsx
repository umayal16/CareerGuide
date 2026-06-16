import { AlertTriangle, Award, BriefcaseBusiness, TrendingUp } from "lucide-react";
import type { ReactNode } from "react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  RadialBar,
  RadialBarChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import type { RoadmapResponse } from "../types";

type Props = {
  roadmap: RoadmapResponse;
};

const priorityColors: Record<string, string> = {
  High: "#ef4444",
  Medium: "#f59e0b",
  Low: "#22c55e",
};

export function Dashboard({ roadmap }: Props) {
  const scoreData = [{ name: "Readiness", value: roadmap.readiness_score, fill: "#2563eb" }];
  const gapData = roadmap.content.skill_gap_analysis.map((item) => ({
    skill: item.skill,
    current: item.current_level,
    target: item.target_level,
    priority: item.priority,
  }));

  return (
    <section className="space-y-6">
      <div className="grid gap-4 md:grid-cols-4">
        <MetricCard
          icon={<TrendingUp size={20} />}
          label="Career readiness"
          value={`${roadmap.readiness_score}/100`}
          detail="AI-calibrated score"
        />
        <MetricCard
          icon={<AlertTriangle size={20} />}
          label="Missing skills"
          value={roadmap.content.missing_skills.length.toString()}
          detail="High-value focus areas"
        />
        <MetricCard
          icon={<BriefcaseBusiness size={20} />}
          label="Projects"
          value={roadmap.content.project_recommendations.length.toString()}
          detail="Portfolio builders"
        />
        <MetricCard
          icon={<Award size={20} />}
          label="Certifications"
          value={roadmap.content.certification_recommendations.length.toString()}
          detail="Credential options"
        />
      </div>

      <div className="grid gap-6 xl:grid-cols-[0.8fr_1.2fr]">
        <div className="glass-card rounded-3xl p-6">
          <h3 className="text-lg font-bold text-slate-950">Career Readiness Score</h3>
          <p className="text-sm text-slate-500">Combines current skills, target role expectations, and placement readiness.</p>
          <div className="mt-4 h-72">
            <ResponsiveContainer width="100%" height="100%">
              <RadialBarChart
                cx="50%"
                cy="50%"
                innerRadius="62%"
                outerRadius="90%"
                barSize={24}
                data={scoreData}
                startAngle={90}
                endAngle={-270}
              >
                <RadialBar background dataKey="value" cornerRadius={18} />
                <text
                  x="50%"
                  y="50%"
                  textAnchor="middle"
                  dominantBaseline="middle"
                  className="fill-slate-950 text-5xl font-black"
                >
                  {roadmap.readiness_score}
                </text>
                <text x="50%" y="62%" textAnchor="middle" className="fill-slate-500 text-sm font-semibold">
                  out of 100
                </text>
              </RadialBarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="glass-card rounded-3xl p-6">
          <h3 className="text-lg font-bold text-slate-950">Skill Progress Visualization</h3>
          <p className="text-sm text-slate-500">Current levels compared with the expected target for the role.</p>
          <div className="mt-4 h-80">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={gapData} margin={{ top: 8, right: 16, left: 0, bottom: 36 }}>
                <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#e2e8f0" />
                <XAxis dataKey="skill" angle={-25} textAnchor="end" interval={0} height={70} tick={{ fontSize: 12 }} />
                <YAxis domain={[0, 100]} tick={{ fontSize: 12 }} />
                <Tooltip />
                <Bar dataKey="target" fill="#dbeafe" radius={[8, 8, 0, 0]} name="Target" />
                <Bar dataKey="current" radius={[8, 8, 0, 0]} name="Current">
                  {gapData.map((entry) => (
                    <Cell key={entry.skill} fill={priorityColors[entry.priority] ?? "#2563eb"} />
                  ))}
                </Bar>
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className="glass-card rounded-3xl p-6">
        <h3 className="text-lg font-bold text-slate-950">Missing Skills Highlight</h3>
        <div className="mt-4 flex flex-wrap gap-3">
          {roadmap.content.missing_skills.map((skill) => (
            <span key={skill} className="rounded-full bg-red-50 px-4 py-2 text-sm font-bold text-red-700 ring-1 ring-red-100">
              {skill}
            </span>
          ))}
        </div>
      </div>
    </section>
  );
}

type MetricCardProps = {
  icon: ReactNode;
  label: string;
  value: string;
  detail: string;
};

function MetricCard({ icon, label, value, detail }: MetricCardProps) {
  return (
    <div className="glass-card rounded-3xl p-5">
      <div className="mb-4 inline-flex rounded-2xl bg-blue-50 p-3 text-blue-600">{icon}</div>
      <p className="text-sm font-semibold text-slate-500">{label}</p>
      <p className="mt-1 text-3xl font-black text-slate-950">{value}</p>
      <p className="mt-1 text-xs font-semibold uppercase tracking-wide text-slate-400">{detail}</p>
    </div>
  );
}
