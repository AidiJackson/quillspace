# QuillSpace UI Design Brief

This document describes the planned user interface for QuillSpace, to be built after the backend MVP is complete.

## Visual Design Philosophy

### Brand Identity
- **Premium**: High-quality, professional writing tool
- **Clean**: Minimal distractions, focus on writing
- **Modern**: Contemporary design language
- **Accessible**: WCAG 2.1 AA compliant

### Color Palette (QuillConnect/Quillography Brand)
- **Primary**: Deep Blue (#1E3A8A) - Trust, professionalism
- **Secondary**: Teal (#14B8A6) - Creativity, innovation
- **Accent**: Amber (#F59E0B) - Highlight, AI features
- **Neutral**: Grays (#F9FAFB, #6B7280, #1F2937)
- **Success**: Green (#10B981)
- **Warning**: Yellow (#F59E0B)
- **Error**: Red (#EF4444)

### Typography
- **Headings**: Inter or Poppins (clean, modern)
- **Body**: -apple-system, system-ui (native, readable)
- **Code/Monospace**: JetBrains Mono (for technical elements)
- **Editor**: Charter, Georgia, or similar serif (reading comfort)

---

## Layout Structure

### 1. Dashboard View

**Header**
- QuillSpace logo (left)
- Search bar (center)
- User profile dropdown (right)
  - Settings
  - Style profile
  - Logout

**Sidebar** (collapsible)
- New Document (prominent button)
- My Documents
- Templates (Phase 2)
- Folders (Phase 2)
- Trash (Phase 2)

**Main Content Area**
- **Recent Documents** section
  - Grid or list view toggle
  - Document cards showing:
    - Title
    - Preview (first 100 chars)
    - Last modified
    - Word count
  - Hover actions: Open, Delete, Export

- **Templates** section (Phase 2)
  - Blog Post
  - Essay
  - Email
  - Business Letter

**Empty State**
- Friendly illustration
- "Start your first document"
- "New Document" CTA button

---

### 2. Editor View

**Top Bar**
- Back to Dashboard (←)
- Document title (editable inline)
- Auto-save indicator ("Saved" / "Saving...")
- Version history button
- Export dropdown (PDF, DOCX)
- Share button (Phase 2)

**Left Sidebar** (collapsible)
- Outline/Table of Contents
- Document stats
  - Word count
  - Character count
  - Reading time
  - Readability score

**Main Editor Area**
- Clean, distraction-free writing space
- Rich text toolbar (Phase 2)
  - Bold, Italic, Underline
  - Headings
  - Lists
  - Links
- Markdown support (Phase 2)
- Focus mode (hide all sidebars)

**Right Sidebar** - AI Assistant Panel
- Tabs:
  - **Assist** - Quick AI actions
  - **Score** - Writing quality metrics
  - **History** - AI suggestion history

**AI Assist Tab:**
- Selected text actions:
  - Rewrite
  - Expand
  - Shorten
  - Improve
- Full document actions:
  - Generate outline
  - Create plan
  - Score document
  - Edit pass (grammar, persuasion, etc.)

**Score Tab:**
- Visual gauges for:
  - Clarity (0-100)
  - Tone (0-100)
  - Persuasion (0-100)
  - Overall (0-100)
- Refresh button
- Historical trend (Phase 2)

**Footer**
- Word count
- Character count
- Cursor position (Phase 2)

---

### 3. Version History Panel

**Slide-in Panel** (from right)
- Timeline view of versions
- Each version shows:
  - Version number
  - Timestamp
  - Summary (if provided)
  - Preview on hover
- Actions:
  - View
  - Restore
  - Delete
- Create new version button

---

### 4. Export Modal

**Modal Dialog**
- Export format selection
  - PDF (with preview)
  - DOCX (with preview)
  - Markdown (Phase 2)
  - HTML (Phase 2)
- Export options:
  - Include metadata
  - Formatting style
- Preview pane
- Download button

---

### 5. Settings / Style Profile

**Modal or Dedicated Page**

**Tabs:**
- Profile
- Style Preferences
- Integrations (Phase 3)
- Billing (Phase 2)

**Style Preferences:**
- Tone preference:
  - Professional
  - Casual
  - Academic
  - Creative
- Verbosity:
  - Concise
  - Balanced
  - Detailed
- Writing style:
  - Active voice preference
  - Simple words
  - Avoid jargon
  - Custom preferences (JSON editor for power users)

---

## Key Interactions

### Writing Flow
1. User opens QuillSpace
2. Sees dashboard with recent documents
3. Clicks "New Document"
4. Types title, starts writing
5. Auto-save works in background
6. Selects text → AI panel suggests improvements
7. Clicks "Rewrite" → Text is rewritten inline
8. Continues writing
9. Clicks "Score" → Sees quality metrics
10. Makes improvements based on feedback
11. Exports to PDF

### AI Interaction Pattern
1. **Select text** → AI panel highlights available actions
2. **Click action** → Loading state
3. **Review suggestion** → Accept/Reject options
4. **Accept** → Text is replaced
5. **Reject** → Original text remains

### Version Control Flow
1. User clicks "Save Version"
2. Modal asks for optional summary
3. Version is created
4. Toast notification confirms
5. Later: User clicks "Version History"
6. Timeline shows all versions
7. User clicks "Restore"
8. Confirmation dialog
9. Document is restored, current state is auto-saved

---

## Component Library

### Buttons
- Primary (solid, accent color)
- Secondary (outline)
- Ghost (text only)
- Icon buttons
- Sizes: sm, md, lg

### Forms
- Text inputs
- Text areas
- Select dropdowns
- Toggles/switches
- Checkboxes
- Radio buttons

### Cards
- Document card
- Template card
- Feature card

### Modals
- Centered overlay
- Slide-in panels
- Full-screen overlays

### Feedback
- Toast notifications
- Progress indicators
- Loading states
- Empty states
- Error states

---

## Responsive Design

### Desktop (1024px+)
- Full three-column layout
- All panels visible
- Rich interactions

### Tablet (768px - 1023px)
- Collapsible sidebars
- AI panel as slide-in
- Optimized spacing

### Mobile (< 768px)
- Single column
- Bottom sheet for AI actions
- Simplified toolbar
- Focus on writing

---

## Accessibility

- Keyboard navigation for all actions
- ARIA labels
- Screen reader support
- High contrast mode
- Focus indicators
- Skip to content links

---

## Animations & Micro-interactions

- Smooth transitions (200-300ms)
- Button hover states
- Loading spinners
- Success animations
- Drawer slide-ins
- Toast notifications slide from top-right

---

## State Management

### Loading States
- Skeleton screens for dashboard
- Spinner for AI operations
- Progress bars for exports

### Empty States
- No documents yet
- No versions yet
- No AI suggestions yet

### Error States
- Network error
- Validation error
- Server error
- Retry mechanisms

---

## Technical Implementation

### Frontend Stack (Recommended)
- **Framework**: React 18+ with TypeScript
- **Styling**: Tailwind CSS + Headless UI
- **State**: Zustand or Redux Toolkit
- **Forms**: React Hook Form + Zod
- **API Client**: Axios or React Query
- **Router**: React Router v6
- **Rich Text**: TipTap or ProseMirror (Phase 2)

### Alternative Stack
- **Framework**: Next.js 14+ (for SSR/SSG)
- **Styling**: Same as above
- **Additional**: Server components for performance

---

## Design Tools

### Figma Structure
- Design system page (colors, typography, components)
- Dashboard wireframes
- Editor wireframes
- Mobile wireframes
- Component library
- Prototypes for key flows

---

## Figma Deliverables

1. **Style Guide**
   - Color palette
   - Typography scale
   - Spacing system
   - Shadows
   - Border radius

2. **Component Library**
   - All reusable components
   - Variants for each component
   - Interactive states

3. **Page Designs**
   - Dashboard (empty, populated)
   - Editor (various states)
   - Version history panel
   - Settings/profile
   - Export modal

4. **Mobile Designs**
   - Responsive versions of above

5. **Prototype**
   - Clickable prototype showing:
     - Creating a document
     - Using AI to rewrite text
     - Exporting to PDF
     - Viewing version history

---

## Next Steps

1. Create Figma design system
2. Design dashboard mockups
3. Design editor with AI panel
4. Review with stakeholders
5. Iterate based on feedback
6. Hand off to frontend developers
7. Build with React + Tailwind
8. Integrate with QuillSpace backend API
9. User testing
10. Launch MVP UI

---

## Design Inspiration

- Notion (clean, modern editor)
- Grammarly (AI suggestions panel)
- Google Docs (familiar document UI)
- Linear (polished, fast interactions)
- iA Writer (distraction-free writing)
- Hemingway Editor (readability focus)
