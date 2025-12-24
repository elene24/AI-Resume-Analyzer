import { Candidate } from "@/types/candidate";
import { ScoreRing } from "./ScoreRing";
import { Button } from "@/components/ui/button";
import { Trash2, ChevronRight, Users } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";

interface CandidateTableProps {
  candidates: Candidate[];
  onSelectCandidate: (candidate: Candidate) => void;
  onDeleteCandidate: (id: string) => void;
  selectedCandidateId?: string;
}

export function CandidateTable({ 
  candidates, 
  onSelectCandidate, 
  onDeleteCandidate,
  selectedCandidateId 
}: CandidateTableProps) {
  if (candidates.length === 0) {
    return (
      <div className="card-elevated p-12 text-center animate-fade-in">
        <div className="flex items-center justify-center w-16 h-16 rounded-full bg-muted mx-auto mb-4">
          <Users className="w-8 h-8 text-muted-foreground" />
        </div>
        <h3 className="text-lg font-semibold text-foreground mb-2">No Candidates Yet</h3>
        <p className="text-sm text-muted-foreground max-w-md mx-auto">
          Upload resumes and click "Analyze Batch" to see candidate results here
        </p>
      </div>
    );
  }

  return (
    <div className="card-elevated overflow-hidden animate-fade-in">
      <div className="p-4 border-b border-border">
        <div className="flex items-center gap-3">
          <div className="flex items-center justify-center w-10 h-10 rounded-lg bg-primary/10">
            <Users className="w-5 h-5 text-primary" />
          </div>
          <div>
            <h2 className="text-lg font-semibold text-foreground">All Candidates</h2>
            <p className="text-sm text-muted-foreground">{candidates.length} candidate{candidates.length !== 1 ? 's' : ''} analyzed</p>
          </div>
        </div>
      </div>

      {/* Table Header */}
      <div className="hidden sm:grid sm:grid-cols-12 gap-4 px-6 py-3 bg-muted/50 border-b border-border text-xs font-medium text-muted-foreground uppercase tracking-wider">
        <div className="col-span-4">Candidate</div>
        <div className="col-span-2 text-center">Match</div>
        <div className="col-span-4">Top Skills</div>
        <div className="col-span-2 text-right">Actions</div>
      </div>

      {/* Table Body */}
      <div className="divide-y divide-border">
        <AnimatePresence mode="popLayout">
          {candidates.map((candidate) => (
            <motion.div
              key={candidate.id}
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, x: -20 }}
              className={`grid grid-cols-1 sm:grid-cols-12 gap-4 px-6 py-4 items-center cursor-pointer transition-colors hover:bg-muted/30 ${
                selectedCandidateId === candidate.id ? "bg-primary/5" : ""
              }`}
              onClick={() => onSelectCandidate(candidate)}
            >
              {/* Candidate Name */}
              <div className="sm:col-span-4">
                <p className="font-medium text-foreground">{candidate.candidate_name}</p>
                <p className="text-xs text-muted-foreground truncate">{candidate.fileName}</p>
              </div>

              {/* Match Score */}
              <div className="sm:col-span-2 flex sm:justify-center">
                <ScoreRing score={candidate.match_score} size="sm" />
              </div>

              {/* Top Skills */}
              <div className="sm:col-span-4 flex flex-wrap gap-1.5">
                {candidate.top_skills.slice(0, 3).map((skill, index) => (
                  <span key={index} className="skill-tag">
                    {skill}
                  </span>
                ))}
                {candidate.top_skills.length > 3 && (
                  <span className="text-xs text-muted-foreground">
                    +{candidate.top_skills.length - 3}
                  </span>
                )}
              </div>

              {/* Actions */}
              <div className="sm:col-span-2 flex items-center justify-end gap-2">
                <Button
                  variant="ghost"
                  size="icon"
                  className="h-8 w-8 text-muted-foreground hover:text-destructive"
                  onClick={(e) => {
                    e.stopPropagation();
                    onDeleteCandidate(candidate.id);
                  }}
                >
                  <Trash2 className="w-4 h-4" />
                </Button>
                <ChevronRight className="w-4 h-4 text-muted-foreground" />
              </div>
            </motion.div>
          ))}
        </AnimatePresence>
      </div>
    </div>
  );
}
