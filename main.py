import sys
from pathlib import Path
from datetime import date

# Gjør at programmet fungerer BÅDE når du trykker ▶ Run i VS Code og fra terminalen
ROT_MAPPE = Path(__file__).resolve().parent.parent
if str(ROT_MAPPE) not in sys.path:
    sys.path.insert(0, str(ROT_MAPPE))

try:
    from src.Rom import StandardRom, Familierom
except ImportError:
    from src.Rom import StandardRom, Familierom

try:
    from src.Hotell import Hotell
except ImportError:
    from src.Hotell import Hotell


def les_dato(ledetekst: str) -> date:
    while True:
        tekst = input(ledetekst).strip()
        try:
            return date.fromisoformat(tekst)
        except ValueError:
            print("Ugyldig datoformat. Bruk ÅÅÅÅ-MM-DD (f.eks. 2026-12-20).")


def opprett_standard_data(hotell: Hotell) -> None:
    if not hotell.rom:
        hotell.legg_til_rom(StandardRom(101, 1000))
        hotell.legg_til_rom(StandardRom(102, 1100))
        hotell.legg_til_rom(Familierom(201, 1400, ekstraseng_tillegg=250))
        hotell.legg_til_rom(Familierom(202, 1500, ekstraseng_tillegg=300))


def main() -> None:
    datafil = ROT_MAPPE / "data" / "hotell_data.json"
    hotell = Hotell("Fjord Hotell", filsti=str(datafil))
    hotell.last_fra_fil()
    opprett_standard_data(hotell)

    while True:
        print(f"\n=== {hotell.navn} ===")
        print("1. Vis alle rom")
        print("2. Søk etter ledige rom")
        print("3. Opprett ny booking")
        print("4. Vis alle bookinger")
        print("5. Avbestill booking")
        print("0. Lagre og avslutt")

        valg = input("Velg et alternativ: ").strip()

        if valg == "1":
            print("\n--- Alle rom ---")
            for rom in hotell.rom.values():
                print(f"- {rom}")

        elif valg == "2":
            innsjekk = les_dato("Innsjekk (ÅÅÅÅ-MM-DD): ")
            utsjekk = les_dato("Utsjekk (ÅÅÅÅ-MM-DD): ")
            try:
                ledige = hotell.finn_ledige_rom(innsjekk, utsjekk)
                if not ledige:
                    print("Ingen ledige rom i denne perioden.")
                else:
                    print("\n--- Ledige rom ---")
                    for rom in ledige:
                        print(f"- {rom}")
            except ValueError as e:
                print(f"Feil: {e}")

        elif valg == "3":
            try:
                romnummer = int(input("Romnummer: ").strip())
                gjestenavn = input("Gjestenavn: ").strip()
                innsjekk = les_dato("Innsjekk (ÅÅÅÅ-MM-DD): ")
                utsjekk = les_dato("Utsjekk (ÅÅÅÅ-MM-DD): ")
                booking = hotell.opprett_booking(romnummer, gjestenavn, innsjekk, utsjekk)
                pris = hotell.beregn_bookingpris(booking.booking_id)
                hotell.lagre_til_fil()
                print(f"\nBooking opprettet! {booking} | Totalpris: {pris:.2f} kr")
            except ValueError as e:
                print(f"Kunne ikke opprette booking: {e}")

        elif valg == "4":
            print("\n--- Aktive bookinger ---")
            if not hotell.bookinger:
                print("Ingen aktive bookinger.")
            else:
                for booking in hotell.bookinger:
                    pris = hotell.beregn_bookingpris(booking.booking_id)
                    print(f"- {booking} | Pris: {pris:.2f} kr")

        elif valg == "5":
            try:
                booking_id = int(input("Oppgi booking-ID som skal avbestilles: ").strip())
                if hotell.avbestill_booking(booking_id):
                    hotell.lagre_til_fil()
                    print(f"Booking #{booking_id} er avbestilt.")
                else:
                    print(f"Fant ikke booking #{booking_id}.")
            except ValueError:
                print("Booking-ID må være et tall.")

        elif valg == "0":
            hotell.lagre_til_fil()
            print("Data lagret. Avslutter...")
            break
        else:
            print("Ugyldig valg, prøv igjen.")


if __name__ == "__main__":
    main()