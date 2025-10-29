# Developer Guide - Data Transformation Debugger

## For Developers Who Want to Extend the Application

This guide is for Python developers who want to customize, extend, or integrate the Data Transformation Debugger into their own workflows.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Core Classes](#core-classes)
3. [Adding Custom Transformations](#adding-custom-transformations)
4. [Extending the UI](#extending-the-ui)
5. [Integration Patterns](#integration-patterns)
6. [API Reference](#api-reference)
7. [Best Practices](#best-practices)

---

## Architecture Overview

### Design Pattern

The application follows a Model-View-Controller (MVC) architecture:

- **Model**: `TransformationStep`, `TransformationPipeline` (business logic)
- **View**: Tkinter UI components (presentation)
- **Controller**: `DataTransformationDebugger` (coordination)

### Class Hierarchy

```
DataTransformationDebugger (Main Application)
├── TransformationPipeline (Pipeline Management)
│   └── TransformationStep (Individual Steps)
└── Tkinter UI Components (User Interface)
```

### Data Flow

```
User Input → UI Event → Controller Method → Pipeline/Step Model → Data Transformation → UI Update
```

---

## Core Classes

### TransformationStep

Represents a single transformation with tracking capabilities.

```python
class TransformationStep:
    def __init__(self, name: str, func: Callable, description: str = "")
    def execute(self, data: Any) -> Any
    def _detect_changes(self) -> List[Dict[str, Any]]
```

**Key Attributes**:
- `name`: Human-readable step name
- `func`: Transformation function
- `description`: What the transformation does
- `input_data`: Data before transformation
- `output_data`: Data after transformation
- `changes`: List of detected changes
- `timestamp`: When step was executed
- `error`: Error message if failed

**Example Usage**:

```python
def uppercase_names(df):
    df = df.copy()
    df['name'] = df['name'].str.upper()
    return df

step = TransformationStep(
    name="Uppercase Names",
    func=uppercase_names,
    description="Convert all names to uppercase"
)
```

### TransformationPipeline

Manages a sequence of transformation steps.

```python
class TransformationPipeline:
    def __init__(self, name: str = "Pipeline")
    def add_step(self, step: TransformationStep)
    def execute(self, data: Any, stop_at_breakpoint: bool = False) -> Any
    def get_step_data(self, step_index: int) -> tuple
    def toggle_breakpoint(self, step_index: int)
```

**Key Attributes**:
- `name`: Pipeline name
- `steps`: List of TransformationStep objects
- `initial_data`: Original input data
- `breakpoints`: Set of step indices with breakpoints

**Example Usage**:

```python
pipeline = TransformationPipeline("Data Cleaning")
pipeline.add_step(step1)
pipeline.add_step(step2)
pipeline.execute(my_data)
```

### DataTransformationDebugger

Main application controller.

**Key Methods**:
- `_setup_ui()`: Initialize user interface
- `_execute_pipeline()`: Run all steps
- `_step_next()`: Execute next unexecuted step
- `_display_step_data()`: Update UI with step data
- `_load_csv()`, `_load_json()`: Data loading

---

## Adding Custom Transformations

### Basic Custom Transformation

```python
def my_transform(df):
    """
    Custom transformation function.
    
    Args:
        df: Pandas DataFrame
    
    Returns:
        Transformed DataFrame
    """
    df = df.copy()  # Always work on a copy
    
    # Your transformation logic
    df['new_column'] = df['old_column'] * 2
    df = df[df['value'] > 0]
    
    return df

# Add to pipeline
step = TransformationStep(
    name="My Custom Transform",
    func=my_transform,
    description="Doubles old_column and filters positive values"
)
pipeline.add_step(step)
```

### Advanced: Parameterized Transformations

```python
def create_filter_transform(column, threshold):
    """Factory function for creating parameterized transforms."""
    def filter_transform(df):
        df = df.copy()
        return df[df[column] > threshold]
    
    filter_transform.__doc__ = f"Filter {column} > {threshold}"
    return filter_transform

# Create and add parameterized steps
step1 = TransformationStep(
    name=f"Filter Age > 30",
    func=create_filter_transform('age', 30),
    description="Keep only records where age > 30"
)

step2 = TransformationStep(
    name=f"Filter Salary > 50000",
    func=create_filter_transform('salary', 50000),
    description="Keep only records where salary > 50000"
)

pipeline.add_step(step1)
pipeline.add_step(step2)
```

### Working with Different Data Types

```python
# DataFrame transformation
def df_transform(df):
    return df.copy()

# Dictionary transformation
def dict_transform(data):
    return {k: v * 2 for k, v in data.items()}

# List transformation
def list_transform(data):
    return [x * 2 for x in data]

# The application handles all these types
```

### Error Handling in Transformations

```python
def safe_transform(df):
    """Transformation with error handling."""
    try:
        df = df.copy()
        # Risky operation
        df['result'] = df['value'] / df['divisor']
        return df
    except ZeroDivisionError:
        # Let the error propagate - it will be caught by TransformationStep
        raise
    except KeyError as e:
        raise KeyError(f"Required column missing: {e}")

# The application will catch and display the error
```

---

## Extending the UI

### Adding a New Tab

```python
def _create_data_view_panel(self, parent):
    """Extended to add custom tab."""
    self.notebook = ttk.Notebook(parent)
    self.notebook.pack(fill=tk.BOTH, expand=True)
    
    # Existing tabs...
    
    # Add your custom tab
    self.my_custom_tab = ttk.Frame(self.notebook)
    self.notebook.add(self.my_custom_tab, text="My Custom View")
    self._create_my_custom_view(self.my_custom_tab)

def _create_my_custom_view(self, parent):
    """Create your custom view."""
    label = ttk.Label(parent, text="My Custom View")
    label.pack()
    
    self.custom_text = scrolledtext.ScrolledText(parent)
    self.custom_text.pack(fill=tk.BOTH, expand=True)
```

### Adding Custom Visualizations

```python
def _create_custom_visualization(self, parent):
    """Add a custom chart or visualization."""
    canvas = tk.Canvas(parent, bg="white")
    canvas.pack(fill=tk.BOTH, expand=True)
    
    # Draw custom visualization
    # Example: Step execution timeline
    for idx, step in enumerate(self.pipeline.steps):
        x = 50 + idx * 100
        y = 50
        canvas.create_rectangle(x, y, x+80, y+40, fill="lightblue")
        canvas.create_text(x+40, y+20, text=step.name)
```

### Adding Menu Items

```python
def _create_menu(self):
    """Extended menu creation."""
    menubar = tk.Menu(self.root)
    self.root.config(menu=menubar)
    
    # Add custom menu
    custom_menu = tk.Menu(menubar, tearoff=0)
    menubar.add_cascade(label="Custom", menu=custom_menu)
    custom_menu.add_command(label="My Feature", command=self._my_feature)

def _my_feature(self):
    """Your custom feature."""
    messagebox.showinfo("Custom Feature", "My custom functionality")
```

---

## Integration Patterns

### Pattern 1: Programmatic Pipeline Creation

```python
def create_pipeline_from_config(config_dict):
    """Create pipeline from configuration."""
    pipeline = TransformationPipeline(config_dict['name'])
    
    for step_config in config_dict['steps']:
        # Load transformation function by name
        func = load_transform_function(step_config['function'])
        step = TransformationStep(
            name=step_config['name'],
            func=func,
            description=step_config.get('description', '')
        )
        pipeline.add_step(step)
    
    return pipeline
```

### Pattern 2: Automated Testing

```python
import unittest

class TestTransformations(unittest.TestCase):
    def setUp(self):
        self.pipeline = TransformationPipeline("Test")
        self.test_data = pd.DataFrame({'value': [1, 2, 3]})
    
    def test_double_values(self):
        step = TransformationStep(
            "Double", 
            lambda df: df.assign(value=df['value'] * 2)
        )
        result = step.execute(self.test_data)
        expected = pd.DataFrame({'value': [2, 4, 6]})
        pd.testing.assert_frame_equal(result, expected)
```

### Pattern 3: CLI Integration

```python
import argparse

def cli_main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data', required=True)
    parser.add_argument('--pipeline', required=True)
    parser.add_argument('--output')
    
    args = parser.parse_args()
    
    # Load data
    data = pd.read_csv(args.data)
    
    # Load and execute pipeline
    pipeline = load_pipeline(args.pipeline)
    result = pipeline.execute(data)
    
    # Save output
    if args.output:
        result.to_csv(args.output, index=False)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cli_main()
    else:
        # Launch GUI
        main()
```

### Pattern 4: REST API Wrapper

```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/transform', methods=['POST'])
def transform_data():
    data = pd.DataFrame(request.json['data'])
    pipeline_config = request.json['pipeline']
    
    pipeline = create_pipeline_from_config(pipeline_config)
    result = pipeline.execute(data)
    
    return jsonify({
        'result': result.to_dict('records'),
        'steps': [
            {
                'name': step.name,
                'changes': step.changes,
                'error': step.error
            }
            for step in pipeline.steps
        ]
    })
```

---

## API Reference

### TransformationStep API

```python
# Constructor
TransformationStep(name: str, func: Callable, description: str = "")

# Methods
execute(data: Any) -> Any  # Execute transformation
_detect_changes() -> List[Dict[str, Any]]  # Detect changes

# Attributes
.name: str  # Step name
.func: Callable  # Transformation function
.description: str  # Step description
.input_data: Any  # Input data
.output_data: Any  # Output data
.changes: List[Dict]  # Detected changes
.timestamp: str  # Execution timestamp
.error: Optional[str]  # Error message
```

### TransformationPipeline API

```python
# Constructor
TransformationPipeline(name: str = "Pipeline")

# Methods
add_step(step: TransformationStep)  # Add step to pipeline
execute(data: Any, stop_at_breakpoint: bool = False) -> Any
get_step_data(step_index: int) -> tuple  # Get (input, output)
toggle_breakpoint(step_index: int)  # Toggle breakpoint

# Attributes
.name: str  # Pipeline name
.steps: List[TransformationStep]  # List of steps
.initial_data: Any  # Original input data
.breakpoints: Set[int]  # Breakpoint indices
```

---

## Best Practices

### 1. Transformation Functions

✅ **DO**:
- Always work on a copy: `df = df.copy()`
- Return the transformed data
- Include docstrings
- Handle errors gracefully
- Keep transformations focused (single responsibility)

❌ **DON'T**:
- Modify input data in place
- Return None
- Perform I/O operations
- Include GUI code in transformations
- Create overly complex multi-purpose functions

### 2. Pipeline Design

✅ **DO**:
- Break complex operations into multiple steps
- Give steps descriptive names
- Add meaningful descriptions
- Order steps logically
- Test each step independently

❌ **DON'T**:
- Create monolithic transformation steps
- Use generic names like "Step 1"
- Skip descriptions
- Create circular dependencies
- Assume step order doesn't matter

### 3. Error Handling

✅ **DO**:
- Let errors propagate naturally
- Provide informative error messages
- Validate input data early
- Log errors with context
- Test edge cases

❌ **DON'T**:
- Silently catch and ignore errors
- Return partial results on error
- Use bare except clauses
- Assume data format
- Skip error checking

### 4. Performance

✅ **DO**:
- Work with data samples during development
- Profile slow transformations
- Use vectorized operations
- Cache expensive computations
- Consider memory usage

❌ **DON'T**:
- Load entire large datasets unnecessarily
- Use loops where vectorization works
- Keep all intermediate data in memory
- Ignore performance metrics
- Optimize prematurely

### 5. Code Organization

✅ **DO**:
- Separate transformation logic from UI
- Use factory functions for parameterized transforms
- Create reusable transformation libraries
- Document expected data formats
- Version your transformation code

❌ **DON'T**:
- Mix business logic with UI code
- Hard-code configuration values
- Create god classes
- Skip type hints
- Forget to document assumptions

---

## Example: Complete Custom Extension

Here's a complete example of extending the application:

```python
# custom_transforms.py

import pandas as pd
from typing import Callable

def create_outlier_removal(column: str, std_devs: float = 3):
    """Create an outlier removal transformation."""
    def remove_outliers(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        mean = df[column].mean()
        std = df[column].std()
        lower = mean - (std_devs * std)
        upper = mean + (std_devs * std)
        return df[(df[column] >= lower) & (df[column] <= upper)]
    
    remove_outliers.__doc__ = f"Remove outliers from {column} (>{std_devs} std devs)"
    return remove_outliers

def create_normalize(column: str):
    """Create a normalization transformation."""
    def normalize(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        min_val = df[column].min()
        max_val = df[column].max()
        df[f'{column}_normalized'] = (df[column] - min_val) / (max_val - min_val)
        return df
    
    return normalize

# custom_app.py

from data_transformation_debugger import DataTransformationDebugger, TransformationPipeline, TransformationStep
from custom_transforms import create_outlier_removal, create_normalize

class CustomDebugger(DataTransformationDebugger):
    def _load_sample_pipeline(self):
        """Load custom sample pipeline."""
        self.sample_data = pd.DataFrame({
            'id': range(1, 11),
            'value': [10, 12, 15, 100, 18, 20, 22, 25, 28, 30]  # 100 is outlier
        })
        
        # Add custom transformation steps
        self.pipeline.add_step(TransformationStep(
            "Remove Outliers",
            create_outlier_removal('value', std_devs=2),
            "Remove values more than 2 std devs from mean"
        ))
        
        self.pipeline.add_step(TransformationStep(
            "Normalize Values",
            create_normalize('value'),
            "Normalize values to 0-1 range"
        ))
        
        self._refresh_steps_list()

if __name__ == "__main__":
    root = tk.Tk()
    app = CustomDebugger(root)
    root.mainloop()
```

---

## Conclusion

This application is designed to be extensible. The clean separation between transformation logic, pipeline management, and UI makes it easy to:

- Add custom transformations
- Create domain-specific pipelines
- Integrate with existing tools
- Build automated testing
- Create CLI or API versions

For questions or contributions, review the main codebase and experiment with the examples provided.

**Happy Coding! 💻🚀**
