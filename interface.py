import sys
import subprocess
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QComboBox, QPushButton, 
                             QTextEdit, QGroupBox, QListWidget, QTabWidget)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class PrologInterface:
    def __init__(self):
        self.prolog_process = None
        
    def query(self, query_str):
        """Exécute une requête Prolog et retourne le résultat"""
        try:
            # Créer un processus Prolog avec le bon format
            cmd = ["swipl", "-q", "-g", f"consult('enquetepolice.pl'), {query_str}, write('true'), nl", "-t", "halt"]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            
            # Debug: afficher la sortie complète
            print(f"Requête: {query_str}")
            print(f"Sortie: '{result.stdout}'")
            print(f"Erreur: '{result.stderr}'")
            print(f"Code retour: {result.returncode}")
            
            if "true" in result.stdout:
                return "true"
            else:
                return "false"
                
        except Exception as e:
            return f"Erreur: {str(e)}"

class PoliceExpertSystemGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.prolog_interface = PrologInterface()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("Système Expert d'Enquête Policière")
        self.setGeometry(100, 100, 900, 700)
        
        # Widget central et layout principal
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Titre
        title = QLabel("SYSTÈME EXPERT D'ENQUÊTE POLICIÈRE")
        title.setAlignment(Qt.AlignCenter)
        title_font = QFont("Arial", 16, QFont.Bold)
        title.setFont(title_font)
        main_layout.addWidget(title)
        
        # Onglets
        tabs = QTabWidget()
        main_layout.addWidget(tabs)
        
        # Onglet 1: Vérification de culpabilité
        tab1 = QWidget()
        tab1_layout = QVBoxLayout(tab1)
        
        group_verif = QGroupBox("Vérifier la culpabilité d'un suspect")
        group_layout = QVBoxLayout(group_verif)
        
        # Sélection du suspect
        suspect_layout = QHBoxLayout()
        suspect_layout.addWidget(QLabel("Suspect:"))
        self.suspect_combo = QComboBox()
        self.suspect_combo.addItems(["john", "mary", "alice", "bruno", "sophie"])
        suspect_layout.addWidget(self.suspect_combo)
        suspect_layout.addStretch()
        group_layout.addLayout(suspect_layout)
        
        # Sélection du crime
        crime_layout = QHBoxLayout()
        crime_layout.addWidget(QLabel("Type de crime:"))
        self.crime_combo = QComboBox()
        self.crime_combo.addItems(["assassinat", "vol", "escroquerie", "cybercrime"])
        crime_layout.addWidget(self.crime_combo)
        crime_layout.addStretch()
        group_layout.addLayout(crime_layout)
        
        # Bouton de vérification
        self.verify_btn = QPushButton("Vérifier la culpabilité")
        self.verify_btn.clicked.connect(self.verify_culpability)
        group_layout.addWidget(self.verify_btn)
        
        # Résultat
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        group_layout.addWidget(self.result_text)
        
        tab1_layout.addWidget(group_verif)
        tabs.addTab(tab1, "Vérification")
        
        # Onglet 2: Liste des suspects
        tab2 = QWidget()
        tab2_layout = QVBoxLayout(tab2)
        
        group_suspects = QGroupBox("Liste des suspects")
        group_layout2 = QVBoxLayout(group_suspects)
        
        self.suspects_list = QListWidget()
        group_layout2.addWidget(self.suspects_list)
        
        self.load_suspects_btn = QPushButton("Charger les suspects")
        self.load_suspects_btn.clicked.connect(self.load_suspects)
        group_layout2.addWidget(self.load_suspects_btn)
        
        tab2_layout.addWidget(group_suspects)
        tabs.addTab(tab2, "Suspects")
        
        # Onglet 3: Preuves disponibles
        tab3 = QWidget()
        tab3_layout = QVBoxLayout(tab3)
        
        group_evidence = QGroupBox("Preuves disponibles")
        group_layout3 = QVBoxLayout(group_evidence)
        
        self.evidence_list = QListWidget()
        group_layout3.addWidget(self.evidence_list)
        
        self.load_evidence_btn = QPushButton("Charger les preuves")
        self.load_evidence_btn.clicked.connect(self.load_evidence)
        group_layout3.addWidget(self.load_evidence_btn)
        
        tab3_layout.addWidget(group_evidence)
        tabs.addTab(tab3, "Preuves")
        
        # Onglet 4: Analyse complète
        tab4 = QWidget()
        tab4_layout = QVBoxLayout(tab4)
        
        group_analysis = QGroupBox("Analyse complète de toutes les culpabilités")
        group_layout4 = QVBoxLayout(group_analysis)
        
        self.analyze_btn = QPushButton("Lancer l'analyse complète")
        self.analyze_btn.clicked.connect(self.analyze_all)
        group_layout4.addWidget(self.analyze_btn)
        
        self.analysis_text = QTextEdit()
        self.analysis_text.setReadOnly(True)
        group_layout4.addWidget(self.analysis_text)
        
        tab4_layout.addWidget(group_analysis)
        tabs.addTab(tab4, "Analyse complète")
        
        # Charger les données initiales
        self.load_suspects()
        self.load_evidence()
        
    def verify_culpability(self):
        suspect = self.suspect_combo.currentText()
        crime = self.crime_combo.currentText()
        
        query = f"est_coupable({suspect}, {crime})"
        result = self.prolog_interface.query(query)
        
        if "true" in result:
            self.result_text.setText(f"{suspect} est COUPABLE de {crime}!")
        elif "false" in result:
            self.result_text.setText(f"{suspect} n'est PAS COUPABLE de {crime}.")
        else:
            self.result_text.setText(f"Résultat: {result}")
    
    def load_suspects(self):
        self.suspects_list.clear()
        # Utiliser les données statiques pour l'instant
        suspects = [
            "john: [homme, 35, cuisinier, connu_police]",
            "mary: [femme, 28, secretaire, casier_judiciaire_vide]",
            "alice: [femme, 42, comptable, relation_victime]",
            "bruno: [homme, 50, informaticien, expert_cybersecurite]",
            "sophie: [femme, 33, commercante, lien_affaires_victime]"
        ]
        
        for suspect in suspects:
            self.suspects_list.addItem(suspect)
    
    def load_evidence(self):
        self.evidence_list.clear()
        # Utiliser les données statiques pour l'instant
        evidence = [
            "couteau_sanglant: [type(arme_blanche), empreintes([john, victime]), lieu(salle_manger), heure(21:00)]",
            "ordinateur_portable: [type(equipement_informatique), donnees_sensibles(voles), adresse_ip(192.168.1.15), proprietaire(bruno)]",
            "contrat_frauduleux: [type(document), signature(alice), montant(50000), date(2024-01-15)]"
        ]
        
        for item in evidence:
            self.evidence_list.addItem(item)
    
    def analyze_all(self):
        self.analysis_text.clear()
        suspects = ["john", "mary", "alice", "bruno", "sophie"]
        crimes = ["assassinat", "vol", "escroquerie", "cybercrime"]
        
        results = "=== ANALYSE COMPLÈTE ===\n\n"
        
        for suspect in suspects:
            for crime in crimes:
                query = f"est_coupable({suspect}, {crime})"
                result = self.prolog_interface.query(query)
                
                if "true" in result:
                    results += f"{suspect} est COUPABLE de {crime}!\n"
                elif "false" in result:
                    results += f"{suspect} n'est PAS COUPABLE de {crime}.\n"
                else:
                    results += f"{suspect} - {crime}: Résultat indéterminé\n"
            
            results += "\n"
        
        self.analysis_text.setText(results)

def main():
    app = QApplication(sys.argv)
    window = PoliceExpertSystemGUI()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()