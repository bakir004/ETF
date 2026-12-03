import copy
import random as r


def _provjeri_int(vrijednost, naziv, minimum=None, maksimum=None):
    if isinstance(vrijednost, bool) or not isinstance(vrijednost, int):
        raise Exception(f"{naziv} mora biti cijeli broj.")
    if minimum is not None and vrijednost < minimum:
        raise Exception(f"{naziv} mora biti najmanje {minimum}.")
    if maksimum is not None and vrijednost > maksimum:
        raise Exception(f"{naziv} mora biti najvise {maksimum}.")


def _provjeri_vjerovatnocu(vrijednost):
    if isinstance(vrijednost, bool) or not isinstance(vrijednost, (int, float)):
        raise Exception("Vjerovatnoca mora biti realan broj.")
    if not 0 <= vrijednost <= 1:
        raise Exception("Vjerovatnoca mora biti izmedju 0 i 1.")


class ApstraktnaIndividua:
    def __init__(self, DuzinaHromozoma):
        _provjeri_int(DuzinaHromozoma, "Duzina hromozoma", minimum=1)
        self._DuzinaHromozoma = DuzinaHromozoma
        self._Hromozom = [r.randint(0, 1) for _ in range(DuzinaHromozoma)]
        self._Fitness = 0.0

    def GetDuzinaHromozoma(self):
        return self._DuzinaHromozoma

    def SetDuzinaHromozoma(self, DuzinaHromozoma):
        _provjeri_int(DuzinaHromozoma, "Duzina hromozoma", minimum=1)
        self._DuzinaHromozoma = DuzinaHromozoma
        # hromozom se generira ispocetka da bi odgovarao novoj duzini
        self._Hromozom = [r.randint(0, 1) for _ in range(DuzinaHromozoma)]

    def GetHromozom(self):
        return self._Hromozom

    def SetHromozom(self, Hromozom):
        if not isinstance(Hromozom, (list, tuple)):
            raise Exception("Hromozom mora biti niz.")
        if len(Hromozom) != self._DuzinaHromozoma:
            raise Exception("Duzina hromozoma nije odgovarajuca.")
        if any(gen not in (0, 1) or isinstance(gen, bool) for gen in Hromozom):
            raise Exception("Hromozom mora biti binarni niz.")
        self._Hromozom = list(Hromozom)

    def GetFitness(self):
        return self._Fitness

    def SetFitness(self, Fitness):
        if isinstance(Fitness, bool) or not isinstance(Fitness, (int, float)):
            raise Exception("Fitness mora biti realan broj.")
        self._Fitness = float(Fitness)

    def Evaluiraj(self):
        pass


class MojaIndividua(ApstraktnaIndividua):
    def Evaluiraj(self):
        # kriterij ce biti definisan u drugom dijelu vjezbe
        pass


