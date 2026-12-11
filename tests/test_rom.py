import pytest
from src.rom import StandardRom, Familierom


def test_beregn_pris_standardrom():
    rom = StandardRom(101, 1000)
    assert rom.beregn_pris(3) == 3000.0
    assert rom.romtype() == "Standard"


def test_beregn_pris_familierom_med_tillegg():
    rom = Familierom(201, 1200, ekstraseng_tillegg=250)
    assert rom.beregn_pris(2) == 2650.0
    assert rom.romtype() == "Familierom"


def test_rom_med_ugyldig_nummer_eller_pris_gir_feil():
    with pytest.raises(ValueError):
        StandardRom(0, 1000)
    with pytest.raises(ValueError):
        StandardRom(101, -500)
