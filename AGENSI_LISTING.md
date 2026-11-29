# Agensi listing readiness

## Suggested listing

**Name:** DocuMind AI Invoice Intelligence

**Summary:** Securely upload an invoice and receive OCR text plus validated structured invoice data through a FastAPI and React workflow.

**Capabilities:** PDF/PNG/JPG/JPEG validation, OCR, structured LLM extraction, confidence scores, arithmetic warnings, corrections, search, CSV/XLSX export, and deletion.

## Required deployment configuration

Set `ENVIRONMENT=production`, `ENABLE_AUTH=true`, a random `SECRET_KEY` of at least 32 characters, a separate random `API_KEY` of at least 32 characters, the OpenRouter key, database URL, CORS origins, and private Supabase Storage credentials when using hosted storage.

Clients must send `X-API-Key` on invoice API requests. Never expose that key to a browser bundle or public repository.

## Safety and limitations

Invoice extraction is probabilistic and requires human review. Do not upload documents unless the operator has the right to process them. OCR text and extracted fields may contain sensitive financial or personal data. Configure retention and deletion policies for the database and storage provider.

## Release checks

- Backend source compiles.
- Frontend tests and production build pass.
- Production configuration fails closed when credentials are missing.
- Invoice routes reject requests without a valid API key.
- Production API documentation is disabled.
- Supabase service-role credentials remain backend-only.
