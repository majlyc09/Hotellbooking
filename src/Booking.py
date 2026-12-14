from datetime import date

class Booking: 
    def __init__(
            self,
            booking_ID: int,
            romnummer: int, 
            gjestnavn: str,
            innsjekk: date, 
            utsjekk: date,
    ):
        if booking_ID <= 0:
            raise ValueError("booking_ID må være et positivt tall.")
        if not gjestnavn or not gjestnavn.strip():
            raise ValueError("gjestenavn kan ikke være tomt.")
        if utsjekk <= innsjekk:
            raise ValueError("utsjekkdato må være etter innsjekkdato.")

        self.booking_ID = booking_ID
        self.romnummer = romnummer 
        self.gjestnavn = gjestnavn.strip()
        self.innsjekk = innsjekk
        self.utsjekk = utsjekk

    def antall_netter(self) -> int:
        return(self.utsjekk - self.innsjekk).days

    def overlapper_med(self, annen_innsjekk: date, annen_utsjekk: date,) -> bool:
        if annen_utsjekk <= annen_innsjekk:
            raise ValueError("utsjekkdato må være etter innsjekkdato")
        return self.innsjekk < annen_utsjekk and annen_innsjekk < self.utsjekk

    def __str__(self):
        return(
            f"Booking #{self.booking_ID}: Rom{self.romnummer} | "
            f"{self.gjestnavn} ({self.innsjekk} til {self.utsjekk}, {self.antall_netter()} netter)"
        )
