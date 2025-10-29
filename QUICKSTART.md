# Quick Start Guide - Data Transformation Debugger

## 5-Minute Tutorial

### Step 1: Launch the Application (30 seconds)

**Windows:**
```
Double-click run_debugger.bat
```

**Mac/Linux:**
```
./run_debugger.sh
```

**Or directly:**
```
python data_transformation_debugger.py
```

### Step 2: Load Sample Data (30 seconds)

1. Click **File** → **Load Data (CSV)**
2. Select `sample_data.csv`
3. You should see: "Loaded 15 rows from sample_data.csv"

### Step 3: Load Transformation Rules (30 seconds)

**Option A - Load from file:**
1. Click **File** → **Load Rules (JSON)**
2. Select `sample_rules.json`
3. You should see rules in the left panel

**Option B - Use sample rules:**
1. Click **Help** → **Sample Rules**
2. Rules will appear in the left panel

### Step 4: Apply Transformations (1 minute)

1. Click **Apply Transformations** button
2. Wait for processing to complete
3. You should see "Step 1 of 7" at the top

### Step 5: Navigate and Explore (3 minutes)

1. **View First Step:**
   - Look at "Input Data" tab - see original data
   - Look at "Output Data" tab - see filtered data
   - Check "Changes Highlight" tab - see what changed

2. **Move to Next Step:**
   - Click **Next ▶** button
   - Observe how data transforms

3. **Compare Side-by-Side:**
   - Click "Side-by-Side Comparison" tab
   - See before and after data together

4. **Review All Steps:**
   - Keep clicking **Next ▶** to see each transformation
   - Watch the data evolve through each step

5. **Jump Around:**
   - Click **First** to go back to start
   - Click **Last** to see final result
   - Use **Prev** and **Next** to navigate

## Understanding the Interface

### Left Panel - Controls
- **Transformation Rules**: JSON rules that define transformations
- **Step Navigation**: Buttons to move between steps
- **Step Details**: Information about current step

### Right Panel - Data Views
- **Input Data**: Data before current transformation
- **Output Data**: Data after current transformation
- **Side-by-Side Comparison**: Before and after together
- **Changes Highlight**: Summary of what changed

### Status Bar (Bottom)
Shows current operation status

## What You'll See

### Step 1: Filter Active Users Only
- **Input**: 15 rows
- **Output**: 11 rows (removed 4 inactive users)
- **Change**: Rows filtered by status = 'active'

### Step 2: Fill Missing Email Addresses
- **Input**: 11 rows (some with missing emails)
- **Output**: 11 rows (all have emails)
- **Change**: Filled 3 missing email addresses

### Step 3: Rename Age Column
- **Input**: Column named 'age'
- **Output**: Column named 'employee_age'
- **Change**: Column renamed

### Step 4: Add Full Name Column
- **Input**: 10 columns
- **Output**: 11 columns (new 'full_name' column)
- **Change**: Added full_name = first_name + last_name

### Step 5: Filter High Earners
- **Input**: 11 rows
- **Output**: 8 rows
- **Change**: Filtered salary > 65000

### Step 6: Sort by Salary
- **Input**: Unsorted data
- **Output**: Sorted by salary (highest first)
- **Change**: Data reordered

### Step 7: Uppercase Department
- **Input**: Department in mixed case
- **Output**: Department in UPPERCASE
- **Change**: All department names capitalized

## Common Issues & Solutions

### "Please load data first"
**Solution**: Load a CSV file first (File → Load Data)

### "Invalid JSON in rules"
**Solution**: Check JSON syntax - use a validator or load sample rules

### "Failed to apply transformations"
**Solution**: 
- Verify column names exist in your data
- Check rule syntax matches examples
- Try sample rules first

### Application won't start
**Solution**: 
- Install Python 3.7+
- Install pandas: `pip install pandas`
- Run from command line to see errors

## Next Steps

1. **Modify Sample Rules**: Edit the rules in the text area and reapply
2. **Try Your Own Data**: Load your own CSV file
3. **Create Custom Rules**: Build rules for your specific use case
4. **Save Your Rules**: File → Save Rules for reuse

## Tips

✅ Start with sample data to learn the interface
✅ Use "Changes Highlight" tab to understand each step
✅ Navigate slowly through steps the first time
✅ Read the README.md for detailed documentation
✅ Check rule examples for different transformation types

## Quick Reference - Rule Types

| Type | Purpose | Example Use |
|------|---------|-------------|
| filter | Remove rows | Keep only active users |
| rename | Change column name | age → user_age |
| add_column | Create new column | full_name from first+last |
| drop_column | Remove columns | Delete temp columns |
| fill_na | Fill missing values | Replace nulls with defaults |
| sort | Reorder rows | Sort by date |
| group_aggregate | Summarize data | Count by category |
| transform_column | Modify values | Convert to uppercase |

## Need More Help?

- Read **README.md** for complete documentation
- Check **sample_rules.json** for rule examples
- Try **advanced_rules.json** for complex scenarios
- Examine the code for implementation details

---

**Have fun debugging your transformations!** 🚀
