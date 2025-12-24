import { useCallback, useState } from "react";
import { Upload, FileText, X } from "lucide-react";
import { PendingResume } from "@/types/candidate";
import { Button } from "@/components/ui/button";
import { motion, AnimatePresence } from "framer-motion";

interface ResumeUploaderProps {
  pendingResumes: PendingResume[];
  onAddResumes: (resumes: PendingResume[]) => void;
  onRemoveResume: (id: string) => void;
}

export function ResumeUploader({ pendingResumes, onAddResumes, onRemoveResume }: ResumeUploaderProps) {
  const [isDragActive, setIsDragActive] = useState(false);

  const handleFiles = useCallback((files: FileList | null) => {
    if (!files) return;
    
    const newResumes: PendingResume[] = Array.from(files)
      .filter(file => file.type === "application/pdf" || file.type === "text/plain" || file.name.endsWith('.txt') || file.name.endsWith('.pdf'))
      .map(file => ({
        id: crypto.randomUUID(),
        file,
        name: file.name,
      }));
    
    if (newResumes.length > 0) {
      onAddResumes(newResumes);
    }
  }, [onAddResumes]);

  const handleDragOver = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragActive(true);
  }, []);

  const handleDragLeave = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragActive(false);
  }, []);

  const handleDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setIsDragActive(false);
    handleFiles(e.dataTransfer.files);
  }, [handleFiles]);

  const handleFileInput = useCallback((e: React.ChangeEvent<HTMLInputElement>) => {
    handleFiles(e.target.files);
    e.target.value = "";
  }, [handleFiles]);

  return (
    <div className="card-elevated p-6 animate-fade-in">
      <div className="flex items-center gap-3 mb-4">
        <div className="flex items-center justify-center w-10 h-10 rounded-lg bg-primary/10">
          <Upload className="w-5 h-5 text-primary" />
        </div>
        <div>
          <h2 className="text-lg font-semibold text-foreground">Resume Upload</h2>
          <p className="text-sm text-muted-foreground">Upload PDF or TXT files to the staging queue</p>
        </div>
      </div>

      {/* Drop Zone */}
      <label
        className={`drop-zone flex flex-col items-center justify-center p-8 cursor-pointer ${
          isDragActive ? "drop-zone-active" : "hover:border-primary/50 hover:bg-muted/30"
        }`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
      >
        <input
          type="file"
          multiple
          accept=".pdf,.txt"
          onChange={handleFileInput}
          className="hidden"
        />
        <div className={`w-12 h-12 rounded-full flex items-center justify-center mb-3 transition-colors ${
          isDragActive ? "bg-primary/20" : "bg-muted"
        }`}>
          <Upload className={`w-6 h-6 transition-colors ${isDragActive ? "text-primary" : "text-muted-foreground"}`} />
        </div>
        <span className="text-sm font-medium text-foreground">
          {isDragActive ? "Drop files here" : "Drag & drop resumes here"}
        </span>
        <span className="text-xs text-muted-foreground mt-1">or click to browse</span>
      </label>

      {/* Pending Queue */}
      {pendingResumes.length > 0 && (
        <div className="mt-4">
          <div className="flex items-center justify-between mb-3">
            <span className="text-sm font-medium text-foreground">
              Staging Queue ({pendingResumes.length} file{pendingResumes.length !== 1 ? 's' : ''})
            </span>
            <span className="text-xs text-muted-foreground">Ready for batch analysis</span>
          </div>
          <div className="space-y-2 max-h-48 overflow-y-auto">
            <AnimatePresence mode="popLayout">
              {pendingResumes.map((resume) => (
                <motion.div
                  key={resume.id}
                  initial={{ opacity: 0, y: -10 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, x: -20 }}
                  className="flex items-center justify-between p-3 bg-muted/50 rounded-lg border border-border"
                >
                  <div className="flex items-center gap-3">
                    <FileText className="w-4 h-4 text-primary" />
                    <span className="text-sm text-foreground truncate max-w-[200px]">
                      {resume.name}
                    </span>
                  </div>
                  <Button
                    variant="ghost"
                    size="icon"
                    className="h-8 w-8 text-muted-foreground hover:text-destructive"
                    onClick={() => onRemoveResume(resume.id)}
                  >
                    <X className="w-4 h-4" />
                  </Button>
                </motion.div>
              ))}
            </AnimatePresence>
          </div>
        </div>
      )}
    </div>
  );
}
