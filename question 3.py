import turtle
import math

def get_user_input():
    """Get user input with validation"""
    while True:
        try:
            sides = int(input("Enter the number of sides: "))
            if sides < 3:
                print("Number of sides must be at least 3")
                continue
            break
        except ValueError:
            print("Please enter a valid integer")
    
    while True:
        try:
            length = float(input("Enter the side length: "))
            if length <= 0:
                print("Side length must be positive")
                continue
            break
        except ValueError:
            print("Please enter a valid number")
    
    while True:
        try:
            depth = int(input("Enter the recursion depth: "))
            if depth < 0:
                print("Recursion depth cannot be negative")
                continue
            break
        except ValueError:
            print("Please enter a valid integer")
    
    return sides, length, depth

def draw_recursive_edge(t, length, depth):
    """
    Recursively draw an edge with fractal pattern
    
    Args:
        t: turtle object
        length: length of the edge
        depth: recursion depth (0 = straight line)
    """
    if depth == 0:
        # Base case: draw straight line
        t.forward(length)
    else:
        # Recursive case: apply pattern rules
        segment_length = length / 3
        
        # First segment (1/3 of original)
        draw_recursive_edge(t, segment_length, depth - 1)
        
        # Turn left 60° for inward indentation
        t.left(60)
        
        # Second segment (inward triangle side)
        draw_recursive_edge(t, segment_length, depth - 1)
        
        # Turn right 120° (60° + 60°) for second triangle side
        t.right(120)
        
        # Third segment (second inward triangle side)
        draw_recursive_edge(t, segment_length, depth - 1)
        
        # Turn left 60° to align with original direction
        t.left(60)
        
        # Fourth segment (final 1/3 of original)
        draw_recursive_edge(t, segment_length, depth - 1)

def draw_fractal_polygon(sides, length, depth):
    """
    Draw a fractal polygon with recursive edges
    
    Args:
        sides: number of sides for the initial polygon
        length: length of each side
        depth: recursion depth for pattern
    """
    # Setup turtle
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title(f"Fractal Polygon - {sides} sides, depth {depth}")
    screen.setup(width=1000, height=800)
    
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    t.color("blue")
    t.pensize(2)
    
    # Calculate exterior angle for regular polygon
    exterior_angle = 360 / sides
    
    # Position turtle to center the shape better
    t.penup()
    t.goto(-length/2, 0)
    t.pendown()
    
    # Draw each side of the polygon
    for i in range(sides):
        draw_recursive_edge(t, length, depth)
        t.right(exterior_angle)  # Turn to next side
    
    # Hide turtle and keep window open
    t.hideturtle()
    screen.exitonclick()  # Click to close
    print("Pattern complete! Click on the window to close.")

def main():
    """Main program function"""
    print("=== Recursive Geometric Pattern Generator ===")
    print("This program creates fractal patterns using recursive functions.")
    print("The pattern starts with a regular polygon and applies")
    print("recursive indentations to create intricate designs.\n")
    
    # Get user input
    sides, length, depth = get_user_input()
    
    print(f"\nGenerating pattern with:")
    print(f"- Number of sides: {sides}")
    print(f"- Side length: {length}")
    print(f"- Recursion depth: {depth}")
    print("Drawing pattern...")
    
    # Draw the fractal pattern
    draw_fractal_polygon(sides, length, depth)

# Example usage and testing
if __name__ == "__main__":
    # You can uncomment the following lines to test with predefined values
    # print("Testing with example values: 4 sides, length 300, depth 3")
    # draw_fractal_polygon(4, 300, 3)
    
    # Run main program
    main()