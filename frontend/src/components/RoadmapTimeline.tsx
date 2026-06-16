import { CalendarDays } from "lucide-react";

import type { LearningMilestone } from "../types";

type Props = {
  milestones: LearningMilestone[];
};

export function RoadmapTimeline({ milestones }: Props) {
  return (
    <div className="glass-card rounded-3xl p-6">
      <div className="mb-6 flex items-center gap-3">
        <div className="rounded-2xl bg-cyan-100 p-3 text-cyan-700">
          <CalendarDays size={22} />
        </div>
        <div>
          <p className="text-sm font-semibold uppercase tracking-[0.25em] text-cyan-700">Roadmap timeline</p>
          <h3 className="text-2xl font-bold text-slate-950">Learning milestones</h3>
        </div>
      </div>

      <div className="relative space-y-5 before:absolute before:left-5 before:top-2 before:h-[calc(100%-1rem)] before:w-0.5 before:bg-blue-100">
        {milestones.map((milestone, index) => (
          <article key={`${milestone.phase}-${milestone.title}`} className="relative flex gap-4">
            <div className="z-10 flex h-10 w-10 shrink-0 items-center justify-center rounded-full bg-blue-600 text-sm font-black text-white">
              {index + 1}
            </div>
            <div className="flex-1 rounded-3xl border border-slate-100 bg-white p-5 shadow-sm">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <p className="text-sm font-bold text-blue-600">{milestone.phase}</p>
                  <h4 className="text-lg font-bold text-slate-950">{milestone.title}</h4>
                </div>
                <span className="rounded-full bg-slate-100 px-3 py-1 text-xs font-bold uppercase tracking-wide text-slate-500">
                  {milestone.duration}
                </span>
              </div>

              <div className="mt-4 grid gap-4 md:grid-cols-2">
                <div>
                  <p className="text-sm font-bold text-slate-700">Outcomes</p>
                  <ul className="mt-2 space-y-2 text-sm text-slate-600">
                    {milestone.outcomes.map((outcome) => (
                      <li key={outcome} className="flex gap-2">
                        <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-blue-500" />
                        {outcome}
                      </li>
                    ))}
                  </ul>
                </div>
                <div>
                  <p className="text-sm font-bold text-slate-700">Resources</p>
                  <ul className="mt-2 space-y-2 text-sm text-slate-600">
                    {milestone.resources.map((resource) => (
                      <li key={resource} className="flex gap-2">
                        <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-cyan-500" />
                        {resource}
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
          </article>
        ))}
      </div>
    </div>
  );
}
