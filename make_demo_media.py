"""Build the fictional product images and silent demo videos."""

import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

from build import DIST, PRODUCTS

SIZE = (960, 540)
FONTS = Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts'
INK = '#131c2d'
MUTED = '#465267'
DARK = '#172440'
SURFACE = '#eaf0f7'
RULE = '#d6dee9'
ACCENT = '#2047b2'


def write(draw, position, value, size=22, color=INK, bold=False):
    face = 'segoeuib.ttf' if bold else 'segoeui.ttf'
    font = ImageFont.truetype(str(FONTS / face), size)
    draw.text(position, value, font=font, fill=color)


def screen(product):
    title, *rows = product['screen']
    image = Image.new('RGB', SIZE, DARK)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((36, 32, 924, 508), radius=20, fill='#ffffff')
    draw.line((36, 100, 924, 100), fill=RULE, width=2)
    write(draw, (64, 52), product['name'], size=24, bold=True)
    write(draw, (720, 56), 'Exemplo ilustrativo', size=18, color=MUTED)
    write(draw, (63, 126), title, size=36, bold=True)
    for i, (kind, label, status) in enumerate(rows):
        y = 212 + i * 83
        draw.rounded_rectangle((64, y, 896, y + 64), radius=8, fill=SURFACE)
        write(draw, (82, y + 17), kind, bold=True)
        write(draw, (309, y + 17), label, color=MUTED)
        write(draw, (713, y + 17), status, size=20, color=ACCENT)
    return image


def video_card(product, active):
    image = Image.new('RGB', SIZE, DARK)
    draw = ImageDraw.Draw(image)
    write(draw, (48, 36), product['name'], size=32, color='#ffffff', bold=True)
    write(draw, (688, 48), 'Demonstração ilustrativa', size=18, color='#c9d5e8')
    draw.line((48, 100, 912, 100), fill='#596985', width=2)
    for i, step in enumerate(product['steps']):
        y = 151 + i * 101
        on = i == active
        draw.rounded_rectangle((48, y, 912, y + 72), radius=8,
                               fill='#ffffff' if on else '#243657')
        write(draw, (72, y + 18), f'{i + 1}.', size=24, color=ACCENT if on else '#c9d5e8', bold=True)
        write(draw, (116, y + 18), step, size=24, color=INK if on else '#e5ecf8', bold=on)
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
