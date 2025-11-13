# QuillSpace API Reference

Base URL: `http://localhost:8000` (development)

All API v1 endpoints are prefixed with `/api/v1`

## Authentication

Include these headers in all requests:
- `X-User-Id`: User identifier (optional, defaults to "user_demo")
- `X-User-Tier`: User tier (optional, defaults to "TRIAL")

---

## Health Check

### GET /health

Health check endpoint.

**Response:**
```json
{
  "status": "ok",
  "service": "quillspace",
  "version": "0.1.0"
}
```

---

## Documents

### POST /api/v1/documents

Create a new document.

**Request Body:**
```json
{
  "title": "string (required, max 500 chars)",
  "content": "string (optional, default: '')"
}
```

**Response:** `201 Created`
```json
{
  "id": "uuid",
  "user_id": "string",
  "title": "string",
  "content": "string",
  "created_at": "datetime",
  "updated_at": "datetime",
  "last_saved_at": "datetime"
}
```

---

### GET /api/v1/documents

List documents for the current user.

**Query Parameters:**
- `limit` (integer, default: 20, max: 100) - Number of documents per page
- `offset` (integer, default: 0) - Number of documents to skip

**Response:** `200 OK`
```json
{
  "items": [
    {
      "id": "uuid",
      "user_id": "string",
      "title": "string",
      "created_at": "datetime",
      "updated_at": "datetime"
    }
  ],
  "total": 42,
  "limit": 20,
  "offset": 0
}
```

---

### GET /api/v1/documents/{document_id}

Get a specific document.

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "user_id": "string",
  "title": "string",
  "content": "string",
  "created_at": "datetime",
  "updated_at": "datetime",
  "last_saved_at": "datetime"
}
```

**Errors:**
- `404 Not Found` - Document not found or not owned by user

---

### PUT /api/v1/documents/{document_id}

Update a document.

**Request Body:**
```json
{
  "title": "string (optional)",
  "content": "string (optional)",
  "autosave": false
}
```

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "user_id": "string",
  "title": "string",
  "content": "string",
  "created_at": "datetime",
  "updated_at": "datetime",
  "last_saved_at": "datetime"
}
```

**Notes:**
- If `autosave` is `true`, `last_saved_at` will be updated to current time
- `updated_at` is always updated

---

### DELETE /api/v1/documents/{document_id}

Delete a document.

**Response:** `204 No Content`

**Errors:**
- `404 Not Found` - Document not found or not owned by user

---

## Versions

### POST /api/v1/documents/{document_id}/versions

Create a version snapshot of the current document state.

**Request Body:**
```json
{
  "summary": "string (optional, max 1000 chars)"
}
```

**Response:** `201 Created`
```json
{
  "id": "uuid",
  "document_id": "uuid",
  "version_index": 1,
  "title": "string",
  "content": "string",
  "summary": "string or null",
  "created_at": "datetime"
}
```

---

### GET /api/v1/documents/{document_id}/versions

List all versions for a document.

**Response:** `200 OK`
```json
[
  {
    "id": "uuid",
    "document_id": "uuid",
    "version_index": 2,
    "summary": "string or null",
    "created_at": "datetime"
  }
]
```

---

### GET /api/v1/documents/{document_id}/versions/{version_id}

