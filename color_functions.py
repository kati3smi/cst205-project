# Functions for manipulating RGB values of a given image

from PIL import Image

# Decrease the red for an image by a percentage
def decrease_red(image, dec_amount):
    if (dec_amount > 1.0) or (dec_amount < 0.0):
        print("Invalid percentage for decreasing red")
        return image

    dered_list = [
        (
            int(p[0] * (1 - dec_amount)),
            p[1],
            p[2],
            p[3]
        )
        for p in image.getdata()
    ]

    image.putdata(dered_list)
    return image

# Increase the red for an image by a percentage
def increase_red(image, dec_amount):
    if (dec_amount > 1.0) or (dec_amount < 0.0):
        print("Invalid percentage for increasing red")
        return image

    inred_list = [
        (
            min(255, int(p[0] * (1 + dec_amount))),
            p[1],
            p[2],
            p[3]
        )
        for p in image.getdata()
    ]

    image.putdata(inred_list)
    return image

# Decrease the green for an image by a percentage
def decrease_green(image, dec_amount):
    if (dec_amount > 1.0) or (dec_amount < 0.0):
        print("Invalid percentage for decreasing green")
        return image

    degreen_list = [
        (
            p[0],
            int(p[1] * (1 - dec_amount)),
            p[2],
            p[3]
        )
        for p in image.getdata()
    ]

    image.putdata(degreen_list)
    return image

# Increase the green for an image by a percentage
def increase_green(image, dec_amount):
    if (dec_amount > 1.0) or (dec_amount < 0.0):
        print("Invalid percentage for increasing green")
        return image

    ingreen_list = [
        (
            p[0],
            min(255, int(p[1] * (1 + dec_amount))),
            p[2],
            p[3]
        )
        for p in image.getdata()
    ]

    image.putdata(ingreen_list)
    return image

# Decrease the blue for an image by a percentage
def decrease_blue(image, dec_amount):
    if (dec_amount > 1.0) or (dec_amount < 0.0):
        print("Invalid percentage for decreasing blue")
        return image

    deblue_list = [
        (
            p[0],
            p[1],
            int(p[2] * (1 - dec_amount)),
            p[3]
        )
        for p in image.getdata()
    ]

    image.putdata(deblue_list)
    return image

# Increase the blue for an image by a percentage
def increase_blue(image, dec_amount):
    if (dec_amount > 1.0) or (dec_amount < 0.0):
        print("Invalid percentage for increasing blue")
        return image

    inblue_list = [
        (
            p[0],
            p[1],
            min(255, int(p[2] * (1 + dec_amount))),
            p[3]
        )
        for p in image.getdata()
    ]

    image.putdata(inblue_list)
    return image