from datetime import date 
import pytest
from src.Rom import StandardRom, Familierom
from src.Hotell import Hotell

def test_hotell_opprett_booking_og_beregn_pris(tmp_path):
    hotell = Hotell("Fjord Hotell", filsti=str(tmp_path / "test.json"))
    hotell.legg_til_rom(Familierom(201, 1200, ekstraseng_tillegg=300))

    booking = hotell.opprett_booking(201, "Ola", date(2026, 12, 20), date(2026, 12, 22))
    assert booking.booking_id == 1
    assert hotell.beregn_bookingpris(1) == 2700.0


def test_hotell_hindrer_dobbeltbooking(tmp_path):
    hotell = Hotell("Fjord Hotell", filsti=str(tmp_path / "test.json"))
    hotell.legg_til_rom(StandardRom(101, 1000))
    hotell.opprett_booking(101, "Ola", date(2026, 12, 20), date(2026, 12, 23))

    with pytest.raises(ValueError):
        hotell.opprett_booking(101, "Kari", date(2026, 12, 21), date(2026, 12, 24))


def test_hotell_finn_ledige_rom_og_avbestill(tmp_path):
    hotell = Hotell("Fjord Hotell", filsti=str(tmp_path / "test.json"))
    hotell.legg_til_rom(StandardRom(101, 1000))
    hotell.legg_til_rom(StandardRom(102, 1100))

    booking = hotell.opprett_booking(101, "Ola", date(2026, 12, 20), date(2026, 12, 23))
    ledige = hotell.finn_ledige_rom(date(2026, 12, 21), date(2026, 12, 22))
    assert [r.romnummer for r in ledige] == [102]

    assert hotell.avbestill_booking(booking.booking_id) is True
    assert len(hotell.finn_ledige_rom(date(2026, 12, 21), date(2026, 12, 22))) == 2


def test_hotell_lagre_og_last_fra_fil(tmp_path):
    filsti = str(tmp_path / "hotell.json")
    hotell1 = Hotell("Fjord Hotell", filsti=filsti)
    hotell1.legg_til_rom(StandardRom(101, 950))
    hotell1.opprett_booking(101, "Eva", date(2026, 12, 15), date(2026, 12, 17))
    hotell1.lagre_til_fil()

    hotell2 = Hotell("Tomt Hotell", filsti=filsti)
    hotell2.last_fra_fil()
    assert hotell2.navn == "Fjord Hotell"
    assert 101 in hotell2.rom
    assert len(hotell2.bookinger) == 1
    assert hotell2.bookinger[0].gjestenavn == "Eva"