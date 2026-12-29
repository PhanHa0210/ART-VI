"""Render Bắp & Bông in the original ART-VI viewBox, with local foley."""
import argparse
from functools import lru_cache
from pathlib import Path
import subprocess
import tempfile
import wave

import numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates

from doodle.foley import RATE, sound_track
from doodle.ink import ROOT, STYLE
from doodle.project import DEFAULT, for_render, load_project
from doodle.scenes import FPS, FRAMES, cost_examples, frame
from raster import draw

W, H = STYLE["export"]["width"], STYLE["export"]["height"]


@lru_cache(maxsize=1)
def pen_offsets():
    """Fixed fine irregularity along ink edges, stable across held frames."""
    rng = np.random.default_rng(321)
    offsets = rng.normal(0, .13, (2,H,W)).astype("float32")
    for axis in offsets:
        for step, deviation in [(4,.31),(14,.41)]:
            noise = rng.normal(0, deviation, (H//step,W//step)).astype("float32")
            axis += np.asarray(Image.fromarray(noise).resize((W,H),Image.Resampling.BICUBIC))
    return offsets


def ink_frame(svg):
    image = np.frombuffer(draw(svg,W,H),dtype=np.uint8).reshape(H,W,4).copy()
    red = image[:,:,2]
    # Only sample close to the ink. Flat paper and colored interiors stay solid.
    dark = red < 152
    edge = dark.copy()
    edge[1:] |= dark[:-1]
    edge[:-1] |= dark[1:]
    edge[:,1:] |= dark[:,:-1]
    edge[:,:-1] |= dark[:,1:]
    y,x = np.nonzero(edge)
    coords = pen_offsets()[:,y,x] + np.array([y,x],dtype=np.float32)
    for channel in range(3):
        image[y,x,channel] = map_coordinates(image[:,:,channel],coords,order=1,mode="nearest")
    return image.tobytes()


def proof(items, out):
    rows = (len(items) + 3) // 4
    columns = (len(items) + rows - 1) // rows
    board = Image.new("RGB",(360*columns,1280*((len(items)+columns-1)//columns)),"white")
    for i,item in enumerate(items):
        for row,n in enumerate([37 if item["prop"] == "wallet" else 48, 220 if "layout" in item else 163]):
            pixels = ink_frame(frame(item,n))
            still = Image.frombytes("RGBA",(W,H),pixels,"raw","BGRA")
            location = (360*(i%columns),1280*(i//columns)+640*row)
            board.paste(still.resize((360,640),Image.Resampling.LANCZOS),location)
    board.save(out/"mau-360.png")


def write_sound(path, track):
    with wave.open(str(path),"wb") as audio:
        audio.setparams((1,2,RATE,0,"NONE","not compressed"))
        audio.writeframes((np.clip(track,-1,1)*32767).astype("<i2").tobytes())


def render(items, work, out):
    full = work / "bap-va-bong.mp4"
    sound = work / "foley.wav"
    write_sound(sound,np.concatenate([sound_track(item) for item in items]))
    seconds = FRAMES / FPS
    command = ["ffmpeg","-hide_banner","-v","error","-y"]
    audio = ["-c:a","aac","-b:a","160k","-movflags","+faststart"]
    args = command + [
        "-f","rawvideo","-pix_fmt","bgra","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i",str(sound),
        "-vf","scale=out_color_matrix=bt709,format=yuv420p","-colorspace","bt709",
        "-color_trc","bt709","-color_primaries","bt709","-c:v","libx264",
        "-crf","16","-preset","veryfast","-threads","3","-bf","0","-g",str(FPS*2),
        "-force_key_frames",f"expr:gte(t,n_forced*{seconds})",
    ] + audio + [str(full)]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as encoder:
        previous = None
        for item in items:
            print("Rendering",item["name"],flush=True)
            for n in range(FRAMES):
                svg = frame(item,n)
                if svg != previous:
                    pixels = ink_frame(svg)
                    previous = svg
                encoder.stdin.write(pixels)
        encoder.stdin.close()
        if encoder.wait():
            raise RuntimeError("FFmpeg failed to render the reel")

    # Extract each complete GOP at the shot boundaries. Reuse uncompressed sound.
    outputs = [full]
    for i,item in enumerate(items):
        clip = work / (item["name"]+".mp4")
        start = str(i * seconds)
        subprocess.run(command + ["-ss",start,"-i",str(full),"-ss",start,"-i",str(sound),
                                 "-t",str(seconds),"-map","0:v","-map","1:a","-c:v","copy"]
                       + audio + [str(clip)],check=True)
        outputs.append(clip)
    for output in outputs:
        output.replace(out/output.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proof",action="store_true",help="Only build the 360 px proof sheet")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--project",type=Path,default=DEFAULT,help="JSON exported by template/index.html")
    source.add_argument("--cost-example",action="store_true",help="Use the original Bắp & Bông cost examples")
    parser.add_argument("--out",type=Path,help="Output directory")
    options = parser.parse_args()
    if options.cost_example:
        items = cost_examples()
        default_name = "bap-va-bong"
    else:
        try:
            items = [for_render(item) for item in load_project(options.project)]
        except (OSError, ValueError) as error:
            parser.error(str(error))
        default_name = options.project.stem
    out = options.out or ROOT / "build" / default_name
    out.mkdir(parents=True,exist_ok=True)
    proof(items, out)
    if not options.proof:
        with tempfile.TemporaryDirectory(dir=out) as directory:
            render(items,Path(directory),out)
    print(out)


if __name__ == "__main__":
    main()
