import bevezetes
import sorozat
import autom

ev=bevezetes.bekeres()
bevezetes.dontes(ev)
szamok=sorozat.sorsolas()
sorozat.kiiras(szamok)
egyjegyu=sorozat.egyjegyuek_szama(szamok)
sorozat.konzol_kiir(egyjegyu)
sorozat.file_kiir(egyjegyu)
autok=autom.beolvasas()
autom.flotta(autok)
peldanyautok=autom.peldanyositas(autok)
autom.legfiatalabb(peldanyautok)
autom.atlag(peldanyautok)