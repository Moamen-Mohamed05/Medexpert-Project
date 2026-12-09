# MedExpert · Milestone 2

A local lab-report extraction and human-verification workflow backed by a database-synchronized SWI-Prolog screening engine. The engine provides preliminary laboratory-reference support only; it does not produce diagnoses.

## Windows setup (PowerShell)

Use Python 3.11 for scanned-image OCR. PaddlePaddle CPU must be installed before PaddleOCR.
Install SWI-Prolog for Windows as well. If it is not on `PATH`, set `SWIPL_PATH` in `backend\.env` to the full path of `swipl.exe` (quote paths containing spaces).

```powershell
cd "C:\Users\Modern Technology\Downloads\prolog_project\backend"
py -3.11 -m venv .venv311
.\.venv311\Scripts\python.exe -m pip install --upgrade pip
.\.venv311\Scripts\python.exe -m pip install paddlepaddle==2.6.2
.\.venv311\Scripts\python.exe -m pip install "paddleocr>=2.7,<3"
.\.venv311\Scripts\python.exe -m pip install -r requirements.txt
.\.venv311\Scripts\python.exe -m uvicorn app.main:app --reload
.\.venv311\Scripts\python.exe -m sample_reports.generate_sample_reports
```

The API is at `http://127.0.0.1:8000`; OpenAPI docs are at `http://127.0.0.1:8000/docs`. Uploaded files remain in the private `backend\storage\uploads` directory. The default SQLite database is created relative to the backend working directory. For PostgreSQL later, change `DATABASE_URL` to a SQLAlchemy URL such as `postgresql+psycopg://user:password@localhost:5432/medexpert`.

On startup, the backend seeds the normalized SQLite disease, test, alias, conversion, and finding tables only when both disease and test catalogs are empty, then regenerates `db_synced_facts.pl` from the live catalog. Existing catalog data is preserved. Catalog reads and each analysis also refresh the Prolog facts so screening uses current database values. Every disease-test mapping is treated as required because the current `disease_tests` schema has no `is_required` column.

The real SWI-Prolog engine is used by default. To explicitly use the contract-only mock adapter for development, add `USE_MOCK_PROLOG=true` to `backend\.env`; remove it or set it to `false` to use SWI-Prolog.

In another PowerShell window:

```powershell
cd "C:\Users\Modern Technology\Downloads\prolog_project\frontend"
npm install
npm run dev
```

Open `http://127.0.0.1:5173`.

## Smoke test

```powershell
cd "C:\Users\Modern Technology\Downloads\prolog_project\backend"
.\.venv311\Scripts\python.exe -m pytest
.\.venv311\Scripts\python.exe tests\generate_sample_reports.py
```

The generated PDF and PNG in `backend\tests\samples` contain synthetic values for local OCR testing. First OCR use may download PaddleOCR model files. Keep those downloads local; don't upload patient documents to the demo.

## API workflow

1. Browse the read-only seed catalog in the **Seed catalog** section, or use `GET /api/v1/catalog`. The API contains grouped reference findings parsed from `app/database/seed_db.py`.
2. `GET /api/v1/diseases` and choose a finding from the normalized database catalog.
3. `POST /api/v1/reports` with multipart field `file`, optional legacy `disease_code` or a JSON/repeated-field `disease_codes` selection, and optional `patient_sex` (`male` or `female`). The first condition is also stored as `disease_code` for legacy clients. Uploads are detected by file content, not filename extension or declared MIME type; PDFs and supported raster images (JPEG, PNG, TIFF, BMP, GIF, WebP, ICO, and JPEG 2000) are accepted up to 15 MB.
4. `POST /api/v1/reports/{id}/ocr` to extract rows from text PDFs or run OCR on scanned PDFs/images. The test mapper uses names and aliases from the full seed catalog.
5. `PATCH /api/v1/reports/{id}/tests/{test_id}` to edit/verify, or `POST /api/v1/reports/{id}/tests` to add a manually reviewed row.
6. `POST /api/v1/reports/{id}/analysis` with a legacy seed finding code such as `{"disease_code":"low_absolute_basophil_count"}`, or `disease_codes` for a multi-condition report. At least one row must be verified; only verified rows are sent to SWI-Prolog. Biological sex is included in patient context and selects matching reference ranges where available. Responses retain the primary condition fields and include per-condition `disease_results`.
7. `GET /api/v1/reports` for history.

The results page shows screening rules, abnormal markers, missing required tests, and an explicit medical disclaimer. A result exactly at a synchronized reference boundary is labeled `borderline`; values outside ranges are `elevated`, missing mapped tests are `incomplete_data`, and otherwise the result is `normal`. Run the Prolog API integration tests with `.\.venv311\Scripts\python.exe -m pytest tests\test_prolog_integration.py -q` and the multi-format API/OCR tests with `.\.venv311\Scripts\python.exe -m pytest tests\test_e2e_pipeline.py -q` from `backend`.

Office documents, archives, and audio/video files are not OCR image inputs; convert them to PDF or a supported image format first.

The optional mock adapter response is labeled `[MOCK ENGINE — AWAITING SWI-PROLOG]` and does not interpret laboratory values. Seed findings and all screening output are preliminary reference support, not clinical recommendations or a definitive medical diagnosis. Scanned-image OCR requires PaddleOCR and its compatible Python runtime; the setup above recommends Python 3.10 or 3.11.

## Deployment configuration

Set `ALLOWED_ORIGINS` in the backend environment to a comma-separated list of the deployed frontend origins. Set `SWIPL_PATH` only when `swipl` is not available on `PATH`; an unavailable configured path falls back to the `swipl` executable on `PATH`. Build the frontend with `VITE_API_URL` set to the API base URL, including `/api/v1` (for example, `https://api.example.com/api/v1`). `VITE_API_BASE_URL` remains supported as a compatibility alias. `DATABASE_URL` is optional when using the default SQLite catalog.
