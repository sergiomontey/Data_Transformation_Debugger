#!/usr/bin/env python3
"""
Data Transformation Debugger
A desktop application for debugging complex ETL logic with step-by-step visibility.
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, filedialog, messagebox
import json
import pandas as pd
from typing import List, Dict, Any, Callable
import copy
from datetime import datetime


class TransformationStep:
    """Represents a single transformation step with input/output tracking."""
    
    def __init__(self, name: str, func: Callable, description: str = ""):
        self.name = name
        self.func = func
        self.description = description
        self.input_data = None
        self.output_data = None
        self.changes = []
        self.timestamp = None
        self.error = None
        
    def execute(self, data: Any) -> Any:
        """Execute the transformation and track changes."""
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.input_data = copy.deepcopy(data)
        
        try:
            self.output_data = self.func(data)
            self.changes = self._detect_changes()
            return self.output_data
        except Exception as e:
            self.error = str(e)
            self.output_data = data
            return data
    
    def _detect_changes(self) -> List[Dict[str, Any]]:
        """Detect what changed between input and output."""
        changes = []
        
        # For DataFrame
        if isinstance(self.input_data, pd.DataFrame) and isinstance(self.output_data, pd.DataFrame):
            # Shape changes
            if self.input_data.shape != self.output_data.shape:
                changes.append({
                    'type': 'shape',
                    'old': self.input_data.shape,
                    'new': self.output_data.shape
                })
            
            # Column changes
            old_cols = set(self.input_data.columns)
            new_cols = set(self.output_data.columns)
            added = new_cols - old_cols
            removed = old_cols - new_cols
            
            if added:
                changes.append({'type': 'columns_added', 'columns': list(added)})
            if removed:
                changes.append({'type': 'columns_removed', 'columns': list(removed)})
                
        # For dict/list
        elif isinstance(self.input_data, (dict, list)):
            if self.input_data != self.output_data:
                changes.append({
                    'type': 'data_modified',
                    'old_type': type(self.input_data).__name__,
                    'new_type': type(self.output_data).__name__
                })
        
        return changes


class TransformationPipeline:
    """Manages a sequence of transformation steps."""
    
    def __init__(self, name: str = "Pipeline"):
        self.name = name
        self.steps: List[TransformationStep] = []
        self.initial_data = None
        self.breakpoints = set()
        
    def add_step(self, step: TransformationStep):
        """Add a transformation step to the pipeline."""
        self.steps.append(step)
        
    def execute(self, data: Any, stop_at_breakpoint: bool = False) -> Any:
        """Execute all steps in sequence."""
        self.initial_data = copy.deepcopy(data)
        current_data = data
        
        for idx, step in enumerate(self.steps):
            # Check breakpoint
            if stop_at_breakpoint and idx in self.breakpoints:
                print(f"Breakpoint hit at step {idx}: {step.name}")
                break
                
            current_data = step.execute(current_data)
            
            if step.error:
                print(f"Error in step {idx} ({step.name}): {step.error}")
                break
                
        return current_data
    
    def get_step_data(self, step_index: int) -> tuple:
        """Get input and output data for a specific step."""
        if 0 <= step_index < len(self.steps):
            step = self.steps[step_index]
            return step.input_data, step.output_data
        return None, None
    
    def toggle_breakpoint(self, step_index: int):
        """Toggle breakpoint on a step."""
        if step_index in self.breakpoints:
            self.breakpoints.remove(step_index)
        else:
            self.breakpoints.add(step_index)


class DataTransformationDebugger:
    """Main application class for the Data Transformation Debugger."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Data Transformation Debugger")
        self.root.geometry("1400x900")
        
        # Application state
        self.pipeline = TransformationPipeline()
        self.current_step = 0
        self.sample_data = None
        
        # Setup UI
        self._setup_ui()
        self._load_sample_pipeline()
        
    def _setup_ui(self):
        """Setup the user interface."""
        # Create menu bar
        self._create_menu()
        
        # Main container with PanedWindow for resizable sections
        main_paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Left panel: Pipeline steps
        left_frame = ttk.Frame(main_paned)
        main_paned.add(left_frame, weight=1)
        self._create_pipeline_panel(left_frame)
        
        # Right panel: Data view
        right_frame = ttk.Frame(main_paned)
        main_paned.add(right_frame, weight=3)
        self._create_data_view_panel(right_frame)
        
        # Status bar
        self._create_status_bar()
        
    def _create_menu(self):
        """Create menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Load Data (CSV)", command=self._load_csv)
        file_menu.add_command(label="Load Data (JSON)", command=self._load_json)
        file_menu.add_separator()
        file_menu.add_command(label="Save Pipeline", command=self._save_pipeline)
        file_menu.add_command(label="Load Pipeline", command=self._load_pipeline)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Run menu
        run_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Run", menu=run_menu)
        run_menu.add_command(label="Execute All Steps", command=self._execute_pipeline)
        run_menu.add_command(label="Step Over (Next)", command=self._step_next)
        run_menu.add_command(label="Run to Breakpoint", command=self._run_to_breakpoint)
        run_menu.add_separator()
        run_menu.add_command(label="Reset", command=self._reset_pipeline)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self._show_about)
        
    def _create_pipeline_panel(self, parent):
        """Create the pipeline steps panel."""
        ttk.Label(parent, text="Transformation Steps", font=("Arial", 12, "bold")).pack(pady=5)
        
        # Control buttons
        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, padx=5, pady=5)
        
        ttk.Button(btn_frame, text="▶ Execute All", command=self._execute_pipeline).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="⏭ Next Step", command=self._step_next).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="⏹ Reset", command=self._reset_pipeline).pack(side=tk.LEFT, padx=2)
        
        # Steps listbox
        list_frame = ttk.Frame(parent)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.steps_listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            font=("Courier", 10),
            height=15
        )
        self.steps_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.steps_listbox.yview)
        
        self.steps_listbox.bind('<<ListboxSelect>>', self._on_step_select)
        self.steps_listbox.bind('<Double-Button-1>', self._toggle_breakpoint)
        
        # Step details
        details_frame = ttk.LabelFrame(parent, text="Step Details", padding=10)
        details_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.step_details_text = scrolledtext.ScrolledText(
            details_frame,
            wrap=tk.WORD,
            height=8,
            font=("Courier", 9)
        )
        self.step_details_text.pack(fill=tk.BOTH, expand=True)
        
    def _create_data_view_panel(self, parent):
        """Create the data view panel with tabs."""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Input → Transform → Output view
        self.flow_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.flow_tab, text="Input → Transform → Output")
        self._create_flow_view(self.flow_tab)
        
        # Side-by-side comparison
        self.comparison_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.comparison_tab, text="Side-by-Side Comparison")
        self._create_comparison_view(self.comparison_tab)
        
        # Logic path visualization
        self.path_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.path_tab, text="Logic Path")
        self._create_path_view(self.path_tab)
        
        # Changes highlight
        self.changes_tab = ttk.Frame(self.notebook)
        self.notebook.add(self.changes_tab, text="Value Changes")
        self._create_changes_view(self.changes_tab)
        
    def _create_flow_view(self, parent):
        """Create the Input → Transform → Output view."""
        # Create three columns
        paned = ttk.PanedWindow(parent, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True)
        
        # Input panel
        input_frame = ttk.LabelFrame(paned, text="Input Data", padding=5)
        paned.add(input_frame, weight=1)
        self.input_text = scrolledtext.ScrolledText(input_frame, wrap=tk.NONE, font=("Courier", 9))
        self.input_text.pack(fill=tk.BOTH, expand=True)
        
        # Transform panel
        transform_frame = ttk.LabelFrame(paned, text="Transformation", padding=5)
        paned.add(transform_frame, weight=1)
        self.transform_text = scrolledtext.ScrolledText(transform_frame, wrap=tk.WORD, font=("Courier", 9))
        self.transform_text.pack(fill=tk.BOTH, expand=True)
        
        # Output panel
        output_frame = ttk.LabelFrame(paned, text="Output Data", padding=5)
        paned.add(output_frame, weight=1)
        self.output_text = scrolledtext.ScrolledText(output_frame, wrap=tk.NONE, font=("Courier", 9))
        self.output_text.pack(fill=tk.BOTH, expand=True)
        
    def _create_comparison_view(self, parent):
        """Create the side-by-side comparison view."""
        paned = ttk.PanedWindow(parent, orient=tk.HORIZONTAL)
        paned.pack(fill=tk.BOTH, expand=True)
        
        # Before
        before_frame = ttk.LabelFrame(paned, text="Before Transformation", padding=5)
        paned.add(before_frame, weight=1)
        self.before_text = scrolledtext.ScrolledText(before_frame, wrap=tk.NONE, font=("Courier", 9))
        self.before_text.pack(fill=tk.BOTH, expand=True)
        
        # After
        after_frame = ttk.LabelFrame(paned, text="After Transformation", padding=5)
        paned.add(after_frame, weight=1)
        self.after_text = scrolledtext.ScrolledText(after_frame, wrap=tk.NONE, font=("Courier", 9))
        self.after_text.pack(fill=tk.BOTH, expand=True)
        
    def _create_path_view(self, parent):
        """Create the logic path visualization."""
        # Canvas for drawing
        canvas_frame = ttk.Frame(parent)
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        self.path_canvas = tk.Canvas(canvas_frame, bg="white")
        self.path_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        v_scroll = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.path_canvas.yview)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.path_canvas.config(yscrollcommand=v_scroll.set)
        
    def _create_changes_view(self, parent):
        """Create the value changes highlight view."""
        self.changes_text = scrolledtext.ScrolledText(parent, wrap=tk.WORD, font=("Courier", 9))
        self.changes_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Configure tags for highlighting
        self.changes_text.tag_config("added", background="#d4edda", foreground="#155724")
        self.changes_text.tag_config("removed", background="#f8d7da", foreground="#721c24")
        self.changes_text.tag_config("modified", background="#fff3cd", foreground="#856404")
        self.changes_text.tag_config("header", font=("Courier", 10, "bold"))
        
    def _create_status_bar(self):
        """Create status bar at bottom."""
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        
        status_bar = ttk.Label(
            self.root,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def _load_sample_pipeline(self):
        """Load a sample transformation pipeline for demonstration."""
        # Sample data
        self.sample_data = pd.DataFrame({
            'id': [1, 2, 3, 4, 5],
            'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
            'age': [25, 30, 35, None, 45],
            'salary': [50000, 60000, 70000, 80000, 90000],
            'department': ['HR', 'IT', 'IT', 'Sales', 'HR']
        })
        
        # Define transformation steps
        def step1_filter_age(df):
            """Filter out rows with missing age."""
            return df[df['age'].notna()]
        
        def step2_add_bonus(df):
            """Add bonus column (10% of salary)."""
            df = df.copy()
            df['bonus'] = df['salary'] * 0.10
            return df
        
        def step3_add_total(df):
            """Add total compensation column."""
            df = df.copy()
            df['total_comp'] = df['salary'] + df['bonus']
            return df
        
        def step4_filter_dept(df):
            """Filter only IT department."""
            return df[df['department'] == 'IT']
        
        def step5_sort(df):
            """Sort by total compensation descending."""
            return df.sort_values('total_comp', ascending=False)
        
        # Add steps to pipeline
        self.pipeline.add_step(TransformationStep("Filter Missing Age", step1_filter_age, "Remove rows where age is null"))
        self.pipeline.add_step(TransformationStep("Calculate Bonus", step2_add_bonus, "Add bonus column = 10% of salary"))
        self.pipeline.add_step(TransformationStep("Calculate Total", step3_add_total, "Add total_comp = salary + bonus"))
        self.pipeline.add_step(TransformationStep("Filter Department", step4_filter_dept, "Keep only IT department"))
        self.pipeline.add_step(TransformationStep("Sort by Total", step5_sort, "Sort by total compensation descending"))
        
        self._refresh_steps_list()
        self.status_var.set("Sample pipeline loaded with 5 steps")
        
    def _refresh_steps_list(self):
        """Refresh the steps listbox."""
        self.steps_listbox.delete(0, tk.END)
        for idx, step in enumerate(self.pipeline.steps):
            prefix = "🔴 " if idx in self.pipeline.breakpoints else "   "
            status = ""
            if step.output_data is not None:
                status = "✓ "
            elif step.error:
                status = "✗ "
            
            self.steps_listbox.insert(tk.END, f"{prefix}{status}{idx+1}. {step.name}")
            
    def _on_step_select(self, event):
        """Handle step selection."""
        selection = self.steps_listbox.curselection()
        if selection:
            self.current_step = selection[0]
            self._display_step_data(self.current_step)
            
    def _display_step_data(self, step_index: int):
        """Display data for selected step."""
        if step_index >= len(self.pipeline.steps):
            return
            
        step = self.pipeline.steps[step_index]
        
        # Update step details
        self.step_details_text.delete(1.0, tk.END)
        details = f"Step: {step.name}\n"
        details += f"Description: {step.description}\n"
        if step.timestamp:
            details += f"Executed: {step.timestamp}\n"
        if step.error:
            details += f"Error: {step.error}\n"
        if step.changes:
            details += f"\nChanges detected:\n"
            for change in step.changes:
                details += f"  - {change}\n"
        self.step_details_text.insert(1.0, details)
        
        # Update flow view
        self._update_flow_view(step)
        
        # Update comparison view
        self._update_comparison_view(step)
        
        # Update changes view
        self._update_changes_view(step)
        
    def _update_flow_view(self, step: TransformationStep):
        """Update the Input → Transform → Output view."""
        # Input
        self.input_text.delete(1.0, tk.END)
        if step.input_data is not None:
            self.input_text.insert(1.0, self._format_data(step.input_data))
        
        # Transform
        self.transform_text.delete(1.0, tk.END)
        transform_info = f"Function: {step.name}\n\n"
        transform_info += f"Description:\n{step.description}\n\n"
        if step.changes:
            transform_info += "Changes:\n"
            for change in step.changes:
                transform_info += f"  {change}\n"
        self.transform_text.insert(1.0, transform_info)
        
        # Output
        self.output_text.delete(1.0, tk.END)
        if step.output_data is not None:
            self.output_text.insert(1.0, self._format_data(step.output_data))
        
    def _update_comparison_view(self, step: TransformationStep):
        """Update the side-by-side comparison view."""
        self.before_text.delete(1.0, tk.END)
        self.after_text.delete(1.0, tk.END)
        
        if step.input_data is not None:
            self.before_text.insert(1.0, self._format_data(step.input_data))
        
        if step.output_data is not None:
            self.after_text.insert(1.0, self._format_data(step.output_data))
            
    def _update_changes_view(self, step: TransformationStep):
        """Update the value changes highlight view."""
        self.changes_text.delete(1.0, tk.END)
        
        if not step.changes:
            self.changes_text.insert(1.0, "No changes detected in this step.")
            return
        
        self.changes_text.insert(tk.END, f"Changes in: {step.name}\n", "header")
        self.changes_text.insert(tk.END, f"{'-' * 60}\n\n")
        
        for change in step.changes:
            change_type = change.get('type', 'unknown')
            
            if change_type == 'shape':
                self.changes_text.insert(tk.END, "Data shape changed:\n", "modified")
                self.changes_text.insert(tk.END, f"  Before: {change['old']}\n")
                self.changes_text.insert(tk.END, f"  After:  {change['new']}\n\n")
                
            elif change_type == 'columns_added':
                self.changes_text.insert(tk.END, "Columns added:\n", "added")
                for col in change['columns']:
                    self.changes_text.insert(tk.END, f"  + {col}\n", "added")
                self.changes_text.insert(tk.END, "\n")
                
            elif change_type == 'columns_removed':
                self.changes_text.insert(tk.END, "Columns removed:\n", "removed")
                for col in change['columns']:
                    self.changes_text.insert(tk.END, f"  - {col}\n", "removed")
                self.changes_text.insert(tk.END, "\n")
                
            else:
                self.changes_text.insert(tk.END, f"{change}\n\n", "modified")
                
    def _format_data(self, data: Any) -> str:
        """Format data for display."""
        if isinstance(data, pd.DataFrame):
            return data.to_string()
        elif isinstance(data, (dict, list)):
            return json.dumps(data, indent=2)
        else:
            return str(data)
            
    def _execute_pipeline(self):
        """Execute all steps in the pipeline."""
        if self.sample_data is None:
            messagebox.showwarning("No Data", "Please load data first")
            return
        
        self.pipeline.execute(self.sample_data)
        self._refresh_steps_list()
        self._draw_logic_path()
        self.status_var.set(f"Pipeline executed: {len(self.pipeline.steps)} steps completed")
        
        # Select first step
        self.steps_listbox.selection_clear(0, tk.END)
        self.steps_listbox.selection_set(0)
        self._display_step_data(0)
        
    def _step_next(self):
        """Execute next step only."""
        if self.sample_data is None:
            messagebox.showwarning("No Data", "Please load data first")
            return
        
        # Find next unexecuted step
        next_step = None
        for idx, step in enumerate(self.pipeline.steps):
            if step.output_data is None:
                next_step = idx
                break
        
        if next_step is not None:
            # Execute up to and including this step
            data = self.sample_data
            for idx in range(next_step + 1):
                if self.pipeline.steps[idx].output_data is None:
                    data = self.pipeline.steps[idx].execute(data)
            
            self._refresh_steps_list()
            self.steps_listbox.selection_clear(0, tk.END)
            self.steps_listbox.selection_set(next_step)
            self._display_step_data(next_step)
            self.status_var.set(f"Executed step {next_step + 1}: {self.pipeline.steps[next_step].name}")
        else:
            messagebox.showinfo("Complete", "All steps have been executed")
            
    def _run_to_breakpoint(self):
        """Run until hitting a breakpoint."""
        if self.sample_data is None:
            messagebox.showwarning("No Data", "Please load data first")
            return
        
        if not self.pipeline.breakpoints:
            messagebox.showinfo("No Breakpoints", "No breakpoints set. Use double-click to set breakpoints.")
            return
        
        self.pipeline.execute(self.sample_data, stop_at_breakpoint=True)
        self._refresh_steps_list()
        self.status_var.set("Execution stopped at breakpoint")
        
    def _reset_pipeline(self):
        """Reset pipeline execution."""
        for step in self.pipeline.steps:
            step.input_data = None
            step.output_data = None
            step.changes = []
            step.error = None
            step.timestamp = None
        
        self._refresh_steps_list()
        self.path_canvas.delete("all")
        self.status_var.set("Pipeline reset")
        
    def _toggle_breakpoint(self, event):
        """Toggle breakpoint on double-click."""
        selection = self.steps_listbox.curselection()
        if selection:
            step_index = selection[0]
            self.pipeline.toggle_breakpoint(step_index)
            self._refresh_steps_list()
            
    def _draw_logic_path(self):
        """Draw the logic path visualization."""
        self.path_canvas.delete("all")
        
        x_start = 50
        y_start = 50
        box_width = 200
        box_height = 60
        y_spacing = 30
        
        for idx, step in enumerate(self.pipeline.steps):
            y = y_start + idx * (box_height + y_spacing)
            
            # Determine box color based on status
            if step.error:
                fill_color = "#ffcccc"
            elif step.output_data is not None:
                fill_color = "#ccffcc"
            else:
                fill_color = "#e0e0e0"
            
            # Draw box
            self.path_canvas.create_rectangle(
                x_start, y,
                x_start + box_width, y + box_height,
                fill=fill_color,
                outline="black",
                width=2
            )
            
            # Draw step number
            self.path_canvas.create_text(
                x_start + 10, y + 10,
                text=f"Step {idx + 1}",
                anchor=tk.NW,
                font=("Arial", 8, "bold")
            )
            
            # Draw step name
            self.path_canvas.create_text(
                x_start + box_width / 2, y + 30,
                text=step.name,
                anchor=tk.CENTER,
                font=("Arial", 10)
            )
            
            # Draw arrow to next step
            if idx < len(self.pipeline.steps) - 1:
                self.path_canvas.create_line(
                    x_start + box_width / 2, y + box_height,
                    x_start + box_width / 2, y + box_height + y_spacing,
                    arrow=tk.LAST,
                    width=2
                )
            
            # Add breakpoint indicator
            if idx in self.pipeline.breakpoints:
                self.path_canvas.create_oval(
                    x_start - 20, y + box_height / 2 - 8,
                    x_start - 4, y + box_height / 2 + 8,
                    fill="red",
                    outline="darkred",
                    width=2
                )
        
        # Configure scroll region
        self.path_canvas.config(scrollregion=self.path_canvas.bbox("all"))
        
    def _load_csv(self):
        """Load CSV data file."""
        filename = filedialog.askopenfilename(
            title="Select CSV file",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            try:
                self.sample_data = pd.read_csv(filename)
                messagebox.showinfo("Success", f"Loaded {len(self.sample_data)} rows from CSV")
                self.status_var.set(f"Data loaded: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load CSV: {str(e)}")
                
    def _load_json(self):
        """Load JSON data file."""
        filename = filedialog.askopenfilename(
            title="Select JSON file",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        self.sample_data = pd.DataFrame(data)
                    else:
                        self.sample_data = data
                messagebox.showinfo("Success", "Loaded data from JSON")
                self.status_var.set(f"Data loaded: {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load JSON: {str(e)}")
                
    def _save_pipeline(self):
        """Save pipeline configuration."""
        messagebox.showinfo("Save Pipeline", "Pipeline save feature - to be implemented")
        
    def _load_pipeline(self):
        """Load pipeline configuration."""
        messagebox.showinfo("Load Pipeline", "Pipeline load feature - to be implemented")
        
    def _show_about(self):
        """Show about dialog."""
        about_text = """Data Transformation Debugger v1.0

A desktop application for debugging complex ETL logic 
with step-by-step visibility into data transformations.

Features:
• Step-by-step transformation tracking
• Input → Transform → Output view
• Side-by-side comparison
• Logic path visualization
• Breakpoint support
• Value change highlighting

Technology Stack:
• Python + Tkinter
• Pandas for transformations
• JSON for transformation rules"""
        
        messagebox.showinfo("About", about_text)


def main():
    """Main application entry point."""
    root = tk.Tk()
    app = DataTransformationDebugger(root)
    root.mainloop()


if __name__ == "__main__":
    main()
