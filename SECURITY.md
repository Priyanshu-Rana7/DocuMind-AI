# Security model

DocuMind AI Invoice Intelligence processes sensitive invoice documents. Production deployments must use HTTPS, a private Supabase Storage bucket, a strong `SECRET_KEY`, and a separate strong `API_KEY`.

All invoice endpoints require the `X-API-Key` header. Keep this key in a server-side secret manager; never ship it in frontend JavaScript, `VITE_*` variables, logs, or support screenshots.

Uploaded files and extracted OCR text may contain personal and financial information. Operators are responsible for retention, deletion, access control, provider terms, and regional privacy obligations.

Report suspected vulnerabilities privately to the project maintainer. Do not include live credentials or customer documents in a report.
