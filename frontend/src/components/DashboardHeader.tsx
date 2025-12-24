import { Sparkles } from "lucide-react";

export function DashboardHeader() {
  return (
    <header className="border-b border-border bg-card/80 backdrop-blur-sm sticky top-0 z-30">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center gap-3">
          <div className="flex items-center justify-center w-10 h-10 rounded-xl bg-primary text-primary-foreground">
            <Sparkles className="w-5 h-5" />
          </div>
          <div>
            <h1 className="text-xl font-semibold text-foreground">AI Resume Analyzer</h1>
            <p className="text-sm text-muted-foreground">Recruiter Dashboard</p>
          </div>
        </div>
      </div>
    </header>
  );
}
