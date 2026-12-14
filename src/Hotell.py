import json
from datetime import date
from pathlib import Path
from src.Rom import Rom, StandardRom, Familierom
from src.Booking import Booking

class Hotell:
    def __init__(self, navn: str, filsti: str = "Data/hotell_data.jason"):
        self.navn = navn
        self.filsti = Path(filsti)
        self.rom: dict[int, Rom] = {}
        self.bookinger: dict[int, Booking] = {}
        self._neste_booking_id = 1

    def legg_til_rom(self, rom: Rom) -> None:
        if rom.Romnummer in self.rom:
            raise ValueError(f"Rom {rom.Romnummer} finnes allerede.")
        self.rom[rom.Romnummer] = rom

    def Hent_rom(self, romnummer: int) -> Rom:
        if romnummer not in self.rom:
            raise ValueError(f"Rom {romnummer} finnes ikke.")
        return self.rom[romnummer]

    def er_rom_ledig(self, romnummer: int, innsjekk: date, utsjekk: date) -> bool:
        if romnummer not in self.rom:
            raise ValueError(f"Rom {romnummer} finnes ikke.")
        for booking in self.bookinger.values():
            if booking.rom.Romnummer == romnummer:
                if not (utsjekk <= booking.innsjekk or innsjekk >= booking.utsjekk):
                    return False
        return True

    def finn_ledige_rom(self, innsjekk: date, utsjekk: date) -> list[Rom]:
        ledige_rom = []
        for rom in self.rom.values():
            if self.er_rom_ledig(rom.Romnummer, innsjekk, utsjekk):
                ledige_rom.append(rom)
        return ledige_rom