class Employe:
    def __init__(self, numPermis, nom, prenom, voiture_service):
        self.numPermis = numPermis
        self.nom = nom
        self.prenom = prenom
        self.voiture_service = voiture_service

    def afficher(self):
        print(f"Numéro de permis: {self.numPermis}")
        print(f"Nom: {self.nom}")
        print(f"Prénom: {self.prenom}")
        print(f"Voiture de service: {self.voiture_service}")

    def affecter_voiture(self, voiture):
        self.voiture_service = voiture
        print(f"Voiture de service de {self.prenom} {self.nom} a été attribuer a  {self.voiture_service}")

    def retirer_voiture(self):
        if self.voiture_service is None:
            print(f"Voiture de service de {self.nom} {self.prenom} n'a pas de voiture de service attribuée.")
            return False 
        
        voiture = self.voiture_service
        self.voiture = None
        self.voiture_service = None
        print(f"Succès: Voiture de service de {self.nom} {self.prenom} a été retirée.")
        return True
    