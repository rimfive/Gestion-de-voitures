class Voiture :
    def __init__(self, matricule, annee, marque, kilometrage, chauffeur=None):
        self.matricule = matricule
        self.annee = annee
        self.marque = marque
        self.kilometrage = kilometrage
        self.chauffeur = chauffeur
        

    def afficher(self):
        print(f"Matricule: {self.matricule}")
        print(f"Année: {self.annee}")
        print(f"Marque: {self.marque}")
        print(f"Kilométrage: {self.kilometrage}")
        print(f"Chauffeur: {self.chauffeur}")

