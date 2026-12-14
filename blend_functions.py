from pathlib import Path
import numpy as np
from PIL import Image
from blend_modes import (normal, overlay, divide, grain_merge, 
                         grain_extract, subtract, difference, 
                         hard_light, multiply, darken_only, addition, 
                         dodge, lighten_only, soft_light)

functions = {
    "Normal": normal,
    "Overlay": overlay,
    "Divide": divide,
    "Grain Merge": grain_merge,
    "Grain Extract": grain_extract,
    "Subtract": subtract,
    "Difference": difference,
    "Hard Light": hard_light,
    "Multiply": multiply,
    "Darken Only": darken_only,
    "Addition": addition,
    "Dodge": dodge,
    "Lighten Only": lighten_only,
    "Soft Light": soft_light,
}



def load_image(image_path, size):
    image = Image.open(image_path).convert('RGBA').resize(size)

    return np.array(image).astype(float)


def blend_stack(base_image, layers, size):
    background = np.array(base_image).astype(float)

    for image_path, blend, opacity, visible in layers:
        if not visible:
            continue

        foreground = load_image(str(Path(image_path)), size)
        blend_function = functions[blend]
        background = blend_function(
            background,
            foreground,
            float(opacity) / 100,
        )

    return Image.fromarray(np.uint8(background))