# Data Transformation Debugger - Complete User Guide

## Table of Contents
1. [Introduction](#introduction)
2. [Getting Started](#getting-started)
3. [User Interface Overview](#user-interface-overview)
4. [Core Features](#core-features)
5. [Workflows](#workflows)
6. [Advanced Usage](#advanced-usage)
7. [Troubleshooting](#troubleshooting)
8. [FAQ](#faq)

---

## Introduction

The Data Transformation Debugger is a professional desktop application designed to help data engineers, analysts, and developers debug and understand complex ETL (Extract, Transform, Load) transformations. It provides step-by-step visibility into how data changes through a transformation pipeline.

### Who Is This For?

- **Data Engineers** - Debug complex ETL pipelines
- **Data Analysts** - Understand data transformation logic
- **Python Developers** - Verify Pandas transformation code
- **Students** - Learn data transformation concepts
- **Teams** - Document and share transformation logic

### Key Benefits

✅ **Visual Debugging** - See exactly what happens at each step
✅ **Error Detection** - Quickly identify where transformations fail
✅ **Data Verification** - Ensure data integrity through the pipeline
✅ **Learning Tool** - Understand complex transformations visually
✅ **Documentation** - Visual proof of transformation logic

---

## Getting Started

### System Requirements

- **Operating System**: Windows, macOS, or Linux
- **Python**: Version 3.8 or higher
- **RAM**: 4GB minimum (8GB recommended for large datasets)
- **Display**: 1280x800 minimum resolution (1920x1080 recommended)

### Installation

1. **Download the application files**
2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Launch the application**:
   ```bash
   python data_transformation_debugger.py
   ```

### First Launch

On first launch, you'll see:
- A sample pipeline with 5 transformation steps pre-loaded
- Empty data views (until you execute the pipeline)
- All controls ready to use

**Recommended First Steps:**
1. Click "▶ Execute All" to run the sample pipeline
2. Click each step to see how data transforms
3. Explore different tabs to see various views

---

## User Interface Overview

### Main Window Layout

```
┌────────────────────────────────────────────────────────────────┐
│  Menu Bar: [File] [Run] [Help]                                 │
├──────────────────┬─────────────────────────────────────────────┤
│                  │                                             │
│  LEFT PANEL      │           RIGHT PANEL                       │
│  Pipeline Steps  │           Data Views (Tabbed)               │
│                  │                                             │
│  Control Buttons │  Tab 1: Input → Transform → Output          │
│  Step List       │  Tab 2: Side-by-Side Comparison            │
│  Step Details    │  Tab 3: Logic Path                         │
│                  │  Tab 4: Value Changes                       │
│                  │                                             │
├──────────────────┴─────────────────────────────────────────────┤
│  Status Bar: [Current status and messages]                     │
└────────────────────────────────────────────────────────────────┘
```

### Left Panel Components

#### Control Buttons
- **▶ Execute All** - Run all transformation steps in sequence
- **⏭ Next Step** - Execute only the next unexecuted step
- **⏹ Reset** - Clear all execution state and start over

#### Step List
- Shows all transformation steps in order
- Visual indicators for status (✓ executed, ✗ error, 🔴 breakpoint)
- Click to select and view step details
- Double-click to toggle breakpoints

#### Step Details
- Displays information about the selected step
- Shows step name, description, execution time
- Lists detected changes
- Shows errors if any occurred

### Right Panel - Data View Tabs

#### Tab 1: Input → Transform → Output
Three-column view showing:
- **Left**: Input data (before transformation)
- **Center**: Transformation details and changes
- **Right**: Output data (after transformation)

**Best for**: Understanding data flow through a single step

#### Tab 2: Side-by-Side Comparison
Two-column view showing:
- **Left**: Before transformation
- **Right**: After transformation

**Best for**: Comparing data before and after, spotting differences

#### Tab 3: Logic Path
Visual flowchart showing:
- All transformation steps as boxes
- Arrows indicating flow direction
- Color coding for status
- Breakpoint indicators

**Best for**: Getting an overview of the entire pipeline

#### Tab 4: Value Changes
Highlighted text view showing:
- What was added (green highlighting)
- What was removed (red highlighting)
- What was modified (yellow highlighting)

**Best for**: Quickly identifying what changed

### Menu Bar

#### File Menu
- **Load Data (CSV)** - Import CSV file as data source
- **Load Data (JSON)** - Import JSON file as data source
- **Save Pipeline** - Save current pipeline configuration (planned feature)
- **Load Pipeline** - Load saved pipeline configuration (planned feature)
- **Exit** - Close the application

#### Run Menu
- **Execute All Steps** - Run the entire pipeline
- **Step Over (Next)** - Execute one step at a time
- **Run to Breakpoint** - Execute until hitting a breakpoint
- **Reset** - Clear execution state

#### Help Menu
- **About** - Show application information and version

---

## Core Features

### 1. Step-by-Step Transformation Tracking

**Purpose**: Execute transformations one at a time to understand each step's effect.

**How to Use**:
1. Ensure your data is loaded
2. Click **"⏭ Next Step"**
3. Observe the changes in the data views
4. Repeat for each step

**When to Use**:
- Learning how a pipeline works
- Teaching others about transformations
- Debugging complex multi-step logic
- Verifying each transformation independently

### 2. Input → Transform → Output View

**Purpose**: See the complete flow of data through a single transformation.

**How to Use**:
1. Execute the pipeline (or step through)
2. Click a step in the step list
3. View the "Input → Transform → Output" tab

**What You See**:
- **Input panel**: Data before the transformation
- **Transform panel**: What the transformation does (description and detected changes)
- **Output panel**: Data after the transformation

**When to Use**:
- Understanding how a specific transformation works
- Verifying transformation logic
- Documenting transformation behavior

### 3. Side-by-Side Comparison

**Purpose**: Compare data before and after transformation in parallel.

**How to Use**:
1. Execute the pipeline
2. Click a step in the step list
3. Switch to "Side-by-Side Comparison" tab

**What You See**:
- Left panel: "Before" state
- Right panel: "After" state

**When to Use**:
- Spotting differences quickly
- Verifying data wasn't unexpectedly changed
- Finding which rows were filtered
- Checking calculation results

### 4. Logic Path Visualization

**Purpose**: Get a bird's-eye view of the entire transformation pipeline.

**How to Use**:
1. Execute the pipeline
2. Click the "Logic Path" tab

**What You See**:
- Boxes representing each step
- Arrows showing flow direction
- Color coding:
  - Green: Successfully executed
  - Red: Error occurred
  - Gray: Not yet executed
- Red dots: Breakpoints

**When to Use**:
- Understanding pipeline structure
- Presenting transformation flow to stakeholders
- Identifying where errors occur
- Planning which steps to debug

### 5. Breakpoint Support

**Purpose**: Pause execution at specific steps for detailed inspection.

**How to Use**:
1. **Double-click** a step in the step list (🔴 appears)
2. Click **Run > Run to Breakpoint**
3. Pipeline stops at the breakpoint
4. Inspect data at that point
5. **Double-click** again to remove breakpoint

**When to Use**:
- Debugging problematic transformations
- Checking intermediate data states
- Verifying data before critical operations
- Stopping before expensive operations

### 6. Value Change Highlighting

**Purpose**: Automatically detect and highlight what changed in each step.

**How to Use**:
1. Execute the pipeline
2. Click a step in the step list
3. Switch to "Value Changes" tab

**What You See**:
- Green background: Added columns/values
- Red background: Removed columns/values
- Yellow background: Modified values
- Plain text: Summary of changes

**When to Use**:
- Quickly seeing what changed
- Verifying expected changes occurred
- Detecting unexpected changes
- Documenting transformation effects

---

## Workflows

### Workflow 1: Debugging a Broken Pipeline

**Scenario**: Your ETL pipeline is producing incorrect results or errors.

**Steps**:
1. **Load your data**: File > Load Data (CSV/JSON)
2. **Set breakpoints** at suspected problem areas (double-click steps)
3. **Run to breakpoint**: Run > Run to Breakpoint
4. **Inspect data** at the breakpoint
5. **Check "Value Changes"** to see what's actually happening
6. **Step through** remaining steps one by one
7. **Identify** the problematic transformation
8. **Document** the issue using screenshots of the views

### Workflow 2: Understanding a New Pipeline

**Scenario**: You need to understand how a colleague's transformation pipeline works.

**Steps**:
1. **Load the data** the pipeline uses
2. **Read step descriptions** in the step list
3. **Execute all steps**: Click "▶ Execute All"
4. **Review Logic Path** to see the overall flow
5. **Click each step** and examine:
   - Input → Transform → Output view
   - Side-by-Side Comparison
   - Value Changes
6. **Take notes** on what each step does

### Workflow 3: Verifying Data Quality

**Scenario**: You need to verify data integrity through the pipeline.

**Steps**:
1. **Load test data** with known expected results
2. **Set breakpoints** at data quality checkpoints
3. **Execute pipeline** step by step
4. **At each checkpoint**:
   - View Side-by-Side Comparison
   - Check for unexpected nulls/duplicates
   - Verify calculations in Value Changes
5. **Document** any data quality issues found

### Workflow 4: Training New Team Members

**Scenario**: Teaching new developers about data transformations.

**Steps**:
1. **Load example data**
2. **Use "Next Step"** to demonstrate one transformation at a time
3. **Show each view**:
   - Explain Input → Transform → Output flow
   - Point out changes in Side-by-Side view
   - Highlight changes in Value Changes tab
4. **Let them experiment** with breakpoints
5. **Have them trace** data through Logic Path

### Workflow 5: Optimizing Pipeline Performance

**Scenario**: Identifying slow or inefficient transformation steps.

**Steps**:
1. **Execute pipeline** and note execution times in Step Details
2. **Identify slow steps** (shown in Step Details)
3. **Examine those steps**:
   - Check input/output data sizes
   - Review transformation logic
   - Look for unnecessary operations
4. **Test alternative approaches** by modifying steps
5. **Compare results** using the debugger

---

## Advanced Usage

### Working with Large Datasets

When working with large datasets:
- Consider sampling your data first (load a subset)
- Use CSV files instead of JSON for better performance
- Close unused tabs to save memory
- Reset pipeline between runs to clear memory

### Creating Custom Transformation Pipelines

To create your own pipeline, you'll need to modify the Python code:

```python
def my_custom_transform(df):
    """Your custom transformation logic."""
    df = df.copy()
    # Add your transformation code here
    df['new_column'] = df['existing_column'] * 2
    return df

# Add to pipeline
pipeline.add_step(TransformationStep(
    name="My Custom Transform",
    func=my_custom_transform,
    description="Doubles the value of existing_column"
))
```

### Keyboard Shortcuts

Currently, no keyboard shortcuts are implemented, but planned shortcuts include:
- F5: Execute All
- F10: Next Step
- F9: Toggle Breakpoint
- Ctrl+R: Reset Pipeline

### Exporting Results

Currently, there's no built-in export functionality, but you can:
- Take screenshots of any view
- Copy text from the data display areas
- Save transformed data programmatically

---

## Troubleshooting

### Common Issues

#### Issue: Application won't start
**Solution**:
- Verify Python 3.8+ is installed: `python --version`
- Check pandas is installed: `pip install pandas`
- Run from command line to see error messages

#### Issue: "No Data" warning when executing
**Solution**:
- Load data first: File > Load Data (CSV/JSON)
- Or use the pre-loaded sample data (automatically loaded)

#### Issue: Step shows error (✗)
**Solution**:
- Click the step to view error details in Step Details
- Check if input data format matches expected format
- Verify transformation logic is correct

#### Issue: Data not displaying correctly
**Solution**:
- Ensure data was loaded successfully
- Try resetting the pipeline and re-executing
- Check if data format is supported (DataFrame, dict, list)

#### Issue: Application is slow with large data
**Solution**:
- Work with a sample of your data first
- Close unused tabs
- Reset pipeline to clear memory
- Consider upgrading RAM

### Error Messages

**"Please load data first"**
- Meaning: No data is loaded
- Solution: File > Load Data

**"No breakpoints set"**
- Meaning: You tried Run to Breakpoint without setting any
- Solution: Double-click a step to set a breakpoint

**"All steps have been executed"**
- Meaning: You clicked Next Step but all steps are done
- Solution: Reset pipeline to start over

---

## FAQ

### General Questions

**Q: What file formats are supported?**
A: Currently CSV and JSON files. CSV files are loaded as Pandas DataFrames. JSON files are converted to DataFrames if they're lists of objects.

**Q: Can I save my pipeline configuration?**
A: This feature is planned but not yet implemented in the current version.

**Q: How large of a dataset can I work with?**
A: It depends on your system's RAM. For best performance, keep datasets under 100,000 rows or sample your data.

**Q: Can I export the transformed data?**
A: Not directly from the UI, but you can access the data programmatically or take screenshots.

### Technical Questions

**Q: What transformation logic is supported?**
A: Any Python function that takes data and returns transformed data. Built-in sample works with Pandas DataFrames.

**Q: Can I add my own transformation steps?**
A: Yes, by modifying the Python code. See "Creating Custom Transformation Pipelines" in Advanced Usage.

**Q: Does it work with real-time data?**
A: No, it's designed for batch transformations. Load your data, transform it, and inspect the results.

**Q: Can multiple people use it at the same time?**
A: It's a single-user desktop application. Each person needs their own copy.

### Usage Questions

**Q: What's the difference between Execute All and Next Step?**
A: Execute All runs all steps at once. Next Step executes one step at a time, allowing you to inspect after each step.

**Q: How do I know which view to use?**
A: Use Input → Transform → Output for learning flow, Side-by-Side for spotting differences, Logic Path for overview, and Value Changes for seeing what changed.

**Q: Can I undo a step?**
A: No undo feature. Use Reset to clear all steps and start over.

**Q: How do I document my findings?**
A: Take screenshots of relevant views, or copy text from the display areas.

---

## Getting Help

### Resources

- **README.md** - Comprehensive project documentation
- **QUICKSTART.md** - 10-minute getting started guide
- **This User Guide** - Complete feature documentation

### Support

This is a demonstration/educational project. For issues:
- Review the Troubleshooting section above
- Check the FAQ
- Examine error messages in Step Details
- Review the Python traceback if launched from terminal

---

## Tips for Success

✅ **Start with the sample pipeline** - It's a great learning tool
✅ **Use breakpoints liberally** - They're your best debugging friend
✅ **Check all views** - Different views reveal different insights
✅ **Reset often** - Don't be afraid to start over
✅ **Take screenshots** - Document your findings as you go
✅ **Work with samples** - Use subset of data for faster iteration
✅ **Read step descriptions** - They explain what each step does

---

**Happy Debugging! 🐛🔍**

Remember: The goal is to understand what your data transformations are doing. Take your time, explore all the views, and use the step-by-step execution to really see what's happening to your data.
