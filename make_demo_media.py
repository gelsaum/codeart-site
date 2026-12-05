"""Build the fictional product images and silent demo videos."""

import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

from build import DIST, PRODUCTS

SIZE = (960, 540)
FONTS = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
ACCENTS = dict(coral='#ffad9f', lilac='#c6afff', mint='#a8e9cd', sun='#f6d695')


def write(draw, position, value, size=22, color='#f7f3fd', bold=False):
    face = 'segoeuib.ttf' if bold else 'segoeui.ttf'
    font = ImageFont.truetype(str(FONTS / face), size)
    draw.text(position, value, font=font, fill=color)


def screen(product):
    accent = ACCENTS[product['accent']]
    title, *rows = product['screen']
    image = Image.new('RGB', SIZE, '#181322')
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((36, 34, 924, 506), radius=20, fill='#231b32', outline='#4b3e5d', width=2)
    draw.line((36, 101, 924, 101), fill='#4b3e5d', width=2)
    draw.rounded_rectangle((62, 54, 96, 85), radius=8, outline=accent, width=2)
    draw.line((71, 69, 78, 76, 88, 62), fill=accent, width=2)
    write(draw, (111, 54), product['name'], size=22, bold=True)
    write(draw, (723, 57), 'EXEMPLO ILUSTRATIVO', size=15, color=accent, bold=True)
    write(draw, (63, 126), title, size=36, bold=True)
    for i, (kind, label, status) in enumerate(rows):
        y = 212 + i * 83
        draw.rounded_rectangle((63, y, 897, y + 66), radius=9, fill='#30253f')
        write(draw, (82, y + 17), kind, bold=True)
        write(draw, (309, y + 17), label, color='#e1d7e9')
        write(draw, (713, y + 17), status, size=20, color=accent)
    return image


def video_card(product, active):
    accent = ACCENTS[product['accent']]
    image = Image.new('RGB', SIZE, '#1d1729')
    draw = ImageDraw.Draw(image)
    write(draw, (50, 38), product['name'], size=33, bold=True)
    write(draw, (674, 52), 'DEMONSTRAÇÃO ILUSTRATIVA', size=15, color=accent, bold=True)
    draw.line((50, 101, 910, 101), fill='#4b3e5d', width=2)
    for i, step in enumerate(product['steps']):
        y = 151 + i * 101
        on = i == active
        draw.rounded_rectangle((50, y, 910, y + 74), radius=11, fill='#372b48' if on else '#262033',
                               outline=accent if on else '#463951', width=2)
        write(draw, (71, y + 19), f'{i + 1}.', size=24, color=accent, bold=True)
        write(draw, (118, y + 19), step, size=25, color='#f7f3fd' if on else '#c3bacc', bold=on)
    return image


def make_media(product):
    assets = DIST / 'assets'
    slug = product['slug']
    screen(product).save(assets / f'{slug}.webp', quality=88)
    with TemporaryDirectory() as directory:
        work = Path(directory)
        manifest = []
        for i in range(len(product['steps'])):
            frame = video_card(product, i)
            if i == 0:
                frame.save(assets / f'{slug}-video.webp', quality=88)
            frame.save(work / f'{i}.png')
            manifest.extend((f"file '{i}.png'", 'duration 3'))
        manifest.append(f"file '{i}.png'")
        (work / 'frames.txt').write_text('\n'.join(manifest), encoding='ascii')
        subprocess.run(
            ['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-i', 'frames.txt',
             '-r', '24', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
             str(assets / f'{slug}.mp4')],
            cwd=work, check=True
        )


if __name__ == '__main__':
    for item in PRODUCTS:
        make_media(item)
