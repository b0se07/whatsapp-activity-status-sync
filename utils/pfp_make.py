'''
DOCUMENTATIONS
For Filter Moduel : 
For Text Module : [https://pillow.readthedocs.io/en/stable/reference/ImageText.html]
'''

from PIL import Image, ImageFilter, ImageFont, ImageDraw

def pfp_blurred_text (image_path, text_content):
    try :
        with Image.open(image_path) as im :

            # Blurring Image
            image = im.filter(ImageFilter.GaussianBlur)

            # For Adding Text
            draw = ImageDraw.Draw(image)
            img_width, img_height = image.size

            # Dynamic Font Scaling (scales font size based on image width)
            font_size = max(18, int(img_width * (40 / 800)))

            try:
                # Works out-of-the-box on most Windows/Mac setups
                font = ImageFont.truetype("arial.ttf", font_size)
            except IOError:
                print("Arial font not found. Falling back to default system font.")
                font = ImageFont.load_default()

            # Text Wrapping logic based on image width
            words = text_content.split(' ')
            lines = []
            current_line = []
            max_text_width = img_width - (img_width * 0.15)  # Leave a 15% safety margin on the sides

            for word in words:
                current_line.append(word)
                test_string = ' '.join(current_line)
                bbox = draw.textbbox((0, 0), test_string, font=font)
                text_w = bbox[2] - bbox[0]
                
                if text_w > max_text_width:
                    current_line.pop()
                    lines.append(' '.join(current_line))
                    current_line = [word]
            lines.append(' '.join(current_line))
            final_text = '\n'.join(lines)

            # Center the text block both vertically and horizontally
            total_bbox = draw.multiline_textbbox((0, 0), final_text, font=font, spacing=10)
            text_block_width = total_bbox[2] - total_bbox[0]
            text_block_height = total_bbox[3] - total_bbox[0]

            x_pos = (img_width - text_block_width) / 2
            y_pos = (img_height - text_block_height) / 2
            
            # Draw the text onto the JPEG
            draw.multiline_text(
                (x_pos, y_pos), 
                final_text, 
                font=font, 
                fill=(255, 255, 255),       # White text
                stroke_width=2,             # 2px outline width
                stroke_fill=(0, 0, 0),      # Black outline color
                align="center", 
                spacing=10
            )

            image.show()

    except :
            print(f"Error: The file '{image_path}' was not found. Please check the path.")
            return


if __name__ == "__main__":
    game_image_path = "assets/games/temp_game.jpg"
    text_content = "PLAYING CS2" 

    pfp_blurred_text(game_image_path, text_content)