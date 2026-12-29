"""SVG rasterization: original Linux librsvg, portable resvg_py option."""
import os,sys,ctypes as C,io
from PIL import Image
from functools import lru_cache
@lru_cache(maxsize=1)
def _linux():
    R=C.CDLL('librsvg-2.so.2');A=C.CDLL('libcairo.so.2');O=C.CDLL('libgobject-2.0.so.0');vp=C.c_void_p;I=C.c_int
    def fn(lib,name,atypes,rt):
        f=getattr(lib,name);f.argtypes=atypes;f.restype=rt;return f
    new=fn(R,'rsvg_handle_new_from_data',[vp,C.c_size_t,vp],vp);rend=fn(R,'rsvg_handle_render_cairo',[vp,vp],I);unref=fn(O,'g_object_unref',[vp],None);surf=fn(A,'cairo_image_surface_create',[I,I,I],vp);cc=fn(A,'cairo_create',[vp],vp);dc=fn(A,'cairo_destroy',[vp],None);ds=fn(A,'cairo_surface_destroy',[vp],None);fl=fn(A,'cairo_surface_flush',[vp],None);da=fn(A,'cairo_image_surface_get_data',[vp],vp)
    def draw_linux(s,w,h):
        b=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 720 1280">{s}</svg>'.encode()
        r=new(b,len(b),None)
        if not r:raise RuntimeError('Invalid SVG')
        sf=surf(0,w,h);ctx=cc(sf)
        try:
            if not rend(r,ctx):raise RuntimeError('SVG rasterization failed')
            fl(sf);return C.string_at(da(sf),w*h*4)
        finally:dc(ctx);ds(sf);unref(r)
    return draw_linux
def draw(s,w,h):
    backend=os.environ.get("ART_SVG_BACKEND","auto")
    if backend not in ("auto","librsvg","resvg"):raise ValueError("ART_SVG_BACKEND")
    if backend=="librsvg" or (backend=="auto" and sys.platform.startswith("linux")):
        try: fn=_linux()
        except OSError:
            if backend=="librsvg":raise
        else:return fn(s,w,h)
    try:import resvg_py
    except ImportError as exc:raise RuntimeError("Install resvg_py (portable Windows backend) or Linux librsvg") from exc
    b=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 720 1280">{s}</svg>'
    png=resvg_py.svg_to_bytes(svg_string=b)
    with Image.open(io.BytesIO(bytes(png))) as im:
        im=im.convert("RGBA");assert im.size==(w,h)
        return im.tobytes("raw","BGRA")
