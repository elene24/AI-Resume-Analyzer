import { Button } from "@/components/ui/button";
import { Sparkles, Loader2 } from "lucide-react";
import { AnalysisProgress } from "@/types/candidate";

interface AnalyzeButtonProps {
  disabled: boolean;
  progress: AnalysisProgress;
  onAnalyze: () => void;
}

export function AnalyzeButton({ disabled, progress, onAnalyze }: AnalyzeButtonProps) {
  return (
    <div className="flex flex-col items-center gap-3">
      <Button
        variant="analyze"
        size="xl"
        disabled={disabled || progress.isAnalyzing}
        onClick={onAnalyze}
        className="w-full sm:w-auto min-w-[280px]"
      >
        {progress.isAnalyzing ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin" />
            <span>Analyzing {progress.current} of {progress.total}...</span>
          </>
        ) : (
          <>
            <Sparkles className="w-5 h-5" />
            <span>Analyze Batch</span>
          </>
        )}
      </Button>
      {disabled && !progress.isAnalyzing && (
        <p className="text-sm text-muted-foreground text-center">
          Add a job description and at least one resume to begin
        </p>
      )}
    </div>
  );
}
