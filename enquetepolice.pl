% ==================================================
% PROJET IA M1 - SYSTÈME EXPERT D'ENQUÊTE POLICIÈRE
% ==================================================

% 1. TYPES DE CRIMES
% ==================
crime_type(assassinat).
crime_type(vol).
crime_type(escroquerie).
crime_type(cybercrime).

% 2. SUSPECTS ET LEURS PROFILS
% ============================
suspect(john, [homme, 35, cuisinier, connu_police]).
suspect(mary, [femme, 28, secretaire, casier_judiciaire_vide]).
suspect(alice, [femme, 42, comptable, relation_victime]).
suspect(bruno, [homme, 50, informaticien, expert_cybersecurite]).
suspect(sophie, [femme, 33, commercante, lien_affaires_victime]).

% 3. PREUVES MATÉRIELLES
% ======================
preuve(couteau_sanglant, [
    type(arme_blanche),
    empreintes([john, victime]),
    lieu(salle_manger),
    heure('21:00')
]).

preuve(ordinateur_portable, [
    type(equipement_informatique),
    donnees_sensibles(voles),
    adresse_ip('192.168.1.15'),
    proprietaire(bruno)
]).

preuve(contrat_frauduleux, [
    type(document),
    signature(alice),
    montant(50000),
    date('2024-01-15')
]).

% 4. FAITS ET RELATIONS
% =====================
victime(monsieur_dupont).

a_motif(john, assassinat).
a_motif(mary, vol).
a_motif(alice, escroquerie).
a_motif(bruno, cybercrime).

connait(john, mary).
connait(alice, bruno).
connait(sophie, victime).

conflit_professionnel(john, victime).
jalousie(john, victime).
difficultes_financieres(mary).
dettes(mary, 15000).
besoin_argent(alice).
acces_comptes(alice).
competences_techniques(bruno).
acces_reseau(bruno).

% 5. PRÉSENCES ET ALIBIS
% ======================
present_sur_lieu(john, salle_manger, '21:00').
present_sur_lieu(mary, salon, '20:45').
present_sur_lieu(alice, bureau, '20:30').
present_sur_lieu(bruno, salle_serveurs, '21:15').

alibi_verifie(sophie, '21:00', reunion_affaires, [temoins(3)]).
alibi_verifie(bruno, '20:45', appel_video, [duree(45)]).

% 6. RÈGLES MÉTIER PRINCIPALES
% ============================
est_coupable(Suspect, Crime) :-
    crime_type(Crime),
    suspect(Suspect, _),
    a_motif(Suspect, Crime),
    avait_opportunite(Suspect, Crime),
    pas_dalibi_solide(Suspect, Crime),
    preuves_incriminantes(Suspect, Crime).

avait_opportunite(Suspect, Crime) :-
    present_sur_lieu(Suspect, Lieu, Heure),
    heure_crime(Heure),
    lieu_crime(Lieu, Crime).

pas_dalibi_solide(Suspect, Crime) :-
    heure_crime(HeureCrime),
    \+ alibi_verifie(Suspect, HeureCrime, _, _).

preuves_incriminantes(Suspect, assassinat) :-
    preuve(_, Attributs),
    member(empreintes(ListeEmpreintes), Attributs),
    member(Suspect, ListeEmpreintes),
    member(type(arme_blanche), Attributs).

preuves_incriminantes(Suspect, cybercrime) :-
    preuve(_, Attributs),
    member(proprietaire(Suspect), Attributs),
    member(donnees_sensibles(voles), Attributs).

preuves_incriminantes(Suspect, escroquerie) :-
    preuve(_, Attributs),
    member(signature(Suspect), Attributs),
    member(type(document), Attributs).

% 7. HEURES ET LIEUX DES CRIMES
% =============================
heure_crime('21:00').
heure_crime('20:45').
heure_crime('20:30').
heure_crime('21:15').

lieu_crime(salle_manger, assassinat).
lieu_crime(salon, vol).
lieu_crime(bureau, escroquerie).
lieu_crime(salle_serveurs, cybercrime).

% 8. PRÉDICATS UTILES POUR L'INTERFACE
% ====================================
% Ces prédicats permettent de tester facilement depuis l'interface

% Test simple de culpabilité
test_culpabilite(Suspect, Crime) :-
    (est_coupable(Suspect, Crime) -> write('true') ; write('false')).