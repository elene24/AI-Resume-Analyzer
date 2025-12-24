import { useState, useCallback } from "react";
import { DashboardHeader } from "@/components/DashboardHeader";
import { JobDescriptionInput } from "@/components/JobDescriptionInput";
import { ResumeUploader } from "@/components/ResumeUploader";
import { AnalyzeButton } from "@/components/AnalyzeButton";
import { CandidateTable } from "@/components/CandidateTable";
import { CandidateDetailsPanel } from "@/components/CandidateDetailsPanel";
import { Candidate, PendingResume, AnalysisProgress } from "@/types/candidate";
import { useToast } from "@/hooks/use-toast";

const Index = () => {
  const [jobDescription, setJobDescription] = useState("");
  const [pendingResumes, setPendingResumes] = useState<PendingResume[]>([]);
  const [candidates, setCandidates] = useState<Candidate[]>([]);
  const [selectedCandidate, setSelectedCandidate] = useState<Candidate | null>(null);
  const [progress, setProgress] = useState<AnalysisProgress>({
    current: 0,
    total: 0,
    isAnalyzing: false,
  });
  const { toast } = useToast();

  const handleAddResumes = useCallback((newResumes: PendingResume[]) => {
    setPendingResumes((prev) => [...prev, ...newResumes]);
  }, []);

  const handleRemoveResume = useCallback((id: string) => {
    setPendingResumes((prev) => prev.filter((r) => r.id !== id));
  }, []);

  const handleDeleteCandidate = useCallback((id: string) => {
    setCandidates((prev) => prev.filter((c) => c.id !== id));
    if (selectedCandidate?.id === id) {
      setSelectedCandidate(null);
    }
  }, [selectedCandidate]);

  const readFileAsText = (file: File): Promise<string> => {
    return new Promise((resolve, reject) => {
      const reader = new FileReader();
      reader.onload = () => resolve(reader.result as string);
      reader.onerror = () => reject(new Error("Failed to read file"));
      reader.readAsText(file);
    });
  };

  const analyzeResume = async (resume: PendingResume): Promise<Candidate | null> => {
    try {
      const resumeText = await readFileAsText(resume.file);
      
      const formData = new FormData();
      formData.append("resume_text", resumeText);
      formData.append("job_description", jobDescription);

      const response = await fetch("http://127.0.0.1:8000/analyze", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error(`Analysis failed for ${resume.name}`);
      }

      const data = await response.json();
      
      return {
        id: crypto.randomUUID(),
        candidate_name: data.candidate_name || resume.name.replace(/\.[^/.]+$/, ""),
        match_score: data.match_score || 0,
        top_skills: data.top_skills || [],
        analysis: {
          strengths: data.analysis?.strengths || [],
          gaps: data.analysis?.gaps || [],
        },
        fileName: resume.name,
      };
    } catch (error) {
      console.error(`Error analyzing ${resume.name}:`, error);
      toast({
        title: "Analysis Error",
        description: `Failed to analyze ${resume.name}. Please ensure your backend is running.`,
        variant: "destructive",
      });
      return null;
    }
  };

  const handleAnalyzeBatch = async () => {
    if (!jobDescription.trim() || pendingResumes.length === 0) return;

    setProgress({
      current: 0,
      total: pendingResumes.length,
      isAnalyzing: true,
    });

    for (let i = 0; i < pendingResumes.length; i++) {
      setProgress((prev) => ({ ...prev, current: i + 1 }));
      
      const candidate = await analyzeResume(pendingResumes[i]);
      if (candidate) {
        setCandidates((prev) => [...prev, candidate]);
      }
    }

    setProgress({ current: 0, total: 0, isAnalyzing: false });
    setPendingResumes([]);
    
    toast({
      title: "Analysis Complete",
      description: `Successfully analyzed ${pendingResumes.length} resume(s).`,
    });
  };

  const isAnalyzeDisabled = !jobDescription.trim() || pendingResumes.length === 0;

  return (
    <div className="min-h-screen bg-background">
      <DashboardHeader />

      <main className="container mx-auto px-4 py-8">
        <div className="flex flex-col lg:flex-row gap-6">
          {/* Main Content */}
          <div className={`flex-1 space-y-6 transition-all ${selectedCandidate ? 'lg:max-w-[calc(100%-400px)]' : ''}`}>
            {/* Input Section */}
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <JobDescriptionInput value={jobDescription} onChange={setJobDescription} />
              <ResumeUploader
                pendingResumes={pendingResumes}
                onAddResumes={handleAddResumes}
                onRemoveResume={handleRemoveResume}
              />
            </div>

            {/* Analyze Button */}
            <div className="flex justify-center py-4">
              <AnalyzeButton
                disabled={isAnalyzeDisabled}
                progress={progress}
                onAnalyze={handleAnalyzeBatch}
              />
            </div>

            {/* Candidates Table */}
            <CandidateTable
              candidates={candidates}
              onSelectCandidate={setSelectedCandidate}
              onDeleteCandidate={handleDeleteCandidate}
              selectedCandidateId={selectedCandidate?.id}
            />
          </div>

          {/* Details Panel */}
          <CandidateDetailsPanel
            candidate={selectedCandidate}
            onClose={() => setSelectedCandidate(null)}
          />
        </div>
      </main>
    </div>
  );
};

export default Index;
