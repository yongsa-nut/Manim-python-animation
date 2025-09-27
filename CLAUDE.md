# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is the Python 101 Educational Animation System - an interactive visual teaching platform for Python programming fundamentals using **Manim (Mathematical Animation Engine)** for creating step-by-step animated explanations of Python code execution.

## Current Status

**IMPLEMENTED AND WORKING:** This project has been successfully implemented with fully functional conditional animation examples in `conditional_animation_final4.py`. All core features are working.

## Technology Stack

- **Framework:** Manim Community Edition
- **Language:** Python
- **Animation Engine:** Manim (Mathematical Animation Engine)
- **Documentation:** https://www.manim.community/

## Important Documentation

**Always refer to the Manim Community documentation at https://www.manim.community/ for:**
- API reference and methods
- Animation techniques and best practices
- Built-in mobjects and their usage
- Rendering configuration options
- Examples and tutorials

## Project Initialization

When implementing this project, initialize with:
```bash
pip install manim
# or for development with extras:
pip install "manim[jupyterlab]"
```

## Core Development Commands

Use these Manim commands:
```bash
manim -pql python_animation.py PythonAnimation  # Preview with low quality
manim -pqm python_animation.py PythonAnimation  # Preview with medium quality
manim -pqh python_animation.py PythonAnimation  # Render high quality
manim -pqk python_animation.py PythonAnimation  # Render 4K quality
```

## Architecture

Follow this component structure from the PRD:

```
├── python_animation.py      # Main animation scene
├── main.py                  # Entry point and scene registry
├── components/
│   ├── code_panel.py        # Python code display (left side)
│   ├── memory_panel.py      # Variable visualization (top right)
│   ├── scratchpad_panel.py  # Calculations view (middle right)
│   ├── output_panel.py      # Terminal output (bottom right)
│   └── arrow_overlay.py     # Data flow indicators
└── utils/
    ├── syntax_highlighter.py # VS Code Dark+ theme
    └── animation_engine.py   # Step execution parser
```

## Key Implementation Guidelines

1. **Layout:** Use Manim's coordinate system with split view (40% code, 60% visualization)
2. **Animation:** Use Manim's animation methods with appropriate run_time parameters
3. **Code Highlighting:** Use Manim's Code mobject with VS Code Dark+ theme colors
4. **Memory Visualization:** Use VGroup and Text mobjects for variable states
5. **Output Panel:** Use Text mobject with Write animation for typewriter effect

## Python Topics to Implement

The PRD specifies these learning modules:
- Variables and assignment
- Lists and indexing
- Loops (for/while)
- Conditionals (if/elif/else)
- Functions and scope
- Recursion examples

## Manim-Specific Guidelines

When implementing with Manim:
- **Use Manim Community Edition:** Refer to https://www.manim.community/ for latest documentation
- **Coordinate System:** Manim uses a coordinate system with origin at center (-7 to 7 horizontally, -4 to 4 vertically)
- **Mobjects:** Use appropriate Manim mobjects (Text, Code, VGroup, Rectangle, Arrow, etc.)
- **Animations:** Leverage built-in animations (Write, Create, FadeIn, Transform, etc.)
- **Color Scheme:** Use Manim's color constants or define custom colors for VS Code Dark+ theme

## Testing Approach

For Manim animations:
- Test individual scene components in isolation
- Use `-n` flag to render specific animation segments
- Verify timing with preview quality before final render
- Check coordinate positioning and scaling

## Important Manim Development Notes

### **Performance and Timeout Management**
- **Critical:** Manim animations with multiple text transforms require extended timeouts
- **Standard timeout (2 minutes):** Insufficient for complex subtitle animations
- **Recommended timeout:** 5-8 minutes (`timeout=300000-480000`) for subtitle-heavy animations
- **Performance degradation:** Each additional animation increases render time significantly

### **Subtitle System Implementation**
- **Method:** Create `show_subtitle(text)` helper with `Transform` animations
- **Positioning:** Use `to_edge(DOWN, buff=0.5)` for bottom placement
- **Optimization:** Add `run_time=0.3` for faster transitions when needed
- **Performance cost:** Each subtitle change adds one animation to render queue

### **Manim-Specific Best Practices**
- **Caching system:** Manim automatically caches animations with same hash for faster re-renders
- **Animation counting:** Complex scenes can reach 60+ individual animations
- **Memory management:** Use `VGroup` for managing multiple related objects
- **Coordinate system:** Center origin (-7 to 7 horizontally, -4 to 4 vertically)

### **Arrow and Visual Elements**
- **Arrow heads:** Use `tip_length=0.2` for proportional, clean appearance
- **Curved arrows:** `CurvedArrow` with appropriate `angle` parameter for smooth curves
- **Color consistency:** Define color dictionary for consistent theming
- **Spacing:** Use generous `buff` values to prevent overlapping elements

### **Development Workflow**
- **Testing:** Always use `-pql` (low quality) for development and testing
- **Final render:** Use `-pqh` (high quality) only for final output
- **Debugging:** Check animation count in output logs to estimate render time
- **Syntax validation:** Use Python import test before long renders

### **Educational Animation Guidelines**
- **This IS a Manim project** - use Python and Manim's mathematical animation capabilities
- **Always consult https://www.manim.community/** for API reference and examples
- Focus on educational clarity with smooth mathematical animations
- Each concept should be a separate Scene class for modularity
- Use Manim's built-in features for mathematical precision and beauty
- Plan for extended render times when using educational subtitle systems

