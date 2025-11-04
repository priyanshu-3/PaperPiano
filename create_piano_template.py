import cv2
import numpy as np

def create_piano_template():
    """
    Generate a printable piano template that you can print and use
    """
    # Create a white canvas (A4 size in pixels at 300 DPI)
    # A4 = 210mm x 297mm = 2480 x 3508 pixels at 300 DPI
    # For screen display, we'll use a smaller size
    width = 1200
    height = 400
    
    canvas = np.ones((height, width, 3), dtype=np.uint8) * 255
    
    # Define margins
    margin = 50
    key_area_width = width - 2 * margin
    key_area_height = height - 2 * margin
    
    # Draw outer border
    border_thickness = 8
    cv2.rectangle(canvas, 
                  (margin, margin), 
                  (width - margin, height - margin), 
                  (0, 0, 0), 
                  border_thickness)
    
    # Draw 8 piano keys
    num_keys = 8
    key_width = key_area_width // num_keys
    notes = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C5']
    
    for i in range(num_keys + 1):
        x = margin + i * key_width
        # Draw vertical line
        cv2.line(canvas, 
                (x, margin), 
                (x, height - margin), 
                (0, 0, 0), 
                4)
    
    # Add note labels
    font = cv2.FONT_HERSHEY_DUPLEX
    font_scale = 2.5
    font_thickness = 4
    
    for i, note in enumerate(notes):
        # Calculate center of each key
        center_x = margin + i * key_width + key_width // 2
        center_y = height // 2
        
        # Get text size
        text_size = cv2.getTextSize(note, font, font_scale, font_thickness)[0]
        
        # Calculate position to center the text
        text_x = center_x - text_size[0] // 2
        text_y = center_y + text_size[1] // 2
        
        # Draw note name
        cv2.putText(canvas, note, 
                   (text_x, text_y), 
                   font, 
                   font_scale, 
                   (0, 0, 0), 
                   font_thickness)
    
    # Add instructions at the top
    instruction = "PAPER PIANO - Cut along the border and use with webcam"
    inst_font_scale = 0.8
    inst_thickness = 2
    text_size = cv2.getTextSize(instruction, cv2.FONT_HERSHEY_SIMPLEX, 
                                inst_font_scale, inst_thickness)[0]
    text_x = (width - text_size[0]) // 2
    text_y = 30
    
    cv2.putText(canvas, instruction, 
               (text_x, text_y), 
               cv2.FONT_HERSHEY_SIMPLEX, 
               inst_font_scale, 
               (100, 100, 100), 
               inst_thickness)
    
    # Add corner markers to help with calibration
    corner_size = 20
    corner_thickness = 3
    corner_color = (255, 0, 0)  # Blue in BGR
    
    corners = [
        (margin, margin),  # Top-left
        (width - margin, margin),  # Top-right
        (width - margin, height - margin),  # Bottom-right
        (margin, height - margin)  # Bottom-left
    ]
    
    for i, (cx, cy) in enumerate(corners):
        # Draw corner L-shape
        # Horizontal line
        if i == 0 or i == 3:  # Left corners
            cv2.line(canvas, (cx, cy), (cx + corner_size, cy), corner_color, corner_thickness)
        else:  # Right corners
            cv2.line(canvas, (cx, cy), (cx - corner_size, cy), corner_color, corner_thickness)
        
        # Vertical line
        if i < 2:  # Top corners
            cv2.line(canvas, (cx, cy), (cx, cy + corner_size), corner_color, corner_thickness)
        else:  # Bottom corners
            cv2.line(canvas, (cx, cy), (cx, cy - corner_size), corner_color, corner_thickness)
        
        # Add number
        cv2.putText(canvas, str(i + 1), 
                   (cx - 10, cy - 10) if i < 2 else (cx - 10, cy + 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 
                   0.7, 
                   corner_color, 
                   2)
    
    # Save the template
    output_file = 'piano_template.png'
    cv2.imwrite(output_file, canvas)
    print(f"✓ Piano template created: {output_file}")
    print(f"  Size: {width}x{height} pixels")
    print("\nYou can:")
    print("  1. Print this template on white paper")
    print("  2. Or draw a similar piano on any white paper")
    print("  3. Make sure the keys are clearly visible")
    print("\nBlue corner markers (1-4) show the calibration order!")
    
    # Also display it
    print("\nDisplaying template... (Press any key to close)")
    cv2.imshow('Piano Template - Print or Draw Similar', canvas)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    print("=" * 60)
    print("PIANO TEMPLATE GENERATOR")
    print("=" * 60)
    create_piano_template()

