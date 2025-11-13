# QuillSpace MVP Scope

This document outlines the features included in the Minimum Viable Product (MVP) for QuillSpace backend.

## Included Features

### Document Management
- ✅ Create new documents with title and content
- ✅ List all documents for a user (with pagination)
- ✅ Retrieve individual documents by ID
- ✅ Update document title and content
- ✅ Autosave functionality (tracks last_saved_at)
- ✅ Delete documents
- ✅ User isolation (users can only access their own documents)

### Version Control
- ✅ Create version snapshots of documents
- ✅ List all versions for a document
- ✅ View specific version details (including full content)
- ✅ Restore document to a previous version
- ✅ Auto-snapshot before restore operations
- ✅ Version indexing (incremental version numbers)

### AI Writing Assistance
- ✅ **Rewrite**: Rewrite text with optional instructions and mode
- ✅ **Expand**: Add more context and detail to text
- ✅ **Shorten**: Condense text while preserving key points
- ✅ **Outline**: Generate structured outlines from text or goals
- ✅ **Plan**: Create step-by-step plans to achieve goals
- ✅ **Score**: Evaluate text on clarity, tone, and persuasion
- ✅ **Edit Pass**: Specialized editing for grammar, persuasion, defence, or pitch

### AI Client Architecture
- ✅ Abstract AI client interface
- ✅ FakeAIClient for testing and local development (deterministic)
- ✅ OpenAIAIClient stub (ready for API key integration)
- ✅ Dependency injection for AI client

### Export Functionality
- ✅ Export documents to PDF (base64-encoded)
- ✅ Export documents to DOCX (base64-encoded)
- ✅ User isolation for exports

### User Management
- ✅ Header-based authentication stub (X-User-Id, X-User-Tier)
- ✅ User style profiles (JSON storage)
- ✅ Create/update style profiles
- ✅ Retrieve current user info with style profile
- ✅ Style profile integration with AI operations

### Technical Infrastructure
- ✅ FastAPI application with OpenAPI docs
- ✅ SQLAlchemy 2.x models with proper relationships
- ✅ Alembic migrations
- ✅ Pydantic schemas for validation
- ✅ Service layer architecture
- ✅ Dependency injection
- ✅ Comprehensive test suite (pytest)
- ✅ Code quality tools (black, isort, ruff)
- ✅ Makefile for common tasks
- ✅ Environment-based configuration
- ✅ Proper logging
- ✅ CORS middleware
- ✅ Type hints throughout

### Database Models
- ✅ Document (id, user_id, title, content, timestamps)
- ✅ DocumentVersion (id, document_id, version_index, title, content, summary, created_at)
- ✅ UserSnapshot (id, user_id, style_profile, timestamps)

### API Endpoints
- ✅ GET /health - Health check
- ✅ GET / - Root with service info
- ✅ POST /api/v1/documents - Create document
- ✅ GET /api/v1/documents - List documents (paginated)
- ✅ GET /api/v1/documents/{id} - Get document
- ✅ PUT /api/v1/documents/{id} - Update document
- ✅ DELETE /api/v1/documents/{id} - Delete document
- ✅ POST /api/v1/documents/{id}/versions - Create version
- ✅ GET /api/v1/documents/{id}/versions - List versions
- ✅ GET /api/v1/documents/{id}/versions/{version_id} - Get version
- ✅ POST /api/v1/documents/{id}/versions/{version_id}/restore - Restore version
- ✅ POST /api/v1/ai/rewrite - Rewrite text
- ✅ POST /api/v1/ai/expand - Expand text
- ✅ POST /api/v1/ai/shorten - Shorten text
- ✅ POST /api/v1/ai/outline - Generate outline
- ✅ POST /api/v1/ai/plan - Generate plan
- ✅ POST /api/v1/ai/score - Score text
- ✅ POST /api/v1/ai/edit-pass - Perform edit pass
- ✅ POST /api/v1/exports/pdf - Export to PDF
- ✅ POST /api/v1/exports/docx - Export to DOCX
- ✅ GET /api/v1/me - Get current user info
- ✅ PUT /api/v1/me/style-profile - Update style profile

## Excluded from MVP (Future Phases)

### Phase 2 Enhancements
- Real-time collaboration
- Rich text formatting
- Advanced export options (styling, templates)
- Document templates
- Folders/organization
- Document sharing
- Real OpenAI integration (currently stubbed)
- Search functionality
- Document tags/metadata

### Phase 3 (Pro/OS Features)
- Multi-workspace support
- Track changes / suggestions mode
- Comments and annotations
- Advanced analytics
- Team management
- Role-based access control
- Webhooks
- API rate limiting
- Advanced caching

## Testing Coverage

- ✅ Health check tests
- ✅ Document CRUD tests
- ✅ Document pagination tests
- ✅ User isolation tests
- ✅ Autosave functionality tests
- ✅ AI operation tests (all endpoints)
- ✅ Export tests
- ✅ User profile tests
- ✅ Version control tests

## Documentation

- ✅ README with setup instructions
- ✅ API examples
- ✅ Environment configuration guide
- ✅ Development workflow
- ✅ Interactive API docs (FastAPI/Swagger)
- ✅ This scope document
- ✅ Roadmap document
- ✅ API reference
- ✅ UI brief
- ✅ Workflow template

## Production Readiness

- ✅ Type hints everywhere
- ✅ Proper error handling
- ✅ Logging on key operations
- ✅ Clear separation of concerns (routers/services/models/schemas)
- ✅ Database migrations
- ✅ Test coverage
- ✅ Code formatting and linting configured
- ✅ Environment-based configuration
- ✅ Ready for deployment to Replit, Heroku, Railway, etc.
