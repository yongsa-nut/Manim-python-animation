from manim import *
import re

class PythonAnimation(Scene):
    def construct(self):
        # Configuration
        self.code_lines = [
            "x = 1",
            "x = x + 1",
            "print(x)"
        ]

        # VS Code Dark+ theme colors
        self.colors = {
            'background': "#1e1e1e",
            'keyword': "#569CD6",      # Blue for keywords
            'variable': "#9CDCFE",      # Light blue for variables
            'number': "#B5CEA8",        # Green for numbers
            'string': "#CE9178",        # Orange for strings
            'function': "#DCDCAA",      # Yellow for functions
            'operator': "#D4D4D4",      # Light gray for operators
            'comment': "#6A9955",       # Green for comments
            'highlight': "#264f78",     # Highlight color
            'arrow_assignment': "#FF6B6B",  # Red for assignment arrows
            'arrow_output': "#4ECDC4",      # Cyan for output arrows
            'calculation': "#FFD93D"         # Yellow for calculations
        }

        # Set background
        self.camera.background_color = self.colors['background']

        # Create title
        title = Text("Python Code", font_size=36, color=self.colors['keyword'])
        title.to_edge(UP + LEFT, buff=0.5)

        # Create code display with line numbers, moved down more for arrow space
        code_group = self.create_code_display()
        code_group.next_to(title, DOWN, buff=1.2)  # More space below title
        code_group.to_edge(LEFT, buff=0.5)

        # Create subtitle area at bottom
        self.subtitle = Text("", font_size=24, color=WHITE)
        self.subtitle.to_edge(DOWN, buff=0.5)

        # Show initial setup
        self.show_subtitle("Setting up Python code execution...")
        self.play(Write(title))
        self.play(FadeIn(code_group))
        self.wait(1)

        # Execute animations for each line
        self.animate_line1(code_group)
        self.animate_line2(code_group)
        self.animate_line3(code_group)

        self.show_subtitle("Animation complete! Variable x now contains 2 and has been printed.")
        self.wait(3)

    def create_code_display(self):
        """Create the code display with syntax highlighting"""
        code_lines = VGroup()

        for i, line in enumerate(self.code_lines):
            line_number = Text(f"{i+1}", font_size=24, color=GRAY)
            code_text = self.create_syntax_highlighted_line(line)

            line_group = VGroup(line_number, code_text)
            line_group.arrange(RIGHT, buff=0.5)
            code_lines.add(line_group)

        code_lines.arrange(DOWN, aligned_edge=LEFT, buff=0.8)  # Increased vertical spacing
        return code_lines

    def create_syntax_highlighted_line(self, line):
        """Create a syntax-highlighted version of a line with extra spacing"""
        parts = []

        if "=" in line and "print" not in line:
            # Assignment statement
            left, right = line.split("=", 1)
            left = left.strip()
            right = right.strip()

            # Variable on left with extra space
            parts.append(Text(left, font_size=28, color=self.colors['variable']))
            parts.append(Text("  =  ", font_size=28, color=self.colors['operator']))  # More space around =

            # Parse right side
            if right.isdigit():
                parts.append(Text(right, font_size=28, color=self.colors['number']))
            else:
                # Handle expressions like "x + 1" with more spacing
                tokens = re.split(r'(\s+|\+|\-|\*|\/)', right)
                for token in tokens:
                    if token.strip() == "":
                        continue
                    elif token.strip() in ['+', '-', '*', '/']:
                        parts.append(Text(f"  {token.strip()}  ", font_size=28, color=self.colors['operator']))  # More space around operators
                    elif token.strip().isdigit():
                        parts.append(Text(token.strip(), font_size=28, color=self.colors['number']))
                    else:
                        parts.append(Text(token.strip(), font_size=28, color=self.colors['variable']))

        elif "print" in line:
            parts.append(Text("print", font_size=28, color=self.colors['function']))
            parts.append(Text(" ( ", font_size=28, color=self.colors['operator']))  # Space around parentheses
            # Extract variable name from print statement
            var = line[6:-1]  # Remove "print(" and ")"
            parts.append(Text(var, font_size=28, color=self.colors['variable']))
            parts.append(Text(" )", font_size=28, color=self.colors['operator']))

        result = VGroup(*parts)
        result.arrange(RIGHT, buff=0.15)  # Increased spacing between parts
        return result

    def create_memory_box(self, var_name, value):
        """Create a memory box showing variable and its value"""
        box = Rectangle(width=1.5, height=0.8, color=self.colors['variable'], stroke_width=2)

        var_text = Text(var_name, font_size=28, color=self.colors['variable'])  # Same as code
        equals = Text("=", font_size=28, color=self.colors['operator'])         # Same as code
        value_text = Text(str(value), font_size=28, color=self.colors['number']) # Same as code

        content = VGroup(var_text, equals, value_text)
        content.arrange(RIGHT, buff=0.1)
        content.move_to(box.get_center())

        return VGroup(box, content)

    def show_subtitle(self, text):
        """Update the subtitle text with animation"""
        new_subtitle = Text(text, font_size=24, color=WHITE)
        new_subtitle.to_edge(DOWN, buff=0.5)

        if hasattr(self, 'subtitle') and self.subtitle.text:
            self.play(Transform(self.subtitle, new_subtitle))
        else:
            self.subtitle = new_subtitle
            self.play(FadeIn(self.subtitle))

    def animate_line1(self, code_group):
        """Animate x = 1 with arrow from 1 to x"""
        line1 = code_group[0]

        # Highlight the line
        self.show_subtitle("Line 1: Assigning the value 1 to variable x")
        highlight = Rectangle(
            width=line1.width + 0.5,
            height=line1.height + 0.2,
            color=self.colors['highlight'],
            fill_opacity=0.3,
            stroke_width=2
        ).move_to(line1)

        self.play(FadeIn(highlight))
        self.wait(0.5)

        # Get positions for the arrow
        # Find the "1" in the line
        one_pos = line1[1][-1].get_center()  # Last element should be "1"
        x_pos = line1[1][0].get_center()     # First element should be "x"

        # Create arrow from above, starting from the TOP of "1"
        arrow = CurvedArrow(
            one_pos + UP * 0.1,    # Start from just above the "1" text
            x_pos + UP * 0.3,      # End above "x"
            angle=TAU/6,           # Curve downward
            color=self.colors['arrow_assignment'],
            stroke_width=4,
            tip_length=0.2         # Reduced arrow head size
        )

        # Create annotation "1" above the arrow
        annotation = Text("1", font_size=32, color=self.colors['arrow_assignment'], weight=BOLD)
        # Position annotation at the peak of the arrow curve
        arrow_midpoint = arrow.point_from_proportion(0.5)
        annotation.move_to(arrow_midpoint + UP * 0.3)

        # Animate arrow drawing with annotation
        self.show_subtitle("Assign 1 to x")
        self.play(Create(arrow, run_time=0.8))
        self.play(Write(annotation, run_time=0.5))
        self.wait(1.5)

        # Show memory box creation
        self.show_subtitle("Creating memory storage: x = 1")
        memory_box = self.create_memory_box("x", "1")
        memory_box.to_edge(RIGHT, buff=1)
        memory_box.shift(UP)

        self.play(FadeIn(memory_box))
        self.wait(1)

        # Clean up
        self.play(
            FadeOut(arrow),
            FadeOut(annotation),
            FadeOut(highlight),
            memory_box.animate.scale(0.8).to_edge(UR, buff=0.5)
        )
        self.wait(0.5)

        # Store memory box for later use
        self.memory_box = memory_box

    def animate_line2(self, code_group):
        """Animate x = x + 1 with calculation overlay"""
        line2 = code_group[1]

        # Highlight the line
        self.show_subtitle("Line 2: Calculating x + 1 and updating x")
        highlight = Rectangle(
            width=line2.width + 0.5,
            height=line2.height + 0.2,
            color=self.colors['highlight'],
            fill_opacity=0.3,
            stroke_width=2
        ).move_to(line2)

        self.play(FadeIn(highlight))
        self.wait(0.5)

        # Step 1: Draw arrow from memory x to the x in expression
        x_in_expr = line2[1][2]  # The x in "x + 1"

        # Arrow from memory to x in expression with better spacing
        memory_arrow = CurvedArrow(
            self.memory_box.get_left(),
            x_in_expr.get_center() + UP * 0.4,  # Higher endpoint
            angle=-TAU/5,  # Wider curve
            color=self.colors['calculation'],
            stroke_width=3,
            tip_length=0.2  # Reduced arrow head size
        )

        self.show_subtitle("Fetching current value of x from memory")
        self.play(Create(memory_arrow))
        self.wait(0.5)

        # Step 2: Show value "1" above the x (no strikethrough)
        self.show_subtitle("Substituting x with its value: 1")
        x_value = Text("1", font_size=24, color=self.colors['calculation'], weight=BOLD)
        x_value.next_to(x_in_expr, UP, buff=0.2)

        self.play(
            FadeOut(memory_arrow),
            Write(x_value)
        )
        self.wait(0.5)

        # Step 3: Add "+ 1 = 2" next to the existing "1" above x
        plus = Text("  +  ", font_size=24, color=self.colors['operator'])
        second_1 = Text("1", font_size=24, color=self.colors['calculation'])
        equals = Text("  =  ", font_size=24, color=self.colors['operator'])
        result = Text("2", font_size=28, color=self.colors['arrow_assignment'], weight=BOLD)

        # Position these elements next to the existing x_value
        plus.next_to(x_value, RIGHT, buff=0.1)
        second_1.next_to(plus, RIGHT, buff=0.1)
        equals.next_to(second_1, RIGHT, buff=0.1)
        result.next_to(equals, RIGHT, buff=0.1)

        # Animate adding the calculation parts
        self.show_subtitle("Computing: 1 + 1 = 2")
        self.play(
            Write(plus),
            Write(second_1),
            Write(equals),
            Write(result)
        )
        self.wait(1)

        # Group them for easier cleanup
        calc_parts = VGroup(plus, second_1, equals, result)

        # Step 4: Show assignment arrow 2 -> x with curve
        x_target = line2[1][0]  # The x on left side

        arrow_to_x = CurvedArrow(
            result.get_center() + DOWN * 0.2,
            x_target.get_center() + UP * 0.3,
            angle=TAU/3,
            color=self.colors['arrow_assignment'],
            stroke_width=4,
            tip_length=0.2  # Reduced arrow head size
        )

        # Annotation "2" on the arrow
        arrow_label = Text("2", font_size=32, color=self.colors['arrow_assignment'], weight=BOLD)
        arrow_midpoint = arrow_to_x.point_from_proportion(0.5)
        arrow_label.move_to(arrow_midpoint + LEFT * 0.3)

        self.show_subtitle("Assigning result 2 to variable x")
        self.play(Create(arrow_to_x))
        self.play(Write(arrow_label))
        self.wait(1)

        # Step 5: Update memory box from "x = 1" to "x = 2"
        # First show arrow from x (left side) to memory box
        self.show_subtitle("Updating memory: x changes from 1 to 2")
        memory_update_arrow = CurvedArrow(
            x_target.get_center() + UP * 0.2,
            self.memory_box.get_center() + LEFT * 0.3,
            angle=-TAU/8,
            color=self.colors['arrow_assignment'],
            stroke_width=3,
            tip_length=0.2  # Reduced arrow head size
        )

        self.play(Create(memory_update_arrow))
        self.wait(0.5)

        # Then update the memory box
        new_memory_box = self.create_memory_box("x", "2")
        new_memory_box.move_to(self.memory_box.get_center())
        new_memory_box.scale(0.8)

        self.play(
            Transform(self.memory_box, new_memory_box),
            FadeOut(memory_update_arrow)
        )
        self.wait(0.5)

        # Clean up
        self.play(
            FadeOut(x_value),       # The "1" above x
            FadeOut(calc_parts),    # The "+ 1 = 2" parts
            FadeOut(arrow_to_x),
            FadeOut(arrow_label),
            FadeOut(highlight)
        )
        self.wait(0.5)

    def animate_line3(self, code_group):
        """Animate print(x) with output arrow"""
        line3 = code_group[2]

        # Highlight the line
        self.show_subtitle("Line 3: Printing the value of x to the screen")
        highlight = Rectangle(
            width=line3.width + 0.5,
            height=line3.height + 0.2,
            color=self.colors['highlight'],
            fill_opacity=0.3,
            stroke_width=2
        ).move_to(line3)

        self.play(FadeIn(highlight))
        self.wait(0.5)

        # Step 1: Arrow from memory box to x in print(x)
        x_in_print = line3[1][2]  # The x inside print()

        fetch_arrow = CurvedArrow(
            self.memory_box.get_bottom(),
            x_in_print.get_center() + UP * 0.3,
            angle=-TAU/8,
            color=self.colors['calculation'],
            stroke_width=3,
            tip_length=0.2  # Reduced arrow head size
        )

        self.show_subtitle("Getting the current value of x from memory")
        self.play(Create(fetch_arrow))
        self.wait(0.5)

        # Show "2" annotation above the x (not below)
        self.show_subtitle("x contains the value 2")
        value_annotation = Text("2", font_size=28, color=self.colors['calculation'], weight=BOLD)
        value_annotation.next_to(x_in_print, UP, buff=0.2)

        self.play(
            Write(value_annotation),
            FadeOut(fetch_arrow)
        )
        self.wait(0.5)

        # Show calculation "print(2)" to the left of the line
        self.show_subtitle("Preparing to print: print(2)")
        print_calc = VGroup()
        print_text = Text("print(", font_size=24, color=self.colors['function'])
        print_value = Text("2", font_size=24, color=self.colors['calculation'], weight=BOLD)
        print_close = Text(")", font_size=24, color=self.colors['function'])

        print_calc_display = VGroup(print_text, print_value, print_close)
        print_calc_display.arrange(RIGHT, buff=0.05)
        print_calc_display.next_to(line3, LEFT, buff=0.8)  # To the left of the line

        self.play(Write(print_calc_display))
        self.wait(0.5)

        # Step 2: Create output area with terminal style and box
        output_label = Text("output:", font_size=22, color=self.colors['arrow_output'])
        output_value = Text("2", font_size=32, color=WHITE, weight=BOLD)

        output_content = VGroup(output_label, output_value)
        output_content.arrange(RIGHT, buff=0.3)

        # Create box around the output
        output_box = Rectangle(
            width=output_content.width + 0.6,
            height=output_content.height + 0.4,
            color=self.colors['arrow_output'],
            stroke_width=2,
            fill_opacity=0.1
        )
        output_box.move_to(output_content.get_center())

        output_group = VGroup(output_box, output_content)
        output_group.next_to(code_group, RIGHT, buff=1.5)
        output_group.shift(DOWN * 0.5)

        # Create curved arrow from print to output
        arrow = CurvedArrow(
            line3.get_right() + RIGHT * 0.1,
            output_group.get_left() + LEFT * 0.1,
            angle=-TAU/8,
            color=self.colors['arrow_output'],
            stroke_width=4,
            tip_length=0.2  # Reduced arrow head size
        )

        # Add label on arrow
        arrow_text = Text("output", font_size=20, color=self.colors['arrow_output'])
        arrow_midpoint = arrow.point_from_proportion(0.5)
        arrow_text.move_to(arrow_midpoint + DOWN * 0.3)

        self.show_subtitle("Sending output to the screen")
        self.play(Create(arrow))
        self.play(Write(arrow_text))
        self.wait(0.5)

        self.show_subtitle("Output displayed: 2")
        self.play(Write(output_group))
        self.wait(2)

        # Final cleanup - keep output visible
        self.play(
            FadeOut(highlight),
            FadeOut(arrow),
            FadeOut(arrow_text),
            FadeOut(value_annotation),
            FadeOut(print_calc_display)
        )
        self.wait(0.5)