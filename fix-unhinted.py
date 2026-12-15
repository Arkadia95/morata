from pathlib import Path
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables.ttProgram import Program
import sys
for filename in sys.argv[1:]:
 p=Path(filename)
 f=TTFont(p,recalcTimestamp=False)
 prep=newTable('prep');prep.program=Program()
 prep.program.fromBytecode(bytes.fromhex('B8 01 FF 85 B0 04 8D'))
 f['prep']=prep
 gas=newTable('gasp');gas.version=1;gas.gaspRange={65535:15};f['gasp']=gas
 f.save(p)
