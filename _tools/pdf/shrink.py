import pikepdf, sys, io, zlib
from PIL import Image
src, dst, q, f = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4])
pdf = pikepdf.open(src)
for o in pdf.objects:
    if not (isinstance(o, pikepdf.Stream) and o.get('/Subtype') == '/Image'): continue
    big_flate = str(o.get('/Filter')) == '/FlateDecode' and str(o.get('/ColorSpace')) == '/DeviceRGB' and int(o.Width) > 1000 and int(o.Height) > 300 and '/SMask' not in o
    rgb = str(o.get('/ColorSpace')) in ('/DeviceRGB',) or isinstance(o.get('/ColorSpace'), pikepdf.Array)
    if (str(o.get('/Filter')) == '/DCTDecode') or big_flate or ('/SMask' in o and rgb and int(o.Width) > 300):
        try: im = pikepdf.PdfImage(o).as_pil_image()
        except Exception: continue
        if im.mode in ('L', 'LA') and str(o.get('/ColorSpace')) == '/DeviceGray': mode = 'L'
        else: mode = 'RGB'
        im = im.convert(mode)
        if f < 1 and min(im.size) > 200: im = im.resize((max(1,round(im.width*f)), max(1,round(im.height*f))), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=q, optimize=True, progressive=True)
        if len(b.getvalue()) < len(o.read_raw_bytes()):
            o.write(b.getvalue(), filter=pikepdf.Name('/DCTDecode'))
            if '/SMask' in o and (im.width, im.height) != (int(o.SMask.Width), int(o.SMask.Height)):
                m = pikepdf.PdfImage(o.SMask).as_pil_image().convert('L').resize(im.size, Image.LANCZOS)
                o.SMask.write(zlib.compress(m.tobytes()), filter=pikepdf.Name('/FlateDecode')); o.SMask.Width, o.SMask.Height = m.size
                for k in ('/DecodeParms', '/Decode'):
                    if k in o.SMask: del o.SMask[k]
            o.Width = im.width; o.Height = im.height
            o.ColorSpace = pikepdf.Name('/DeviceGray' if mode == 'L' else '/DeviceRGB'); o.BitsPerComponent = 8
            for k in ('/DecodeParms', '/Decode'):
                if k in o: del o[k]
pdf.save(dst, compress_streams=True, object_stream_mode=pikepdf.ObjectStreamMode.generate)
