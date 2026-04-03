class personel():
    def __init__(self,adi,soyadi,yasi,cinsiyeti,irki,maas,ikametkah):
        self.adi=adi
        self.soyadi=soyadi
        self.yasi=yasi
        self.cinsiyeti=cinsiyeti
        self.irki=irki
        self.maas=maas
        self.ikametkah=ikametkah
    def hesapla(self):
        self.maas=self.maas*1.2
        print(self.maas)