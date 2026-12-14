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
        return [rom for rom in self.rom.values() 
        if self.er_rom_ledig(rom.Romnummer, innsjekk, utsjekk)]

    def opprett_booking(
        self, romnummer: int, gjestenavn: str, innsjekk: date, utsjekk: date
    ) -> Booking:
        if not self.er_rom_ledig(romnummer, innsjekk, utsjekk):
            raise ValueError(f"Rom {romnummer} er allerede booket i denne perioden.")

        ny_booking = Booking(
            booking_id=self._neste_booking_id,
            romnummer=romnummer,
            gjestenavn=gjestenavn,
            innsjekk=innsjekk,
            utsjekk=utsjekk,
        )
        self.bookinger.append(ny_booking)
        self._neste_booking_id += 1
        return ny_booking

    def avbestill_booking(self, booking_id: int) -> bool:
        for i, booking in enumerate(self.bookinger):
            if booking.booking_id == booking_id:
                self.bookinger.pop(i)
                return True
            return False

    def beregn_bookingpris(self, booking_id: int) -> float:
        for booking in self.bookinger:
            if booking.booking_id == booking_id:
                Rom = self.Hent_rom(booking.romnummer)
                return Rom.beregn_pris(booking.antall_netter())
            raise ValueError(f"Fant ikke booking ID{booking_id}.")

    def lagre_til_fil(self) -> None:
        self.filsti.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "navn": self.navn,
            "neste_booking_id": self._neste_booking_id,
            "rom": [
                {
                    "type": r.romtype(),
                    "romnummer": r.romnummer,
                    "pris_per_natt": r.pris_per_natt,
                    "ekstraseng_tillegg": getattr(r, "ekstraseng_tillegg", 0.0),
                }
                for r in self.rom.values()
            ],
            "bookinger": [
                {
                    "booking_id": b.booking_id,
                    "romnummer": b.romnummer,
                    "gjestenavn": b.gjestenavn,
                    "innsjekk": b.innsjekk.isoformat(),
                    "utsjekk": b.utsjekk.isoformat(),
                }
                for b in self.bookinger
            ],
        }
        with open(self.filsti, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def last_fra_fil(self) -> None:
        if not self.filsti.exists():
            return
        with open(self.filsti, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.navn = data.get("navn", self.navn)
        self._neste_booking_id = data.get("neste_booking_id", 1)
        self.rom.clear()
        self.bookinger.clear()

        for r in data.get("rom", []):
            if r["type"] == "Familierom":
                rom_obj: Rom = Familierom(
                    r["romnummer"], r["pris_per_natt"], r.get("ekstraseng_tillegg", 200.0)
                )
            else:
                rom_obj = StandardRom(r["romnummer"], r["pris_per_natt"])
            self.rom[rom_obj.romnummer] = rom_obj

        for b in data.get("bookinger", []):
            self.bookinger.append(
                Booking(
                    booking_id=b["booking_id"],
                    romnummer=b["romnummer"],
                    gjestenavn=b["gjestenavn"],
                    innsjekk=date.fromisoformat(b["innsjekk"]),
                    utsjekk=date.fromisoformat(b["utsjekk"]),
                )
            )
    

    