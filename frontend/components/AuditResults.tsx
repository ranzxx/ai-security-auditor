import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { severityStyles } from "@/lib/severity";
import type { AuditResponse } from "@/types/audit";

interface AuditResultsProps {
  result: AuditResponse;
}

export function AuditResults({ result }: AuditResultsProps) {
  return (
    <div className="space-y-4">
      <Card className="border-zinc-200 bg-white dark:border-zinc-800 dark:bg-zinc-950">
        <CardHeader className="pb-2">
          <CardTitle className="text-sm font-medium uppercase tracking-wider text-zinc-500">
            Executive Summary
          </CardTitle>
        </CardHeader>
        <CardContent>
          <p className="text-sm leading-relaxed text-zinc-800 dark:text-zinc-200">
            {result.summary}
          </p>
        </CardContent>
      </Card>

      {result.findings.length === 0 ? (
        <Card className="border-zinc-200 bg-white dark:border-zinc-800 dark:bg-zinc-950">
          <CardContent className="py-8 text-center text-sm text-zinc-500">
            No vulnerabilities detected in this snippet.
          </CardContent>
        </Card>
      ) : (
        <div className="space-y-3">
          {result.findings.map((finding, index) => (
            <Card
              key={`${finding.title}-${index}`}
              className="border-zinc-200 bg-white dark:border-zinc-800 dark:bg-zinc-950"
            >
              <CardHeader className="flex flex-row items-start justify-between gap-4 space-y-0 pb-3">
                <div className="space-y-1">
                  <CardTitle className="text-base font-medium text-zinc-900 dark:text-zinc-100">
                    {finding.title}
                  </CardTitle>
                  {finding.line !== null && (
                    <p className="font-mono text-xs text-zinc-500">
                      Line {finding.line}
                    </p>
                  )}
                </div>

                <Badge
                  variant="outline"
                  className={`shrink-0 uppercase ${severityStyles[finding.severity]}`}
                >
                  {finding.severity}
                </Badge>
              </CardHeader>

              <CardContent className="space-y-3 text-sm">
                <p className="leading-relaxed text-zinc-600 dark:text-zinc-400">
                  {finding.description}
                </p>

                <div className="rounded-md border border-zinc-200 bg-zinc-50 p-3 dark:border-zinc-800 dark:bg-zinc-900">
                  <p className="mb-1 text-xs font-medium uppercase tracking-wider text-zinc-500">
                    Recommendation
                  </p>
                  <p className="leading-relaxed text-zinc-800 dark:text-zinc-200">
                    {finding.recommendation}
                  </p>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}