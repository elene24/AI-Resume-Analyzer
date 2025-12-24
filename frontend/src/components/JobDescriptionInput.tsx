import { Textarea } from "@/components/ui/textarea";
import { Briefcase } from "lucide-react";

interface JobDescriptionInputProps {
  value: string;
  onChange: (value: string) => void;
}

export function JobDescriptionInput({ value, onChange }: JobDescriptionInputProps) {
  return (
    <div className="card-elevated p-6 animate-fade-in">
      <div className="flex items-center gap-3 mb-4">
        <div className="flex items-center justify-center w-10 h-10 rounded-lg bg-primary/10">
          <Briefcase className="w-5 h-5 text-primary" />
        </div>
        <div>
          <h2 className="text-lg font-semibold text-foreground">Job Description</h2>
          <p className="text-sm text-muted-foreground">Paste the job requirements to match candidates against</p>
        </div>
      </div>
      <Textarea
        placeholder="Enter the job description, required skills, and qualifications..."
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className="min-h-[160px] resize-none bg-background border-border focus:ring-2 focus:ring-primary/20 transition-all"
      />
      <div className="mt-3 flex items-center justify-between">
        <span className="text-xs text-muted-foreground">
          {value.length > 0 ? `${value.split(/\s+/).filter(Boolean).length} words` : "No content yet"}
        </span>
        {value.length > 0 && (
          <span className="text-xs text-success font-medium">Ready for analysis</span>
        )}
      </div>
    </div>
  );
}
