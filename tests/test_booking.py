from datetime import date
import pytest
from src.Booking import Booking

def test_booking_antall_netter():
    booking = Booking(1, 101, "Ola Nordmann", date(2026, 12, 15), date(2026, 12, 18))
    assert booking.antall_netter() == 3

def test_booking_overlapper_midt_i_oppholdet():
    booking1 = Booking(1, 101, "Ola Nordmann", date(2026, 12, 15), date(2026, 12, 18))
    assert booking1.overlapper_med(date(2026, 12, 16), date(2026, 12, 17)) == True

def test_booking_ingen_overlapp_samme_utsjekk_og_innsjekk():
    # Utsjekk 15. des og ny innsjekk 15. des skal være lovlig (ikke overlapp)
    booking = Booking(1, 101, "Kari Nordmann", date(2026, 12, 10), date(2026, 12, 15))
    assert booking.overlapper_med(date(2026, 12, 15), date(2026, 12, 18)) is False
    