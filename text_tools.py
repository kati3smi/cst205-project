from PIL import ImageDraw, ImageFont


def draw_text(image, text, x, y, font_size=30, color="white"):
    """
    Adds text to a copy of a Pillow image.

    Parameters:
        image: Pillow image
        text: Text to add
        x: X position
        y: Y position
        font_size: Size of the text
        color: Color of the text

    Returns:
        A new Pillow image containing the text.
    """

    # Copy the image so we don't modify the original
    result = image.copy()

    # Create a drawing object
    draw = ImageDraw.Draw(result)

    # Use Pillow's default font
    font = ImageFont.load_default(size=font_size)

    # Draw the text
    draw.text(
        (x, y),
        text,
        font=font,
        fill=color
    )

    return result