# TraceCaption

Import two category/percent exports. Align labels before scoring ranking phrases against ten examples using nearest-neighbour cosine similarity. A grammar filter and deterministic checks reject ties and unsupported statements. Only simple English extrema with single-token labels are supported.

[Open the demo](https://tracecaption-vicky2k7.vercel.app)

## Run locally

From the repository root, run `python -m http.server 8000` and open the printed address. Use Python 3 and Node 24 for the relevant commands. Vercel dev requires Vercel authentication. No secrets belong in source control.

## Data and limits

The examples are fictional. Save on device uses IndexedDB. Restore recalculates the inputs. Delete saved records on shared machines. No cross-device account sync. 

## Browser checks

Install Python Playwright, run `python -m playwright install chromium`, then `python test.py`. To use another Chromium binary, set CHROME. The test exercises the local core at 375 and 1280 pixels. External services require separate testing.

## Review portability
Save on device, then use Backup JSON on a saved review. Import on another device using the file chooser under Saved reviews. Only the two core inputs are included. Results are recalculated. No API responses, publication keys or supplemental controls are transferred. Treat exports as private. Deleting a local record does not remove downloads.

## Free on-device generation and optional storage

Select Prepare evidence, review it, then Generate with free AI. This uses a browser worker, Transformers.js 3.8.1 and SmolLM2-135M-Instruct MHA Q4 (https://huggingface.co/onnx-community/SmolLM2-135M-Instruct-ONNX-MHA). About 205 MB downloads initially. No model API credentials. Use HTTPS or localhost, not a file URL. The download hosts see network metadata. The model is small and may invent details. Never rely on a draft for a decision. Quick draft falls back to a labelled template if browser AI is absent.

EditionRelay hosts the shared snapshot endpoint. Private recovery codes contain an AES-GCM key and deletion capability. Keep the code private. No account recovery or expiry. New encrypted snapshots go to Supabase. Authentication uses possession of the random recovery code, without personal accounts. The server and recovery token must both pass PostgreSQL row security checks. Old codes use the original private Blob store. For a separate deployment replace the placeholder in EditionRelay/schema.sql with the SHA256 hex digest of a new random server secret, apply once in a fresh project and set SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY and SNAPSHOT_ACCESS (the secret) on the server. Update the allowed origins and shared API URL. Do not expose credentials. Use synthetic examples only. Local integration tests use fixtures. This is an AI-assisted prototype, not a verified institutional deployment.