## 🚨 CRITICAL: Code Alignment Battle-Tested Solutions

### **THE #1 MANIM CHALLENGE: CODE ALIGNMENT**

After extensive testing and multiple failed attempts, we have discovered definitive solutions for code alignment in Manim educational animations.

### ✅ **GOLDEN RULE: Always Use VGroup with LEFT Alignment**

```python
# THE PROVEN FORMULA THAT WORKS:
lines = []
for line_text in code_lines:
    line = Text(line_text, font="Consolas", font_size=32, t2c=syntax_colors)
    lines.append(line)

code_group = VGroup(*lines)
code_group.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
code_group.move_to(target_position)
self.add(code_group)
```

### ❌ **FAILED APPROACHES (Documented for Future Avoidance):**

#### **Approach 1: Individual Text Elements + next_to() - ALWAYS FAILS**
```python
# DON'T DO THIS - Causes accumulating positioning errors
line4_num = Text("4:", font="Consolas", font_size=32, color='#D4D4D4')
line4_indent = Text("    ", font="Consolas", font_size=32, color='#D4D4D4')
line4_print = Text("print", font="Consolas", font_size=32, color='#DCDCAA')

line4_num.to_edge(LEFT, buff=1.0).shift(UP * 0.0)
line4_indent.next_to(line4_num, RIGHT, buff=0.5)  # ❌ Error accumulation starts here
line4_print.next_to(line4_indent, RIGHT, buff=0.0)  # ❌ Gets worse with each call
```
**Why it fails:** Each `next_to()` call introduces micro-positioning errors that accumulate, causing visible misalignment.

#### **Approach 2: Manual move_to() Positioning - ALWAYS FAILS**
```python
# DON'T DO THIS - Text objects have different intrinsic widths
line1.move_to(LEFT * 3 + UP * 2.4)
line2.move_to(LEFT * 3 + UP * 1.6)  # ❌ "LEFT * 3" isn't same left edge for different text!
line3.move_to(LEFT * 3 + UP * 0.8)  # ❌ Each line starts at different actual position
```
**Why it fails:** `LEFT * 3` positions the CENTER of each text object, not the left edge. Different text lengths = different left edges.

#### **Approach 3: Manim's Code Mobject for Individual Line Access - IMPOSSIBLE**
```python
# DON'T DO THIS - Code mobject doesn't expose individual lines
code = Code(code_string=python_code, language="python")
line1 = code.code[0]  # ❌ AttributeError: 'Code' object has no attribute 'code'
```
**Why it fails:** Manim's Code mobject is designed as a single unit, not for individual line highlighting.

### 🧠 **WHY VGroup Works (Technical Explanation):**

1. **Unified Coordinate System:** All text objects positioned relative to group center, not individual positions
2. **Automatic Text Metrics:** `aligned_edge=LEFT` uses actual text bounding boxes, not estimated positions
3. **Single Positioning Operation:** One `move_to()` call eliminates accumulation errors
4. **Manim's Internal Alignment:** VGroup uses Manim's built-in alignment algorithms designed for this exact purpose

### 🚨 **WARNING SIGNS You Have Alignment Issues:**

- Line numbers (1:, 2:, 3:) are not vertically aligned in a straight line
- Indented code lines (`print('A')`, `print('B')`) appear at wrong horizontal positions
- Text elements appear "floating" or disconnected from their line numbers
- Code looks unprofessional with inconsistent spacing

### 💡 **Best Practices for Educational Code Display:**

1. **Single Text Object Per Line:** Use one `Text()` object for entire line like `"4:       print('A')"`
2. **Built-in Syntax Highlighting:** Use `t2c` parameter instead of separate colored elements
3. **Container Reference:** Create a `Rectangle` container and position group relative to it
4. **Proper Indentation:** Include spaces in text strings rather than separate spacing elements

### 🎓 **Why This Matters for Education:**

- **Student Focus:** Misaligned code forces students to spend mental energy on formatting instead of logic
- **Professional Credibility:** Clean alignment builds trust in educational content
- **Accessibility:** Students with learning differences rely on clear visual structure
- **Cognitive Load:** Poor formatting increases mental effort required to parse code

### 📊 **Performance Impact of Alignment Approaches:**

- **VGroup Method:** ~31 animations, 2-3 minute render time ✅
- **Individual Elements:** ~60+ animations, 5-8 minute render time ❌
- **Manual Positioning:** Similar performance but visual quality fails ❌

### 🛠 **Debugging Alignment Issues:**

```python
# Add temporary debug guides to visualize alignment
guide_line = Line(start=[x_position, 3, 0], end=[x_position, -3, 0], color=RED)
self.add(guide_line)

# Add bounding boxes around text elements
for line in lines:
    rect = SurroundingRectangle(line, color=YELLOW, buff=0.05)
    self.add(rect)
```

### 🏆 **Success Stories:**

- **conditional_animation_final4.py:** Perfect alignment achieved using VGroup method
- **All 7 code lines:** Consistently aligned with proper indentation
- **Educational effectiveness:** Students can focus on Python logic, not formatting issues
- **Render performance:** Optimized 31-animation sequence