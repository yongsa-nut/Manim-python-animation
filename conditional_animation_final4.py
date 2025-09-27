from manim import *

class ConditionalAnimationFinal4(Scene):
    def construct(self):
        # Set dark background
        self.camera.background_color = '#1E1E1E'

        # Color scheme
        COLORS = {
            'line_num': '#D4D4D4',
            'keyword': '#569CD6',
            'variable': '#9CDCFE',
            'number': '#B5CEA8',
            'string': '#CE9178',
            'function': '#DCDCAA',
            'operator': '#D4D4D4',
            'arrow_assign': '#FF6B6B',
            'arrow_fetch': '#FFD93D',
            'arrow_output': '#4ECDC4',
            'arrow_true': '#4CAF50',
            'arrow_false': '#F44336'
        }

        # Define target position for code group (without visible container)
        code_target_position = LEFT * 3

        # Create all code lines with proper syntax highlighting
        line1 = Text("1: x = 5", font="Consolas", font_size=32,
                    t2c={"1:": COLORS['line_num'], "x": COLORS['variable'], "=": COLORS['operator'], "5": COLORS['number']})

        line2 = Text("2: y = 1", font="Consolas", font_size=32,
                    t2c={"2:": COLORS['line_num'], "y": COLORS['variable'], "=": COLORS['operator'], "1": COLORS['number']})

        line3 = Text("3: if x > y:", font="Consolas", font_size=32,
                    t2c={"3:": COLORS['line_num'], "if": COLORS['keyword'], "x": COLORS['variable'], ">": COLORS['operator'], "y": COLORS['variable']})

        line4 = Text("4:       print('A')", font="Consolas", font_size=32,
                    t2c={"4:": COLORS['line_num'], "print": COLORS['function'], "'A'": COLORS['string']})

        line5 = Text("5: else:", font="Consolas", font_size=32,
                    t2c={"5:": COLORS['line_num'], "else": COLORS['keyword']})

        line6 = Text("6:       print('B')", font="Consolas", font_size=32,
                    t2c={"6:": COLORS['line_num'], "print": COLORS['function'], "'B'": COLORS['string']})

        line7 = Text("7: print('Done')", font="Consolas", font_size=32,
                    t2c={"7:": COLORS['line_num'], "print": COLORS['function'], "'Done'": COLORS['string']})

        # Use VGroup with perfect left alignment - this is the key solution!
        code_group = VGroup(line1, line2, line3, line4, line5, line6, line7)
        code_group.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        code_group.move_to(code_target_position)
        self.add(code_group)

        # Memory box (top right)
        memory_box = Rectangle(width=2.8, height=1.5, color=COLORS['line_num'], fill_opacity=0.1)
        memory_box.to_edge(RIGHT, buff=1.0).to_edge(UP, buff=0.8)
        memory_text = Text("Memory", font="Consolas", font_size=24, color=COLORS['line_num'])
        memory_text.next_to(memory_box, UP, buff=0.1)

        # Output box (bottom right)
        output_box = Rectangle(width=2.8, height=2, color=COLORS['arrow_output'], fill_opacity=0.1)
        output_box.to_edge(RIGHT, buff=1.0).to_edge(DOWN, buff=1.2)
        output_text = Text("Output", font="Consolas", font_size=24, color=COLORS['arrow_output'])
        output_text.next_to(output_box, UP, buff=0.1)

        self.add(memory_box, memory_text, output_box, output_text)

        # Subtitle
        subtitle = Text("", font="Consolas", font_size=20, color=COLORS['line_num'])
        subtitle.to_edge(DOWN, buff=0.5)
        self.add(subtitle)

        def show_subtitle(text):
            new_subtitle = Text(text, font="Consolas", font_size=20, color=COLORS['line_num'])
            new_subtitle.to_edge(DOWN, buff=0.5)
            self.play(Transform(subtitle, new_subtitle), run_time=0.3)

        # Animation sequence
        memory_vars = VGroup()
        memory_vars.move_to(memory_box.get_center())

        # Step 1: x = 5
        show_subtitle("Line 1: Assigning the value 5 to variable x")
        highlight1 = SurroundingRectangle(line1, color=COLORS['keyword'], fill_opacity=0.2)
        self.play(Create(highlight1))

        # Add to memory
        x_var = Text("x = 5", font="Consolas", font_size=28, color=COLORS['variable'])
        x_var.move_to(memory_box.get_center() + UP * 0.3)
        memory_vars.add(x_var)
        self.play(Write(x_var))
        self.play(FadeOut(highlight1))
        self.wait(0.5)

        # Step 2: y = 1
        show_subtitle("Line 2: Assigning the value 1 to variable y")
        highlight2 = SurroundingRectangle(line2, color=COLORS['keyword'], fill_opacity=0.2)
        self.play(Create(highlight2))

        # Add to memory
        y_var = Text("y = 1", font="Consolas", font_size=28, color=COLORS['variable'])
        y_var.move_to(memory_box.get_center() + DOWN * 0.3)
        memory_vars.add(y_var)
        self.play(Write(y_var))
        self.play(FadeOut(highlight2))
        self.wait(0.5)

        # Step 3: if x > y condition
        show_subtitle("Line 3: Evaluating condition - x (5) > y (1) is True")
        highlight3 = SurroundingRectangle(line3, color=COLORS['keyword'], fill_opacity=0.2)
        self.play(Create(highlight3))

        # Show comparison - positioned right next to the condition
        comparison = Text("5 > 1 = True", font="Consolas", font_size=24, color=COLORS['arrow_true'])
        comparison.next_to(line3, RIGHT, buff=1.0)  # Position directly to the right of the if statement
        self.play(Write(comparison))

        # Green arrow from end of comparison to end of print('A') - avoiding text crossing
        true_arrow = CurvedArrow(
            start_point=comparison.get_right() + RIGHT * 0.1,  # Start from end of "True"
            end_point=line4.get_right() + RIGHT * 0.1,         # Point to end of print('A')
            color=COLORS['arrow_true'],
            tip_length=0.3,  # Bigger arrow head
            stroke_width=6,  # Thicker arrow line
            angle=-TAU/8  # Gentle curve to avoid crossing text
        )
        self.play(Create(true_arrow))

        # No red arrow - keep it clean and simple

        self.play(FadeOut(highlight3))
        self.wait(1)

        # Step 4: Execute print('A')
        show_subtitle("Line 4: Executing the if block - printing 'A'")
        highlight4 = SurroundingRectangle(line4, color=COLORS['arrow_true'], fill_opacity=0.2)
        self.play(Create(highlight4))

        # Add output A - align left edge and position inside box
        output_a = Text("A", font="Consolas", font_size=26, color=COLORS['string'])
        output_a.align_to(output_box, LEFT)
        output_a.shift(RIGHT * 0.3)
        output_a.move_to([output_a.get_center()[0], output_box.get_center()[1] + 0.4, 0])
        self.play(Write(output_a))
        self.play(FadeOut(highlight4))

        # Step 5: Skip else block
        show_subtitle("Lines 5-6: Skipping else block since condition was True")
        else_group = VGroup(line5, line6)
        highlight56 = SurroundingRectangle(else_group, color='#808080', fill_opacity=0.1)

        # Add 'SKIP' text above the else block - positioned more to the left
        skip_text = Text("SKIP", font="Consolas", font_size=28, color='#808080', weight=BOLD)
        skip_text.next_to(highlight56, UP, buff=0.2)
        skip_text.shift(LEFT * 1.0)  # Move left to avoid overlap with print('A')

        self.play(Create(highlight56), Write(skip_text))
        self.wait(1)
        self.play(FadeOut(highlight56), FadeOut(skip_text))

        # Clean up arrow and comparison before continuing (we're out of the if block now)
        self.play(
            FadeOut(comparison),
            FadeOut(true_arrow)
        )

        # Step 6: Execute print('Done')
        show_subtitle("Line 7: Continuing after conditional - printing 'Done'")
        highlight7 = SurroundingRectangle(line7, color=COLORS['keyword'], fill_opacity=0.2)
        self.play(Create(highlight7))

        # Add output Done - align left edge exactly like A and position inside box
        output_done = Text("Done", font="Consolas", font_size=26, color=COLORS['string'])
        output_done.align_to(output_a, LEFT)
        output_done.move_to([output_done.get_center()[0], output_box.get_center()[1] - 0.4, 0])
        self.play(Write(output_done))

        # Clean up remaining highlight
        self.play(FadeOut(highlight7))

        show_subtitle("Animation complete: Conditional execution demonstrated")
        self.wait(3)