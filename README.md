# Pyborder

Pyborder is a python tool that adds borders to images.

> The end goal will be for the script to be a compiled app with some UI, and advanced automatization capabilities. As of now it is simply a python script.

## Setup

To use the script you need to setup a python environment:

1. If you have conda installed create a new virtual environment with `conda create -n pyborder python=3.10.14`.
2. Activate the environment with `conda activate pyborder`.
3. Install all requirements with `pip install -r requirements.txt`.

## Usage

You can run `python pyborder.py --help` to see all available commands.

Currently, there are 4 distinct border types:

- `color`: add a coloured border
- `continue`: repeat the pixel values at the edges of the image.
- `reflect`: reflect the contents of the image.
- `blur`: add a resized blurred version of the image as border.

which are accessible via the `--bordertype` argument.

> If you want black or white borders, you can simply add `--black` or `--white` respectively without the need to add `--bordertype color`. Otherwise, you have to add the `--bodercolor` argument, with a color value in HEX format.
> If you pick the `blur` border type, you can adjust the degree of the blur via the `--borderblurksize` argument, which sets the size for the blur kernel.

You can choose whatever aspect ratio you like with the `--aspect` argument, however you must input it in a `X:Y` format (e.g. `1:1`, `4:3`, `9:16`, `65:24`, e.g.).

You can also scale the image in relation to the border with `--scale`, allowing for a more prominent border.

For example, to create a frame resulting in a 16:9 image, with a blue border, and the image taking up 75 percent of the frame, you can run:

```bash
python pyborder.py --imagepath /examples/cute_cat.png --bordertype color --bodercolor 0000ff --aspect 16:9 --scale 0.75

```

or if you want a square image with a blurred border and 50% scale:

```bash
python pyborder.py --imagepath /examples/cute_cat.png --bordertype blur --aspect 1:1 --scale 50
```

You can see some examples below:

| Description | Image |
| ----------- | ----- |
| Original Image | <img src="./examples//cute_cat.png" width=50% alt="original image"> |
| Square white coloured border at 100% scale | <img src="examples/cute_cat.framed_color-FFFFFF_1-1_100.png" width=50% alt="white 100% image"> |
| Square white coloured border at 80% scale | <img src="examples/cute_cat.framed_color-FFFFFF_1-1_80.png" width=50% alt="white 80% image"> |
| 3 by 4 green coloured border at 80% scale | <img src="examples/cute_cat.framed_color-00FF00_3-4_80.png" width=50% alt="green image"> |
| 16 by 9 continued border at 50% scale | <img src="examples/cute_cat.framed_continue_16-9_100.png" width=50% alt="continued image"> |
| 1 by 2 reflected border at 100% scale | <img src="examples/cute_cat.framed_reflect_1-2_100.png" width=50% alt="reflected image"> |
| Square blurred border with 101 kernel size and 100% scale | <img src="./examples//cute_cat.framed_blur-101_1-1_100.png" width=50% alt="blurred image"> |
