export interface AuditRequest {
    code: string
    language: string
}

export interface Finding {
    severity: "high" | "medium" | "low" | "info"
    title: string
    line: number | null
    description: string
    recommendation: string
}

export interface AuditResponse {
    summary: string
    findings: Finding[]
}