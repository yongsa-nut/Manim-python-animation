# Conditional Animation Script - Python 101 Educational System

## Code Example
```python
x = 5
y = 1
if x > y:
  print('A')
else:
  print('B')
print('Done')
```

## Layout Design
```
┌────────────────────────┬────────────────────────┐
│                        │                        │
│                        │   Memory Box           │
│   Code Display         │   (Top Right)          │
│   (Left Side)          │   ┌─────────────────┐   │
│   1: x  =  5           │   │ x = 5           │   │
│   2: y  =  1           │   │ y = 1           │   │
│   3: if  x  >  y:      │   └─────────────────┘   │
│   4:   print ( 'A' )   │                        │
│   5: else:             │   Scratchpad Area      │
│   6:   print ( 'B' )   │   (Right Side)         │
│   7: print ( 'Done' )  │   - Comparisons        │
│                        │   - Branch decisions   │
│                        │                        │
│                        │   ┌─────────────────┐   │
│                        │   │ output: A       │   │
│                        │   │ output: Done    │   │
│                        │   └─────────────────┘   │
└────────────────────────┴────────────────────────┘
```

## Animation Sequence & Subtitles

### Step 1: Line 1 - `x  =  5`
**Animation:**
1. Highlight line 1 with rectangle overlay
2. Curved red arrow from TOP of "5" → "x"
3. Memory box appears top-right: `x = 5` (font size 28)
4. Clean up arrow

**Subtitle:** "Line 1: Assigning the value 5 to variable x"

**Duration:** 2.0 seconds

---

### Step 2: Line 2 - `y  =  1`
**Animation:**
1. Highlight line 2 with rectangle overlay
2. Curved red arrow from TOP of "1" → "y"
3. Memory box updates to show both: `x = 5, y = 1`
4. Clean up arrow

**Subtitle:** "Line 2: Assigning the value 1 to variable y"

**Duration:** 2.0 seconds

---

### Step 3: Line 3 - `if  x  >  y:`
**Animation:**
1. Highlight line 3 with rectangle overlay
2. Yellow arrow from memory box → first "x" in condition
3. Value "5" appears ABOVE the "x"
4. Yellow arrow from memory box → "y" in condition
5. Value "1" appears ABOVE the "y"
6. Comparison "5 > 1" appears in scratchpad area (right side)
7. Result "True" appears next to comparison with green checkmark
8. Green arrow points to the if block (line 4) indicating chosen path
9. Red crossed-out arrow points to else block (line 6) indicating skipped path

**Subtitle:** "Line 3: Evaluating condition - x (5) is greater than y (1), so condition is True"

**Duration:** 4.0 seconds

---

### Step 4: Line 4 - `print ( 'A' )`
**Animation:**
1. Highlight line 4 with rectangle overlay
2. Show "Executing if block" in scratchpad
3. Calculation "print('A')" appears to the LEFT of line 4
4. Cyan arrow from print statement → bordered output box
5. Output box displays: `output: A` (with border and fill)
6. Clean up calculation elements, keep output visible

**Subtitle:** "Line 4: Since condition was True, executing the if block - printing 'A'"

**Duration:** 2.5 seconds

---

### Step 5: Line 5-6 - `else:` and `print ( 'B' )`
**Animation:**
1. Highlight lines 5-6 with grayed-out rectangle overlay
2. Show "Skipping else block" in scratchpad with strikethrough
3. No execution animation for line 6

**Subtitle:** "Lines 5-6: Since condition was True, the else block is skipped"

**Duration:** 1.5 seconds

---

### Step 6: Line 7 - `print ( 'Done' )`
**Animation:**
1. Highlight line 7 with rectangle overlay
2. Calculation "print('Done')" appears to the LEFT of line 7
3. Cyan arrow from print statement → bordered output box
4. Output box updates to show both outputs:
   ```
   output: A
   output: Done
   ```
5. Clean up calculation elements

**Subtitle:** "Line 7: After the conditional block, continuing with the rest of the program - printing 'Done'"

**Duration:** 2.5 seconds

---

## Visual Design Specifications

### Colors (VS Code Dark+ Theme)
- **Keywords** (`if`, `else`): Blue (`#569CD6`)
- **Variables** (`x`, `y`): Light blue (`#9CDCFE`)
- **Numbers** (`5`, `1`): Green (`#B5CEA8`)
- **Strings** (`'A'`, `'B'`, `'Done'`): Orange (`#CE9178`)
- **Functions** (`print`): Yellow (`#DCDCAA`)
- **Operators** (`>`, `=`): Light gray (`#D4D4D4`)

### Arrow Colors
- **Red** (`#FF6B6B`): Assignment arrows (value → variable)
- **Yellow** (`#FFD93D`): Value fetching arrows (memory → expression)
- **Cyan** (`#4ECDC4`): Output arrows (print → output)
- **Green** (`#4CAF50`): True condition path indicator
- **Red with X** (`#F44336`): False condition path indicator (crossed out)

### Special Visual Elements
- **Condition Evaluation**: Use scratchpad area for "5 > 1 = True" with green checkmark
- **Path Indicators**: Green arrow to chosen branch, red crossed arrow to skipped branch
- **Grayed Blocks**: Skipped else block shown with reduced opacity
- **Memory Persistence**: Both x and y remain visible in memory throughout

### Animation Timing
- **Line Highlight**: 0.5 seconds
- **Variable Assignment**: 1.5 seconds
- **Condition Evaluation**: 3.0 seconds (most complex step)
- **Print Statements**: 2.0 seconds
- **Pause Between Steps**: 0.5 seconds

## Total Animation Duration
Approximately 15 seconds for complete execution

## Educational Learning Objectives
1. **Variable Storage**: Understanding how variables store values in memory
2. **Condition Evaluation**: How if statements evaluate boolean expressions
3. **Branching Logic**: Understanding that only one path executes
4. **Program Flow**: Sequential execution with conditional branching
5. **Memory Persistence**: Variables remain available throughout program execution

## Technical Implementation Notes
- Use Manim's `Code` mobject for syntax highlighting
- Implement curved arrows with `tip_length=0.2`
- Use `VGroup` for managing memory box contents
- Employ `Transform` animations for smooth subtitle transitions
- Add extended timeout (5-8 minutes) for subtitle-heavy animations
- Position all calculations ABOVE code lines for clarity
- Use bordered rectangles for output display with cyan styling