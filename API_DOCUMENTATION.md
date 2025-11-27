# Ingestion Service API - Integration Tests

Complete API documentation for the Ingestion Service using ngrok public URL.

## Base URL
```
https://darby-synecological-arvilla.ngrok-free.dev
```

## Required Headers
All requests should include:
```
ngrok-skip-browser-warning: true
```

---

## 1. Generate Embedding

**Endpoint**: `POST /embed`

**Description**: Generates a 384-dimensional vector embedding for a single text query.

**Request**:
```bash
curl -X POST https://darby-synecological-arvilla.ngrok-free.dev/embed \
  -H "Content-Type: application/json" \
  -H "ngrok-skip-browser-warning: true" \
  -d '{
    "text": "What is machine learning?"
  }'
```

**Request Body**:
```json
{
  "text": "What is machine learning?"
}
```

**Response** (200 OK):
```json
{
  "vector": [
    -0.094,
    0.073,
    -0.035,
    ...
  ]
}
```

---

## 2. Process Raw Text

**Endpoint**: `POST /process/text`

**Description**: Processes raw text, chunks it into 500-char blocks with 50-char overlap, and generates embeddings.

**Request**:
```bash
curl -X POST https://darby-synecological-arvilla.ngrok-free.dev/process/text \
  -H "Content-Type: application/json" \
  -H "ngrok-skip-browser-warning: true" \
  -d '{
    "text": "This is a long text that will be chunked by the service. It should be split into 500 character blocks with overlap."
  }'
```

**Request Body**:
```json
{
  "text": "This is a long text that will be chunked by the service. It should be split into 500 character blocks with overlap."
}
```

**Response** (200 OK):
```json
{
  "chunks": [
    {
      "text": "This is a long text...",
      "vector": [-0.094, 0.073, ...],
      "metadata": {
        "source": "raw_text",
        "chunk_index": 0
      }
    }
  ]
}
```

---

## 3. Process PDF File

**Endpoint**: `POST /process/file`

**Description**: Accepts a PDF file, extracts text, chunks it, and generates embeddings for each chunk.

**Request**:
```bash
curl -X POST https://darby-synecological-arvilla.ngrok-free.dev/process/file \
  -H "ngrok-skip-browser-warning: true" \
  -F "file=@document.pdf"
```

**Request Body** (form-data):
- `file`: PDF file (use file upload in Postman)

**Response** (200 OK):
```json
{
  "chunks": [
    {
      "text": "DevForge Problem Statement 4: Local AI-Supervised...",
      "vector": [0.010, -0.007, 0.052, ...],
      "metadata": {
        "source": "document.pdf",
        "chunk_index": 0
      }
    },
    {
      "text": "program—such as algorithm implementations, math scripts...",
      "vector": [-0.021, 0.037, -0.020, ...],
      "metadata": {
        "source": "document.pdf",
        "chunk_index": 1
      }
    }
  ]
}
```

---

## Notes

- All vectors are 384-dimensional float arrays
- Text is chunked at 500 characters with 50-character overlap
- The `chunk_index` starts at 0
- Keep the ngrok terminal running for the URL to work
