# VAKA Sprint 1 - Product Requirements Document

## Sprint 1 Features

### VH-001: Lapsen profiili (Child Profile)

**Description**: Core child profile management with parent information and special needs tracking.

**Fields Required**:
- `etunimi` (first name) - string, required
- `sukunimi` (last name) - string, required  
- `syntymäaika` (birth date) - date, required
- `ryhmä` (group) - string, required
- `erityistarpeet` (special needs) - text, optional
- `allergiat` (allergies) - text, optional

**Parent Links**:
- `vanhempi1` (parent 1):
  - `nimi` (name) - string, required
  - `puhelin` (phone) - string, required
  - `email` - string, required
- `vanhempi2` (parent 2):
  - `nimi` (name) - string, optional
  - `puhelin` (phone) - string, optional
  - `email` - string, optional

**Acceptance Criteria**:
- Create new child profile with all required fields
- Read/view child profile with all information
- Update child profile information
- Soft-delete child profile (GDPR: never hard delete without explicit request)
- Validate all required fields before saving
- Parent information must be linked to child

### VH-002: Kirjautuminen (Attendance Check-in/out)

**Description**: Real-time attendance tracking with mobile-optimized interface.

**Record Fields**:
- `lapsiId` (child ID) - foreign key, required
- `timestamp` - datetime, auto-generated
- `tyyppi` (type) - enum: TULO/LÄHTÖ (IN/OUT), required
- `kirjaaja` (recorder) - staff member ID, required

**Features**:
- Real-time view of currently present children
- Mobile-optimized check-in interface
- Duplicate check-in prevention
- Attendance history per child

**Acceptance Criteria**:
- Check-in completed in under 3 taps on mobile
- Real-time updates to presence status
- Prevent duplicate check-ins for same child
- Show current attendance count per group
- Staff can see who recorded each entry

### VH-003: Henkilöstö (Staff Management)

**Description**: Staff management with role-based access and ratio monitoring.

**Staff Fields**:
- `nimi` (name) - string, required
- `rooli` (role) - enum: JOHTAJA/OPETTAJA/LASTENHOITAJA/SOSIONOMI, required
- `ryhmät` (groups) - array of group names, required

**Ratio Calculator**:
- Live children/staff ratio per group
- Alert system when ratio exceeds legal limits:
  - 4:1 for children under 3 years
  - 7:1 for children over 3 years
- Visual indicators for compliance status

**Acceptance Criteria**:
- Create and manage staff profiles
- Assign staff to multiple groups
- Real-time ratio calculation per group
- Red alert when ratio exceeds legal limit
- Role-based permissions (JOHTAJA sees all, OPETTAJA sees own groups)

### VH-004: VASU-suunnitelma (Individual Education Plan)

**Description**: Individual education plans linked to child profiles with structured content.

**VASU Sections**:
- `kehitystavoitteet` (development goals) - rich text
- `tuen tarve` (support needs) - rich text  
- `arviointi` (evaluation) - rich text
- `lapsiId` (child ID) - foreign key, required
- `luotu` (created) - datetime, auto-generated
- `päivitetty` (updated) - datetime, auto-updated

**Access Control**:
- Teachers can create and edit VASU plans
- Parents have read-only access to their child's VASU
- Directors have full access to all VASU plans

**Acceptance Criteria**:
- VASU plan linked to specific child
- Structured sections for development goals, support needs, evaluation
- Rich text editing capabilities
- Version history tracking
- Parent read-only access via secure link
- Teacher can update and save changes
- Auto-save functionality to prevent data loss

## Technical Requirements

### Authentication & Authorization
- JWT-based authentication
- Role-based access control (RBAC)
- Session management with configurable timeout

### Data Validation
- Server-side validation for all inputs
- Client-side validation for user experience
- Sanitization of all text inputs

### Audit Logging
- All create/update/delete operations logged
- User identification in all logs
- Timestamp and action type recording
- No PII in log files

### Mobile Optimization
- Responsive design for all screen sizes
- Touch-friendly interface elements
- Fast loading times on mobile networks
- Offline capability for attendance check-in