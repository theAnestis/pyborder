import ctypes
from argparse import ArgumentParser
from typing import Literal

import cv2

# Get screen resolution (in reverse to align with OpenCV notation)
user32 = ctypes.windll.user32
user32.SetProcessDPIAware()
screensize = user32.GetSystemMetrics(1), user32.GetSystemMetrics(0)


def add_border(
    imagepath: str,
    aspect: str,
    border_type: Literal["color", "continue", "reflect", "blur"],
    border_color: str,
    border_blur_ksize: int,
    white: bool,
    black: bool,
    scale: float,
) -> None:
    image = cv2.imread(imagepath, cv2.IMREAD_UNCHANGED)
    height, width = image.shape[:2]

    aspect_ratio = height / width  # > 1 = vertical, < 1 = horizontal
    target_aspect_ratio = eval(aspect.split(":")[0]) / eval(aspect.split(":")[1])

    new_height = (
        int((width * target_aspect_ratio) / (scale / 100))
        if target_aspect_ratio > aspect_ratio
        else int(height / (scale / 100))
    )
    new_width = (
        int((height / target_aspect_ratio) / (scale / 100))
        if target_aspect_ratio < aspect_ratio
        else int(width / (scale / 100))
    )

    pad_top = (new_height - height) // 2
    pad_bottom = new_height - height - pad_top
    pad_left = (new_width - width) // 2
    pad_right = new_width - width - pad_left

    if white:
        cv2_border_type = cv2.BORDER_CONSTANT
        color = (255, 255, 255)
    elif black:
        cv2_border_type = cv2.BORDER_CONSTANT
        color = (0, 0, 0)
    elif border_type == "color":
        cv2_border_type = cv2.BORDER_CONSTANT
        color = tuple(int(border_color.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))
    elif border_type == "continue":
        cv2_border_type = cv2.BORDER_REPLICATE
        color = (0, 0, 0)
    elif border_type == "reflect":
        cv2_border_type = cv2.BORDER_REFLECT
        color = (0, 0, 0)
    else:
        cv2_border_type = cv2.BORDER_CONSTANT
        color = (255, 255, 255)

    if border_type == "blur":
        framed_image = cv2.GaussianBlur(
            cv2.resize(image, (new_width, new_height)),
            (border_blur_ksize, border_blur_ksize),
            0,
        )
        framed_image[pad_top : new_height - pad_bottom, pad_left : new_width - pad_right] = image
    else:
        framed_image = cv2.copyMakeBorder(
            image,
            top=pad_top,
            bottom=pad_bottom,
            left=pad_left,
            right=pad_right,
            borderType=cv2_border_type,
            value=color,
        )
    extension = imagepath.split(".")[-1]

    report_border_type = (
        border_type if border_type is not None else "color" if (white or black) else "Unknown"
    )
    color = ("{:02X}" * 3).format(color[2], color[1], color[0])
    report_border_type = (
        f"{report_border_type}-{color}" if report_border_type == "color" else report_border_type
    )
    report_border_type = (
        f"{report_border_type}-{border_blur_ksize}"
        if report_border_type == "blur"
        else report_border_type
    )

    cv2.imwrite(
        imagepath.replace(
            extension,
            f"framed_{report_border_type}_{aspect.replace(':', '-')}_{int(scale)}.{extension}",
        ),
        framed_image,
    )


if __name__ == "__main__":
    parser = ArgumentParser(
        description="The pyborder tool that adds a border on images",
    )

    parser.add_argument(
        "--imagepath",
        type=str,
        required=True,
        help="The full path to the image.",
    )
    parser.add_argument(
        "--aspect", type=str, required=True, help="The aspect ratio of the final image."
    )
    parser.add_argument(
        "--bordertype",
        type=str,
        choices=["color", "continue", "reflect", "blur"],
        help="The type of the border.",
    )
    parser.add_argument(
        "--bordercolor",
        type=str,
        default="#ffffff",
        help="The HEX color of the border in case `bordertype` is set to `color`.",
    )
    parser.add_argument(
        "--borderblurksize",
        type=int,
        default=101,
        help="The size of the kernel size in case `bordertype` is set to `blur`.",
    )
    parser.add_argument(
        "--white",
        action="store_true",
        help="Use white border",
    )
    parser.add_argument(
        "--black",
        action="store_true",
        help="Use black border",
    )
    parser.add_argument(
        "--scale",
        type=float,
        default=100,
        help="What percentage of the final bordered image you want to want to be \
            occupied by the original image.",
    )

    args = parser.parse_args()

    add_border(
        imagepath=args.imagepath,
        aspect=args.aspect,
        border_type=args.bordertype,
        border_color=args.bordercolor,
        border_blur_ksize=args.borderblurksize,
        white=args.white,
        black=args.black,
        scale=args.scale,
    )
