from tuomari import Tuomari, onko_peli_paattynyt


class KiviPaperiSakset:
    def pelaa(self):
        tuomari = Tuomari()
        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(tuomari)

            if onko_peli_paattynyt(tuomari.ekan_pisteet, tuomari.tokan_pisteet):
                print("Peli päättyi vähintään kolmeen voittoon ja kahden voiton johtoon!")
                break

            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        print("Kiitos!")
        print(tuomari)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    def _toisen_siirto(self, ensimmaisen_siirto):
        raise NotImplementedError

    def _onko_ok_siirto(self, siirto):
        return siirto in ("k", "p", "s")