Get a specific version with full content.

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "document_id": "uuid",
  "version_index": 1,
  "title": "string",
  "content": "string",
  "summary": "string or null",
  "created_at": "datetime"
}
```

---

### POST /api/v1/documents/{document_id}/versions/{version_id}/restore

Restore document to a specific version.

**Response:** `200 OK`
```json
{
  "id": "uuid",
  "user_id": "string",
  "title": "string",
  "content": "string",
  "created_at": "datetime",
  "updated_at": "datetime",
  "last_saved_at": "datetime"
}
```

**Notes:**
- Automatically creates a snapshot of current state before restoring

---

## AI Operations

### POST /api/v1/ai/rewrite

Rewrite text with optional instructions.

**Request Body:**
```json
{
  "text": "string (required)",
  "instructions": "string (optional)",
  "mode": "string (optional)"
}
```

**Response:** `200 OK`
```json
{
  "original_text": "string",
  "rewritten_text": "string",
  "mode": "string or null",
  "metadata": {}
}
```

---

### POST /api/v1/ai/expand

Expand text with additional context.

**Request Body:**
```json
{
  "text": "string (required)",
  "instructions": "string (optional)"
}
```

**Response:** `200 OK`
```json
{
  "original_text": "string",
  "expanded_text": "string",
  "metadata": {}
}
```

---

### POST /api/v1/ai/shorten

Shorten text while preserving key points.

**Request Body:**
```json
{
  "text": "string (required)"
}
```

**Response:** `200 OK`
```json
{
  "original_text": "string",
  "shortened_text": "string",
  "metadata": {}
}
```

---

### POST /api/v1/ai/outline

Generate an outline from text or goal.

**Request Body:**
```json
{
  "text": "string (optional)",
  "goal": "string (optional)"
}
```

**Response:** `200 OK`
```json
{
  "items": [
    {
      "level": 1,
      "text": "string",
      "children": []
    }
  ],
  "metadata": {}
}
```

---

### POST /api/v1/ai/plan

Generate a step-by-step plan.

**Request Body:**
```json
{
  "goal": "string (required)",
  "context": "string (optional)"
}
```

**Response:** `200 OK`
```json
{
  "goal": "string",
  "steps": [
    {
      "step": 1,
      "description": "string",
      "details": "string or null"
    }
  ],
  "metadata": {}
}
```

---

### POST /api/v1/ai/score

Score text on multiple dimensions.

**Request Body:**
```json
{
  "text": "string (required)"
}
```

**Response:** `200 OK`
```json
{
  "clarity": 85.5,
  "tone": 78.2,
  "persuasion": 82.0,
  "overall": 81.9,
  "metadata": {}
}
```

**Notes:**
- All scores are in range 0-100

---

### POST /api/v1/ai/edit-pass

Perform specialized editing pass.

**Request Body:**
```json
{
  "text": "string (required)",
  "mode": "grammar|persuasion|defence|pitch"
}
```

**Response:** `200 OK`
```json
{
  "original_text": "string",
  "edited_text": "string",
  "mode": "string",
  "metadata": {}
}
```

**Modes:**
- `grammar` - Fix grammar and spelling
- `persuasion` - Optimize for persuasive writing
- `defence` - Strengthen defensive arguments
- `pitch` - Optimize for pitch/sales writing

---

## Exports

### POST /api/v1/exports/pdf

Export document to PDF format.

**Request Body:**
```json
{
  "document_id": "uuid (required)"
}
```

**Response:** `200 OK`
```json
{
  "content_base64": "string (base64-encoded PDF)"
}
```

---

### POST /api/v1/exports/docx

Export document to DOCX format.

**Request Body:**
```json
{
  "document_id": "uuid (required)"
}
```

**Response:** `200 OK`
```json
{
  "content_base64": "string (base64-encoded DOCX)"
}
```

---

## User

### GET /api/v1/me

Get current user information.

**Response:** `200 OK`
```json
{
  "user_id": "string",
  "tier": "string",
  "style_profile": {}
}
```

---

### PUT /api/v1/me/style-profile

Update user's style profile.

**Request Body:**
```json
{
  "style_profile": {
    "tone": "professional",
    "verbosity": "concise",
    "custom_key": "custom_value"
  }
}
```

**Response:** `200 OK`
```json
{
  "user_id": "string",
  "style_profile": {}
}
```

**Notes:**
- Style profile is a free-form JSON object
- Used by AI operations for personalization

---

## Error Responses

All endpoints may return these error responses:

**400 Bad Request**
```json
{
  "detail": "Validation error message"
}
```

**404 Not Found**
```json
{
  "detail": "Resource not found"
}
```

**422 Unprocessable Entity**
```json
{
  "detail": [
    {
      "loc": ["body", "field"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

**500 Internal Server Error**
```json
{
  "detail": "Internal server error"
}
```

---

## Rate Limits

Currently no rate limits in MVP. Will be added in Phase 2.

---

## Interactive Documentation

Visit `/docs` for interactive Swagger UI documentation where you can test all endpoints.
