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