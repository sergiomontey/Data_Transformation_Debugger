# Installation Guide - Data Transformation Debugger

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 7+, macOS 10.12+, or Linux (any modern distribution)
- **Python**: Version 3.7 or higher
- **RAM**: 512 MB (2 GB recommended for large datasets)
- **Disk Space**: 50 MB for application and dependencies
- **Display**: 1280x720 minimum (1400x900 or higher recommended)

### Software Dependencies
- Python 3.7+ (includes Tkinter by default)
- pandas library (will be installed automatically)

## Installation Steps

### Step 1: Verify Python Installation

**Windows:**
```cmd
python --version
```

**Mac/Linux:**
```bash
python3 --version
```

**Expected Output:**
```
Python 3.7.x (or higher)
```

**If Python is not installed:**
- Download from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Verify installation by running the command above

### Step 2: Extract Application Files

1. Download or extract all application files to a folder
2. Recommended folder structure:
```
DataTransformationDebugger/
├── data_transformation_debugger.py
├── run_debugger.bat (Windows)
├── run_debugger.sh (Mac/Linux)
├── requirements.txt
├── sample_data.csv
├── sample_rules.json
├── advanced_rules.json
├── README.md
├── QUICKSTART.md
├── PROJECT_SUMMARY.md
└── UI_LAYOUT_GUIDE.md
```

### Step 3: Install Dependencies

**Option A: Automatic (Recommended)**

The launcher scripts automatically install pandas if needed.

**Windows:**
- Just run `run_debugger.bat`
- Dependencies install automatically

**Mac/Linux:**
- Make script executable first:
  ```bash
  chmod +x run_debugger.sh
  ```
- Run the script:
  ```bash
  ./run_debugger.sh
  ```
- Dependencies install automatically

**Option B: Manual Installation**

```bash
# Windows
python -m pip install pandas

# Mac/Linux
python3 -m pip install pandas --break-system-packages
```

Or using requirements.txt:
```bash
pip install -r requirements.txt
```

## Running the Application

### Method 1: Launcher Scripts (Easiest)

**Windows:**
```cmd
run_debugger.bat
```
- Double-click the .bat file, or
- Run from Command Prompt

**Mac/Linux:**
```bash
./run_debugger.sh
```
- Run from Terminal

### Method 2: Direct Python Execution

**Windows:**
```cmd
python data_transformation_debugger.py
```

**Mac/Linux:**
```bash
python3 data_transformation_debugger.py
```

### Method 3: IDE/Editor

Open `data_transformation_debugger.py` in your favorite IDE:
- PyCharm
- VS Code
- Sublime Text
- Any Python IDE

Run the file directly from the IDE.

## First-Time Setup

### 1. Launch the Application
- Use any of the methods above
- Application window should appear
- Status bar should show "Ready"

### 2. Load Sample Data
- File → Load Data (CSV)
- Select `sample_data.csv`
- Confirm "Loaded 15 rows" message

### 3. Load Sample Rules
- File → Load Rules (JSON)
- Select `sample_rules.json`
- Rules appear in left panel

### 4. Test the Application
- Click "Apply Transformations"
- Use navigation buttons (First, Next, etc.)
- Explore different tabs

## Troubleshooting Installation

### Problem: "python is not recognized"

**Solution:**
- Python is not installed or not in PATH
- Reinstall Python and check "Add to PATH"
- Or use full path: `C:\Python39\python.exe data_transformation_debugger.py`

### Problem: "No module named 'pandas'"

**Solution:**
```bash
# Install pandas
pip install pandas

# Or with --break-system-packages flag (Linux/Mac)
pip install pandas --break-system-packages
```

### Problem: "No module named 'tkinter'"

