class Auto:

    def __init__(self,marka,gyartasi_ev):
        self.marka=marka
        self.gyartasi_ev=gyartasi_ev

    def __str__(self):
        auto=f"{self.marka} {self.gyartasi_ev}"
        return auto