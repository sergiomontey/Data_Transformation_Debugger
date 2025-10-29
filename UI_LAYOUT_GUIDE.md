# Data Transformation Debugger - UI Layout Guide

## Application Window Layout

```
╔════════════════════════════════════════════════════════════════════════════╗
║  Data Transformation Debugger                                    [_][□][X] ║
╠════════════════════════════════════════════════════════════════════════════╣
║ File   Help                                                                 ║
╠═══════════════════════════╦════════════════════════════════════════════════╣
║                           ║                                                ║
║  TRANSFORMATION RULES     ║           DATA VIEWS (Tabs)                   ║
║  ┌─────────────────────┐  ║  ┌──────────────────────────────────────────┐ ║
║  │ [                   │  ║  │ [Input Data] [Output Data]               │ ║
║  │  {                  │  ║  │ [Side-by-Side] [Changes Highlight]       │ ║
║  │    "name": "...",   │  ║  │                                          │ ║
║  │    "type": "...",   │  ║  │  ╔═══════╦═════════╦══════╦═══════╗     │ ║
║  │    ...              │  ║  │  ║ Index ║  Name   ║ Age  ║ Dept  ║     │ ║
║  │  }                  │  ║  │  ╠═══════╬═════════╬══════╬═══════╣     │ ║
║  │ ]                   │  ║  │  ║   1   ║  John   ║  28  ║  Eng  ║     │ ║
║  │                     │  ║  │  ║   2   ║  Jane   ║  34  ║  Mkt  ║     │ ║
║  └─────────────────────┘  ║  │  ║   3   ║  Bob    ║  45  ║  Sal  ║     │ ║
║                           ║  │  ╚═══════╩═════════╩══════╩═══════╝     │ ║
║  [Apply] [Clear Rules]    ║  │                                          │ ║
║                           ║  └──────────────────────────────────────────┘ ║
║  ┌─────────────────────┐  ║                                                ║
║  │ STEP NAVIGATION     │  ║                                                ║
║  │                     │  ║                                                ║
║  │ Step 3 of 7:        │  ║                                                ║
║  │ "Filter Active..."  │  ║                                                ║
║  │                     │  ║                                                ║
║  │ [⏮First] [◀Prev]   │  ║                                                ║
║  │ [Next▶] [Last⏭]    │  ║                                                ║
║  └─────────────────────┘  ║                                                ║
║                           ║                                                ║
║  ┌─────────────────────┐  ║                                                ║
║  │ STEP DETAILS        │  ║                                                ║
║  │                     │  ║                                                ║
║  │ Step: 3             │  ║                                                ║
║  │ Name: Filter...     │  ║                                                ║
║  │ Timestamp: ...      │  ║                                                ║
║  │                     │  ║                                                ║
║  │ Changes:            │  ║                                                ║
║  │ • Rows filtered     │  ║                                                ║
║  │   Original: 15      │  ║                                                ║
║  │   After: 11         │  ║                                                ║
║  └─────────────────────┘  ║                                                ║
╠═══════════════════════════╩════════════════════════════════════════════════╣
║ Status: Ready                                                              ║
╚════════════════════════════════════════════════════════════════════════════╝
```

## Panel Descriptions

### Left Panel (30% width)

#### 1. Transformation Rules Panel
- **Large text area** for JSON transformation rules
- **Syntax highlighting** through JSON format
- **Buttons:**
  - Apply Transformations - Execute the rules
  - Clear Rules - Reset the rules area

#### 2. Step Navigation Panel
- **Step counter** - Shows current step (e.g., "Step 3 of 7")
- **Step name** - Displays transformation name
- **Navigation buttons:**
  - ⏮ First - Jump to first step
  - ◀ Prev - Previous step
  - Next ▶ - Next step
  - Last ⏭ - Jump to last step

#### 3. Step Details Panel
- **Step information:**
  - Step number
  - Transformation name
  - Timestamp
  - Rule JSON
  - List of changes with details

### Right Panel (70% width)

#### Tabbed Interface with 4 tabs:

**Tab 1: Input Data**
- Shows data BEFORE current transformation
- Spreadsheet-like table view
- Scrollable rows and columns
- Shows index, all columns, and data

**Tab 2: Output Data**
- Shows data AFTER current transformation
- Same table format as Input Data
- Easy comparison with Input tab

**Tab 3: Side-by-Side Comparison**
- Split view with two tables
- Left side: Before (Input)
- Right side: After (Output)
- Synchronized scrolling
- Perfect for spotting differences

**Tab 4: Changes Highlight**
- Text area with formatted change summary
- Uses emoji icons for visual clarity:
  - 🔍 Filtered Rows
  - 📝 Column Renamed
  - ➕ Column Added
  - ➖ Columns Dropped
  - 🔧 Missing Values Filled
  - 📊 Data Sorted
  - 📈 Grouped & Aggregated
  - 🔄 Column Transformed
  - ❌ Errors
- Shows data shape comparison
- Detailed metrics for each change

### Top Menu Bar

**File Menu:**
- Load Data (CSV)
- Load Rules (JSON)
- Save Rules
- Exit

**Help Menu:**
- About
- Sample Rules

### Bottom Status Bar
- Shows current application status
- Displays messages like:
  - "Ready"
  - "Loaded 15 rows from file.csv"
  - "Applied 7 transformation steps"
  - "Processing..."

## Color Scheme (Standard Tkinter)

- **Background**: Light gray (#F0F0F0)
- **Text**: Black
- **Buttons**: System default
- **Selection**: Blue highlight
- **Borders**: Gray
- **Status bar**: Sunken gray

## Window Properties

- **Default size**: 1400 x 900 pixels
- **Resizable**: Yes
- **Minimum size**: Auto (based on content)
- **Title**: "Data Transformation Debugger"

## Key UI Features

### ✓ Implemented Features

1. **Responsive Layout** - Panels resize with window
2. **Scrollable Views** - All data views have scrollbars
3. **Tab Navigation** - Easy switching between views
4. **Button States** - Disabled when not applicable
5. **Status Updates** - Real-time status messages
6. **Data Limits** - Shows first 1000 rows for performance
7. **Tree View** - Professional data grid display
8. **Syntax Display** - JSON rules displayed clearly

### Visual Feedback

- **Navigation buttons** disable at boundaries (First/Last)
- **Step counter** updates with current position
- **Status bar** shows operation progress
- **Tree views** populate dynamically
- **Changes** highlighted with emojis and formatting

## Interaction Flow

```
Start → Load CSV → Load/Enter Rules → Apply Transformations
  ↓
View Step 1 → Check Input/Output/Changes
  ↓
Navigate (Next/Prev/First/Last) through steps
  ↓
Compare Side-by-Side
  ↓
Review all transformations
  ↓
Save rules if desired
```

## Accessibility

- **Keyboard navigation** supported
- **Tab order** logical flow
- **Button shortcuts** available
- **Clear labels** on all controls
- **Status messages** provide feedback
- **Error messages** clear and actionable

## Performance Considerations

- **Data limit**: First 1000 rows displayed
- **Lazy loading**: Data loaded on step change
- **Efficient rendering**: Tree view optimization
- **Memory management**: Steps stored efficiently
- **Responsive**: UI updates don't block

---

This layout provides an intuitive, professional interface for debugging data transformations with all the planned features implemented.
