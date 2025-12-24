export interface CandidateAnalysis {
  strengths: string[];
  gaps: string[];
}

export interface Candidate {
  id: string;
  candidate_name: string;
  match_score: number;
  top_skills: string[];
  analysis: CandidateAnalysis;
  fileName: string;
}

export interface PendingResume {
  id: string;
  file: File;
  name: string;
}

export interface AnalysisProgress {
  current: number;
  total: number;
  isAnalyzing: boolean;
}
