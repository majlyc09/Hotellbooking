class Rom: 
    def __init__(self, romnummer: int,pris_per_natt: float):
      if romnummer <= 0:
         raise ValueError("romnummer må være et posetivt tall.")
      if pris_per_natt <= 0:
         raise ValueError("pris per natt må være større enn 0.")

      self.romnummer = romnummer
      self.pris_per_natt = float(pris_per_natt)

    def beregn_pris(self, antall_netter: int) -> float:
       if antall_netter <= 0:
          raise ValueError("antall netter må være minst 1.")
       return self.pris_per_natt * antall_netter

    def romtype(self) -> str:
       return "Rom"

    def __str__(self) -> str:
       return f"Rom {self.romnummer} ({self.romtype()}) - {self.pris_per_natt:.0f} kr/natt"

class StandardRom(Rom):
   def romtype(self) -> str:
      return "standard"

class Familierom(Rom):
   def __init__(self, romnummer: int, pris_per_natt: float, ekstraseng_tillegg: float = 250.0):
      super().__init__(romnummer, pris_per_natt)
      if ekstraseng_tillegg < 0:
         raise ValueError("Tillegg kan ikke være negativt.")
      self.ekstraseng_tillegg = float(ekstraseng_tillegg)
      
   def beregn_pris(self, antall_netter: int) -> float:
      grunnpris = super().beregn_pris(antall_netter)
      return grunnpris + self.ekstraseng_tillegg
   
   def romtype(self) -> str:
      return "Familierom"
   
    