**Solution:**

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk
```

**Linux (Fedora):**
```bash
sudo dnf install python3-tkinter
```

**Mac:**
- Tkinter should be included with Python
- If missing, reinstall Python from python.org

**Windows:**
- Tkinter is included with Python installer
- Reinstall Python and ensure "tcl/tk" is selected

### Problem: Application window is too small/too large

**Solution:**
- Manually resize the window
- Application is resizable
- Or modify this line in code:
  ```python
  self.geometry("1400x900")  # Change dimensions
  ```

### Problem: "Permission denied" (Mac/Linux)

**Solution:**
```bash
chmod +x run_debugger.sh
./run_debugger.sh
```

### Problem: Application crashes on startup

**Solution:**
1. Run from terminal/command prompt to see error messages
2. Check Python version is 3.7+
3. Verify pandas is installed
4. Try reinstalling dependencies

## Platform-Specific Notes

### Windows

**Running from File Explorer:**
- Double-click `run_debugger.bat`
- If security warning appears, click "More info" → "Run anyway"

**Running from Command Prompt:**
```cmd
cd path\to\application
run_debugger.bat
```

**Creating Desktop Shortcut:**
1. Right-click `run_debugger.bat`
2. Send to → Desktop (create shortcut)
3. Double-click shortcut to launch

### macOS

**Running from Finder:**
- Right-click `run_debugger.sh`
- Open With → Terminal

**Running from Terminal:**
```bash
cd /path/to/application
./run_debugger.sh
```

**First-time execution:**
- May need to allow in System Preferences → Security & Privacy
- Or use: `chmod +x run_debugger.sh`

**Creating Application Bundle (Advanced):**
- Use Automator to create .app bundle
- Or use py2app (requires additional setup)

### Linux

**Running from Terminal:**
```bash
cd /path/to/application
./run_debugger.sh
```

**Creating Desktop Launcher:**
Create `data-transformation-debugger.desktop`:
```ini
[Desktop Entry]
Name=Data Transformation Debugger
Comment=Debug ETL transformations
Exec=/path/to/run_debugger.sh
Icon=utilities-terminal
Terminal=false
Type=Application
Categories=Development;Utility;
```

## Verification Checklist

After installation, verify these items:

- [ ] Python 3.7+ is installed
- [ ] pandas library is installed
- [ ] Application launches without errors
- [ ] Sample data loads successfully
- [ ] Sample rules load successfully
- [ ] Transformations apply correctly
- [ ] Navigation buttons work
- [ ] All tabs display data
- [ ] Status bar shows messages

## Performance Optimization

### For Large Datasets (>10,000 rows)

1. **Limit Display:**
   - Application automatically limits display to 1,000 rows
   - Full dataset is processed, only display is limited

2. **Increase Memory:**
   - Ensure adequate RAM available
   - Close other applications

3. **Optimize Rules:**
   - Filter data early in the transformation chain
   - Remove unnecessary columns early
   - Avoid expensive operations on large datasets

### For Slow Computers

1. **Reduce Window Size:**
   - Resize window to smaller dimensions
   - Less screen area to render

2. **Limit Steps:**
   - Break transformations into smaller batches
   - Process fewer rules at once

## Uninstallation

### Complete Removal

1. **Delete Application Folder:**
   - Simply delete the entire application directory
   - No registry entries or system files

2. **Remove pandas (Optional):**
   ```bash
   pip uninstall pandas
   ```

3. **Keep Python:**
   - Python and pip can remain for other applications
   - Or uninstall Python from Control Panel (Windows) or Applications (Mac)

### Partial Removal (Keep Dependencies)

- Just delete the application files
- Keep Python and pandas for other projects

## Updates and Modifications

### Getting Updates
- Replace `data_transformation_debugger.py` with new version
- Keep your data and rules files
- Review CHANGELOG (if provided)

### Customizing the Application
- Application is open source
- Edit `data_transformation_debugger.py` as needed
- Add new transformation types
- Modify UI layout
- Extend functionality

## Additional Resources

### Documentation Files
- **README.md** - Complete documentation
- **QUICKSTART.md** - 5-minute tutorial
- **PROJECT_SUMMARY.md** - Project overview
- **UI_LAYOUT_GUIDE.md** - Interface guide

### Sample Files
- **sample_data.csv** - Test data
- **sample_rules.json** - Basic rules
- **advanced_rules.json** - Complex rules

### Support
- Check documentation for answers
- Review code comments for implementation details
- Modify source code as needed

## Security Notes

### Data Privacy
- All data processing is local
- No network connections made
- No data sent externally
- Safe for confidential data

### File Access
- Application only accesses files you explicitly open
- No background file scanning
- No automatic data collection

### Code Safety
- Open source - review code freely
- No obfuscation
- Standard Python libraries only

## Next Steps

After successful installation:

1. **Read QUICKSTART.md** - 5-minute tutorial
2. **Try sample data** - Get familiar with features
3. **Load your data** - Test with real datasets
4. **Create rules** - Build your transformation logic
5. **Debug transformations** - Use step-by-step navigation

---

**Installation complete!** You're ready to start debugging data transformations.

For help, see README.md or QUICKSTART.md.
