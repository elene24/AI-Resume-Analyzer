import { Candidate } from "@/types/candidate";
import { ScoreRing } from "./ScoreRing";
import { Button } from "@/components/ui/button";
import { X, CheckCircle2, AlertCircle, FileText } from "lucide-react";
import { motion, AnimatePresence } from "framer-motion";

interface CandidateDetailsPanelProps {
  candidate: Candidate | null;
  onClose: () => void;
}

export function CandidateDetailsPanel({ candidate, onClose }: CandidateDetailsPanelProps) {
  return (
    <AnimatePresence>
      {candidate && (
        <>
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-foreground/10 backdrop-blur-sm z-40 lg:hidden"
            onClick={onClose}
          />
          
          {/* Panel */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            exit={{ opacity: 0, x: 20 }}
            transition={{ type: "spring", damping: 25, stiffness: 300 }}
            className="fixed right-0 top-0 h-full w-full sm:w-[400px] lg:relative lg:w-[380px] bg-card border-l border-border shadow-panel z-50 overflow-y-auto"
          >
            {/* Header */}
            <div className="sticky top-0 bg-card border-b border-border p-4 flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="flex items-center justify-center w-8 h-8 rounded-lg bg-primary/10">
                  <FileText className="w-4 h-4 text-primary" />
                </div>
                <h3 className="font-semibold text-foreground">Candidate Details</h3>
              </div>
              <Button variant="ghost" size="icon" onClick={onClose} className="h-8 w-8">
                <X className="w-4 h-4" />
              </Button>
            </div>

            {/* Content */}
            <div className="p-6 space-y-6">
              {/* Candidate Info */}
              <div className="text-center">
                <div className="flex justify-center mb-4">
                  <ScoreRing score={candidate.match_score} size="lg" />
                </div>
                <h2 className="text-xl font-semibold text-foreground">{candidate.candidate_name}</h2>
                <p className="text-sm text-muted-foreground">{candidate.fileName}</p>
              </div>

              {/* Skills */}
              <div>
                <h4 className="text-sm font-medium text-foreground mb-3">Top Skills</h4>
                <div className="flex flex-wrap gap-2">
                  {candidate.top_skills.map((skill, index) => (
                    <span key={index} className="skill-tag">
                      {skill}
                    </span>
                  ))}
                </div>
              </div>

              {/* Strengths */}
              <div>
                <div className="flex items-center gap-2 mb-3">
                  <CheckCircle2 className="w-4 h-4 text-success" />
                  <h4 className="text-sm font-medium text-foreground">Strengths</h4>
                </div>
                <ul className="space-y-2">
                  {candidate.analysis.strengths.map((strength, index) => (
                    <motion.li
                      key={index}
                      initial={{ opacity: 0, x: -10 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ delay: index * 0.05 }}
                      className="flex items-start gap-2 text-sm text-foreground"
                    >
                      <span className="w-1.5 h-1.5 rounded-full bg-success mt-1.5 shrink-0" />
                      {strength}
                    </motion.li>
                  ))}
                </ul>
              </div>

              {/* Gaps / Missing Skills */}
              <div>
                <div className="flex items-center gap-2 mb-3">
                  <AlertCircle className="w-4 h-4 text-warning" />
                  <h4 className="text-sm font-medium text-foreground">Missing Skills</h4>
                </div>
                <ul className="space-y-2">
                  {candidate.analysis.gaps.map((gap, index) => (
                    <motion.li
                      key={index}
                      initial={{ opacity: 0, x: -10 }}
                      animate={{ opacity: 1, x: 0 }}
                      transition={{ delay: index * 0.05 }}
                      className="flex items-start gap-2 text-sm text-foreground"
                    >
                      <span className="w-1.5 h-1.5 rounded-full bg-warning mt-1.5 shrink-0" />
                      {gap}
                    </motion.li>
                  ))}
                </ul>
              </div>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
