export type StudentProfile = {
  name: string;
  degree: string;
  year_of_study: string;
  current_skills: string[];
  interests: string[];
  target_career_role: string;
};

export type Student = StudentProfile & {
  id: number;
  created_at: string;
};

export type SkillGapItem = {
  skill: string;
  current_level: number;
  target_level: number;
  priority: "High" | "Medium" | "Low" | string;
  reason: string;
};

export type LearningMilestone = {
  phase: string;
  duration: string;
  title: string;
  outcomes: string[];
  resources: string[];
};

export type ProjectRecommendation = {
  title: string;
  difficulty: string;
  description: string;
  skills_practiced: string[];
  portfolio_outcome: string;
};

export type CertificationRecommendation = {
  name: string;
  provider: string;
  rationale: string;
  priority: string;
};

export type PreparationPlan = {
  focus: string;
  actions: string[];
};

export type RoadmapContent = {
  summary: string;
  skill_gap_analysis: SkillGapItem[];
  required_technical_skills: string[];
  required_soft_skills: string[];
  learning_timeline: LearningMilestone[];
  project_recommendations: ProjectRecommendation[];
  certification_recommendations: CertificationRecommendation[];
  internship_preparation: PreparationPlan[];
  interview_preparation_plan: PreparationPlan[];
  missing_skills: string[];
};

export type SkillProgress = {
  skill: string;
  progress: number;
};

export type RoadmapResponse = {
  id: number;
  student: Student;
  career_role: string;
  readiness_score: number;
  content: RoadmapContent;
  progress: SkillProgress[];
  created_at: string;
};
