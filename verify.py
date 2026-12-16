from pathlib import Path
from glyphsLib.glyphdata import get_glyph
from fontTools.ttLib import TTFont
import uharfbuzz as hb
core=[v for l in Path('GF_Latin_Core.txt').read_text().splitlines() if (v:=l.strip()) and not v.startswith('#')]
for p in (Path('fonts/ttf/Morata-Regular.ttf'),Path('fonts/otf/Morata-Regular.otf')):
    f=TTFont(p); c=f.getBestCmap(); order=f.getGlyphOrder()
    missing=[]
    for n in core:
        g=get_glyph(n)
        if (g.unicode and int(g.unicode,16) not in c) or (not g.unicode and g.production_name not in order):missing.append(n)
    assert not missing,(p,missing)
    assert all(k in f for k in ('GPOS','GSUB','GDEF'))
    font=hb.Font(hb.Face(p.read_bytes()))
    def shape(s,language='und',features=None):
        b=hb.Buffer();b.add_str(s);b.guess_segment_properties();b.language=language;hb.shape(font,b,features or {});
        return ([(order[x.codepoint],x.cluster) for x in b.glyph_infos], [x.x_advance for x in b.glyph_positions])
    for s in ('Héllo','Příliš žluťoučký kůň','Zażółć gęślą jaźń','100% + € ¥'):
        assert all(n!='.notdef' for n,k in shape(s)[0]),s
    assert shape('l·l','ca')[0][1][0]!=shape('l·l','en')[0][1][0]
    assert shape('L·L','ca')[0][1][0]!=shape('L·L','en')[0][1][0]
    assert shape('i','tr')[0]!=shape('i','en')[0]
    assert shape('AV')[1]!=shape('AV',features={'kern':False})[1]
    assert shape('ÁV')[1]!=shape('ÁV',features={'kern':False})[1]
    assert shape('i\u0301')[0]==shape('í')[0]
    assert all(n not in ('iogonek','i') for n,k in shape('į\u0301','lt')[0] if k==0)
    print(f"{p}: 324/324 Latin Core; {len(c)} codepoints; kerning, composed accent, Catalan and Turkish shaping passed.")
