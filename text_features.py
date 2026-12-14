from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import uuid


TEXT_FOLDER = Path(__file__).parent / "texts"


#create texts folder
def create_text_folder():
    TEXT_FOLDER.mkdir(exist_ok=True)


#create transparent text image
def create_text_image(
    text,
    font_path,
    font_size=40,
    color=(255, 255, 255, 255),
    size=(400, 400)
):
    image = Image.new(
        "RGBA",
        size,
        (0, 0, 0, 0)
    )

    draw = ImageDraw.Draw(image)

    font = ImageFont.truetype(
        font_path,
        font_size
    )

    draw.text(
        (50, 50),
        text,
        font=font,
        fill=color
    )

    return image


#save text as transparent PNG
def save_text_image(
    text,
    font_path,
    font_size=40,
    color=(255, 255, 255, 255),
    size=(400, 400)
):
    create_text_folder()

    image = create_text_image(
        text,
        font_path,
        font_size,
        color,
        size
    )

    file_path = TEXT_FOLDER / f"text_{uuid.uuid4()}.png"

    image.save(file_path)

    return str(file_path)


#delete generated text images
def clear_text_folder():
    if not TEXT_FOLDER.exists():
        return

    for file_path in TEXT_FOLDER.glob("*.png"):
        try:
            file_path.unlink()
        except OSError:
            pass