class Populacija:
    def __init__(self, VelicinaPopulacije, VjerovatnocaUkrstanja, VjerovatnocaMutacije,
                 MaxGeneracija, VelicinaElite, DuzinaHromozoma=16):
        self.SetVelicinaPopulacije(VelicinaPopulacije)
        self.SetVjerovatnocaUkrstanja(VjerovatnocaUkrstanja)
        self.SetVjerovatnocaMutacije(VjerovatnocaMutacije)
        self.SetMaxGeneracija(MaxGeneracija)
        self.SetVelicinaElite(VelicinaElite)
        _provjeri_int(DuzinaHromozoma, "Duzina hromozoma", minimum=2)
        self._DuzinaHromozoma = DuzinaHromozoma
        self._Populacija = [MojaIndividua(DuzinaHromozoma) for _ in range(VelicinaPopulacije)]

    # --- Get / Set ---
    def GetVelicinaPopulacije(self):
        return self._VelicinaPopulacije

    def SetVelicinaPopulacije(self, VelicinaPopulacije):
        _provjeri_int(VelicinaPopulacije, "Velicina populacije", minimum=2)
        self._VelicinaPopulacije = VelicinaPopulacije

    def GetVjerovatnocaUkrstanja(self):
        return self._VjerovatnocaUkrstanja

    def SetVjerovatnocaUkrstanja(self, VjerovatnocaUkrstanja):
        _provjeri_vjerovatnocu(VjerovatnocaUkrstanja)
        self._VjerovatnocaUkrstanja = VjerovatnocaUkrstanja

    def GetVjerovatnocaMutacije(self):
        return self._VjerovatnocaMutacije

    def SetVjerovatnocaMutacije(self, VjerovatnocaMutacije):
        _provjeri_vjerovatnocu(VjerovatnocaMutacije)
        self._VjerovatnocaMutacije = VjerovatnocaMutacije

    def GetMaxGeneracija(self):
        return self._MaxGeneracija

    def SetMaxGeneracija(self, MaxGeneracija):
        _provjeri_int(MaxGeneracija, "Maksimalan broj generacija", minimum=1)
        self._MaxGeneracija = MaxGeneracija

    def GetVelicinaElite(self):
        return self._VelicinaElite

    def SetVelicinaElite(self, VelicinaElite):
        _provjeri_int(VelicinaElite, "Velicina elite", minimum=0, maksimum=2)
        self._VelicinaElite = VelicinaElite

    def GetDuzinaHromozoma(self):
        return self._DuzinaHromozoma

    def GetPopulacija(self):
        return self._Populacija

    # --- Operatori ---
    def _provjeri_roditelje(self, p1, p2):
        if not isinstance(p1, ApstraktnaIndividua) or not isinstance(p2, ApstraktnaIndividua):
            raise Exception("Roditelji moraju biti individue.")
        if p1.GetDuzinaHromozoma() != p2.GetDuzinaHromozoma():
            raise Exception("Roditelji moraju imati hromozome iste duzine.")

    def _djeca(self, p1, p2, h1, h2):
        c1, c2 = copy.deepcopy(p1), copy.deepcopy(p2)
        c1.SetHromozom(h1)
        c2.SetHromozom(h2)
        return c1, c2

    def OpUkrstanjaTacka(self, p1, p2):
        """Ukrstanje u jednoj tacki: s vjerovatnocom VjerovatnocaUkrstanja bira se
        tacka k iz {1, ..., n-1} i razmjenjuju se repovi hromozoma od pozicije k.
        Inace su djeca kopije roditelja. Roditelji se ne mijenjaju."""
        self._provjeri_roditelje(p1, p2)
        h1, h2 = list(p1.GetHromozom()), list(p2.GetHromozom())
        if r.random() < self._VjerovatnocaUkrstanja:
            k = r.randint(1, len(h1) - 1)
            h1, h2 = h1[:k] + h2[k:], h2[:k] + h1[k:]
        return self._djeca(p1, p2, h1, h2)

    def OpUkrstanjaDvijeTacke(self, p1, p2):
        """Ukrstanje u dvije tacke: biraju se tacke k1 < k2 i razmjenjuje se
        srednji segment [k1, k2) izmedju roditelja."""
        self._provjeri_roditelje(p1, p2)
        h1, h2 = list(p1.GetHromozom()), list(p2.GetHromozom())
        if r.random() < self._VjerovatnocaUkrstanja:
            k1, k2 = sorted(r.sample(range(1, len(h1)), 2)) if len(h1) > 2 else (1, 1)
            h1, h2 = h1[:k1] + h2[k1:k2] + h1[k2:], h2[:k1] + h1[k1:k2] + h2[k2:]
        return self._djeca(p1, p2, h1, h2)

    def OpBinMutacija(self, individua):
        """Binarna mutacija: svaki gen se invertuje (0 <-> 1) s vjerovatnocom
        VjerovatnocaMutacije. Individua se mijenja i vraca se ona sama."""
        if not isinstance(individua, ApstraktnaIndividua):
            raise Exception("Mutirati se moze samo individua.")
        h = [1 - gen if r.random() < self._VjerovatnocaMutacije else gen
             for gen in individua.GetHromozom()]
        individua.SetHromozom(h)
        return individua

    # nazivi koristeni u primjeru testiranja iz postavke
    OpUkrstanjeTacka = OpUkrstanjaTacka
    OpUkrstanjeDvijeTacke = OpUkrstanjaDvijeTacke
    OpBinMutacije = OpBinMutacija
