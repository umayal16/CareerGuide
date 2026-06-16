import { BookOpenCheck, ClipboardList, GraduationCap, UsersRound } from "lucide-react";
import type { ReactNode } from "react";

import type { RoadmapContent } from "../types";

type Props = {
  content: RoadmapContent;
};

export function RoadmapDetails({ content }: Props) {
  return (
    <div className="grid gap-6 xl:grid-cols-2">
      <section className="glass-card rounded-3xl p-6">
        <SectionTitle icon={<BookOpenCheck size={22} />} eyebrow="Skills" title="Required skills" />
        <div className="mt-5 grid gap-4 md:grid-cols-2">
          <SkillList title="Technical skills" skills={content.required_technical_skills} accent="bg-blue-50 text-blue-700" />
          <SkillList title="Soft skills" skills={content.required_soft_skills} accent="bg-cyan-50 text-cyan-700" />
        </div>
      </section>

      <section className="glass-card rounded-3xl p-6">
        <SectionTitle icon={<GraduationCap size={22} />} eyebrow="Certifications" title="Recommended credentials" />
        <div className="mt-5 space-y-3">
          {content.certification_recommendations.map((certification) => (
            <article key={certification.name} className="rounded-2xl border border-slate-100 bg-white p-4">
              <div className="flex flex-wrap items-start justify-between gap-3">
                <div>
                  <h4 className="font-bold text-slate-950">{certification.name}</h4>
                  <p className="text-sm font-semibold text-blue-600">{certification.provider}</p>
                </div>
                <span className="rounded-full bg-amber-50 px-3 py-1 text-xs font-black uppercase text-amber-700">
                  {certification.priority}
                </span>
              </div>
              <p className="mt-3 text-sm text-slate-600">{certification.rationale}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="glass-card rounded-3xl p-6 xl:col-span-2">
        <SectionTitle icon={<ClipboardList size={22} />} eyebrow="Portfolio" title="Project recommendations" />
        <div className="mt-5 grid gap-4 lg:grid-cols-2">
          {content.project_recommendations.map((project) => (
            <article key={project.title} className="rounded-3xl border border-slate-100 bg-white p-5 shadow-sm">
              <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-black uppercase tracking-wide text-blue-700">
                {project.difficulty}
              </span>
              <h4 className="mt-3 text-xl font-bold text-slate-950">{project.title}</h4>
              <p className="mt-2 text-sm leading-6 text-slate-600">{project.description}</p>
              <div className="mt-4 flex flex-wrap gap-2">
                {project.skills_practiced.map((skill) => (
                  <span key={skill} className="rounded-full bg-slate-100 px-3 py-1 text-xs font-bold text-slate-600">
                    {skill}
                  </span>
                ))}
              </div>
              <p className="mt-4 rounded-2xl bg-slate-50 p-3 text-sm font-medium text-slate-700">{project.portfolio_outcome}</p>
            </article>
          ))}
        </div>
      </section>

      <PreparationSection
        icon={<UsersRound size={22} />}
        eyebrow="Placement"
        title="Internship preparation"
        items={content.internship_preparation}
      />
      <PreparationSection
        icon={<ClipboardList size={22} />}
        eyebrow="Interview"
        title="Interview preparation plan"
        items={content.interview_preparation_plan}
      />
    </div>
  );
}

type IconTitleProps = {
  icon: ReactNode;
  eyebrow: string;
  title: string;
};

function SectionTitle({ icon, eyebrow, title }: IconTitleProps) {
  return (
    <div className="flex items-center gap-3">
      <div className="rounded-2xl bg-blue-50 p-3 text-blue-700">{icon}</div>
      <div>
        <p className="text-xs font-black uppercase tracking-[0.25em] text-blue-600">{eyebrow}</p>
        <h3 className="text-xl font-bold text-slate-950">{title}</h3>
      </div>
    </div>
  );
}

type SkillListProps = {
  title: string;
  skills: string[];
  accent: string;
};

function SkillList({ title, skills, accent }: SkillListProps) {
  return (
    <div>
      <h4 className="font-bold text-slate-800">{title}</h4>
      <div className="mt-3 flex flex-wrap gap-2">
        {skills.map((skill) => (
          <span key={skill} className={`rounded-full px-3 py-1.5 text-sm font-bold ${accent}`}>
            {skill}
          </span>
        ))}
      </div>
    </div>
  );
}

type PreparationSectionProps = IconTitleProps & {
  items: { focus: string; actions: string[] }[];
};

function PreparationSection({ icon, eyebrow, title, items }: PreparationSectionProps) {
  return (
    <section className="glass-card rounded-3xl p-6">
      <SectionTitle icon={icon} eyebrow={eyebrow} title={title} />
      <div className="mt-5 space-y-4">
        {items.map((item) => (
          <article key={item.focus} className="rounded-2xl bg-white p-4 ring-1 ring-slate-100">
            <h4 className="font-bold text-slate-950">{item.focus}</h4>
            <ul className="mt-3 space-y-2 text-sm text-slate-600">
              {item.actions.map((action) => (
                <li key={action} className="flex gap-2">
                  <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-blue-500" />
                  {action}
                </li>
              ))}
            </ul>
          </article>
        ))}
      </div>
    </section>
  );
}
