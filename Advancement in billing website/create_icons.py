"""
Script to create PWA icons
Run this to generate app icons for mobile installation
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    def create_icon(size):
        """Create an icon of specified size"""
        # Create image with gradient background
        img = Image.new('RGB', (size, size), color='#667eea')
        draw = ImageDraw.Draw(img)
        
        # Draw a simple restaurant icon (plate with food)
        center = size // 2
        radius = size // 3
        
        # Draw plate (circle)
        draw.ellipse(
            [center - radius, center - radius, center + radius, center + radius],
            fill='white',
            outline='#764ba2',
            width=size//20
        )
        
        # Draw food items (small circles)
        food_size = size // 8
        positions = [
            (center - radius//2, center - radius//2),
            (center + radius//2, center - radius//2),
            (center, center),
            (center - radius//2, center + radius//2),
            (center + radius//2, center + radius//2)
        ]
        
        for pos in positions:
            draw.ellipse(
                [pos[0] - food_size//2, pos[1] - food_size//2,
                 pos[0] + food_size//2, pos[1] + food_size//2],
                fill='#ffc107'
            )
        
        return img
    
    def create_all_icons():
        """Create all required icon sizes"""
        sizes = [72, 96, 128, 144, 152, 192, 384, 512]
        icons_dir = 'static/icons'
        
        os.makedirs(icons_dir, exist_ok=True)
        
        for size in sizes:
            icon = create_icon(size)
            icon_path = os.path.join(icons_dir, f'icon-{size}x{size}.png')
            icon.save(icon_path, 'PNG')
            print(f'Created: {icon_path}')
        
        print(f'\nAll {len(sizes)} icons created successfully!')
        print(f'Location: {icons_dir}/')
    
    if __name__ == '__main__':
        print("Creating PWA icons...")
        create_all_icons()
        
except ImportError:
    print("PIL (Pillow) not installed. Installing...")
    import subprocess
    import sys
    
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])
    
    # Retry
    from PIL import Image, ImageDraw
    import os
    
    def create_icon(size):
        img = Image.new('RGB', (size, size), color='#667eea')
        draw = ImageDraw.Draw(img)
        center = size // 2
        radius = size // 3
        draw.ellipse(
            [center - radius, center - radius, center + radius, center + radius],
            fill='white',
            outline='#764ba2',
            width=size//20
        )
        food_size = size // 8
        positions = [
            (center - radius//2, center - radius//2),
            (center + radius//2, center - radius//2),
            (center, center),
            (center - radius//2, center + radius//2),
            (center + radius//2, center + radius//2)
        ]
        for pos in positions:
            draw.ellipse(
                [pos[0] - food_size//2, pos[1] - food_size//2,
                 pos[0] + food_size//2, pos[1] + food_size//2],
                fill='#ffc107'
            )
        return img
    
    def create_all_icons():
        sizes = [72, 96, 128, 144, 152, 192, 384, 512]
        icons_dir = 'static/icons'
        os.makedirs(icons_dir, exist_ok=True)
        for size in sizes:
            icon = create_icon(size)
            icon_path = os.path.join(icons_dir, f'icon-{size}x{size}.png')
            icon.save(icon_path, 'PNG')
            print(f'Created: {icon_path}')
        print(f'\n✅ All {len(sizes)} icons created successfully!')
    
    create_all_icons()

