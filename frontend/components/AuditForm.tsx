"use client";

import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Textarea } from "@/components/ui/textarea";

interface AuditFormProps {
  code: string;
  language: string;
  isLoading: boolean;
  onCodeChange: (value: string) => void;
  onLanguageChange: (value: string) => void;
  onSubmit: (e: React.FormEvent) => void;
}

export function AuditForm({
  code,
  language,
  isLoading,
  onCodeChange,
  onLanguageChange,
  onSubmit,
}: AuditFormProps) {
  return (
    <Card className="border-zinc-200 bg-white dark:border-zinc-800 dark:bg-zinc-950">
      <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-4">
        <CardTitle className="text-base font-medium tracking-tight text-zinc-900 dark:text-zinc-100">
          Source Code
        </CardTitle>

        <Select
          value={language}
          onValueChange={(value) => {
            if (value !== null) {
              onLanguageChange(value);
            }
          }}
        >
          <SelectTrigger className="w-37.5 border-zinc-200 text-xs dark:border-zinc-800">
            <SelectValue placeholder="Language" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="python">Python</SelectItem>
            <SelectItem value="javascript">JavaScript</SelectItem>
            <SelectItem value="typescript">TypeScript</SelectItem>
            <SelectItem value="sql">SQL</SelectItem>
          </SelectContent>
        </Select>
      </CardHeader>

      <CardContent>
        <form onSubmit={onSubmit} className="space-y-4">
          <Textarea
            value={code}
            onChange={(e) => onCodeChange(e.target.value)}
            placeholder="Paste your API handler or code snippet here..."
            className="min-h-75 resize-y border-zinc-200 bg-zinc-50 font-mono text-sm leading-relaxed text-zinc-900 placeholder:text-zinc-400 focus-visible:ring-zinc-400 dark:border-zinc-800 dark:bg-zinc-900 dark:text-zinc-100"
          />

          <div className="flex items-center justify-end">
            <Button
              type="submit"
              disabled={isLoading || !code.trim()}
              className="bg-zinc-900 text-zinc-50 hover:bg-zinc-800 dark:bg-zinc-100 dark:text-zinc-900 dark:hover:bg-zinc-200"
            >
              {isLoading ? "Auditing..." : "Run Security Audit"}
            </Button>
          </div>
        </form>
      </CardContent>
    </Card>
  );
}