# Biblothèques nécessaires au TP
import turtle as tl
import random as rd

##################################################################
# SOUS-PROGRAMMES DE GESTION DES OUVERTURES ######################
#                                           ######################
# ajouter_ouverture, supprimer_ouvertures   ######################
##################################################################

def ajouter_ouverture(ouverture, piece):
    piece["ouvertures"].append(ouverture)

def supprimer_ouvertures(piece):
    piece["ouvertures"] = []

    ##################################################################
# SOUS-PROGRAMMES DE GESTION DES OBSTACLES  ######################
#                                           ######################
# ajouter_obstacle, supprimer_obstacles     ######################
##################################################################

def ajouter_obstacle(obstacle, piece):
    piece["obstacles"].append(obstacle)

def supprimer_obstacles(piece):
    piece["obstacles"] = []

    ####################################################################################
# SOUS-PROGRAMMES DE TRACAGE DES ELEMENTS DE L'ENVIRONNEMENT  ######################
#                                                             ######################
# tracer_piece, tracer_ouvertures_piece                       ######################
# tracer_obstacles_piece, tracer_environnement                ######################
####################################################################################

def initialiser_environnement() :

    piece = { 'nom' : 'entrepot' , 'dimensions' : (400,400), 'coin_HD' : (200,200),
          'couleur' : 'blue', 'trait' : 5, 'ouvertures': [], 'obstacles' : []}

    ouverture = {'nom': 'porte1', 'largeur': 60, 'distance_porte_angle' :  100, 'coin_gauche_mur' :(200,200),
              'pos_porte' : (), 'couleur' : 'orange', 'trait' : 10 }

    obstacle = {'nom': 'obstacle1', 'type': 'rond', 'centre': (50,50), 'dim' : 20, 'couleur' : 'green', 'trait' : 10 }


    ajouter_ouverture (ouverture, piece)

    ajouter_obstacle (obstacle, piece)

    return piece

def tracer_piece(piece):
    hauteur, largeur = piece["dimensions"]
    
    # definir le trait et la couleur (donnée dans le dictionnaire piece si dessous)
    tl.width(piece["trait"])
    tl.color(piece["couleur"])

    # se positionner au coin haut droit de la piece
    tl.up()
    tl.goto(piece["coin_HD"]) 
    tl.setheading(-90) #mettre la fleche vers le bas
    tl.down()

    # tracer la piece
    for _ in range(2):
        tl.forward(hauteur)
        tl.right(90)
        tl.forward(largeur)
        tl.right(90)
    
    tl.up()


def tracer_ouvertures_piece(piece):
    x_HD, y_HD = piece["coin_HD"]

    for ouverture in piece["ouvertures"]:
        # style
        tl.width(ouverture["trait"])
        tl.color(ouverture["couleur"])

        # point haut de la porte sur le mur droit
        tl.up()
        tl.goto(x_HD, y_HD)
        tl.setheading(-90)                    # vers le bas
        tl.forward(ouverture["distance_porte_angle"])

        # tracer la porte (verticale)
        tl.down()
        tl.forward(ouverture["largeur"])
        tl.up()

        #enregistrer le centre de la porte
        y_centre = y_HD - ouverture["distance_porte_angle"] - ouverture["largeur"]/2
        ouverture["pos_porte"] = (x_HD, y_centre)



def tracer_obstacles_piece(piece):
    for obstacle in piece["obstacles"]:
        tl.width(obstacle["trait"])
        tl.color(obstacle["couleur"])

        if obstacle["type"] == "rond":
            x, y = obstacle["centre"]
            r = obstacle["dim"]
            tl.up()
            tl.goto(x, y - r)    
            tl.setheading(0)
            tl.down()
            tl.circle(r)
            tl.up()

        elif obstacle["type"] == "carre":
            x, y = obstacle["centre"]
            cote = obstacle["dim"] * 2
            tl.up(); tl.goto(x, y); tl.setheading(0)
            tl.down()
            for _ in range(4):
                tl.forward(cote)
                tl.left(90)
            tl.up()


def tracer_environnement(piece):
    tracer_piece(piece)
    tracer_ouvertures_piece(piece)
    tracer_obstacles_piece(piece)


####################################################################################
# INITIALISATION ET AFFICHAGE DE L'ENVIRONNEMENT              ######################
#                                                             ######################
# initialiser_environnement, afficher_info_environnement      ######################
####################################################################################
# ces deux sous-programmes seront à utiliser à la place de la création faite dans  #
# le TP3 -- Cela peut simuler la lecture des informations dans un fichier          #
####################################################################################

def initialiser_environnement() :

    piece = { 'nom' : 'entrepot' , 'dimensions' : (400,400), 'coin_HD' : (200,200),
          'couleur' : 'blue', 'trait' : 5, 'ouvertures': [], 'obstacles' : []}

    ouverture = {'nom': 'porte1', 'largeur': 60, 'distance_porte_angle' :  100, 'coin_gauche_mur' :(200,200),
              'pos_porte' : (), 'couleur' : 'orange', 'trait' : 10 }

    obstacle = {'nom': 'obstacle1', 'type': 'rond', 'centre': (50,50), 'dim' : 20, 'couleur' : 'green', 'trait' : 10 }


    ajouter_ouverture (ouverture, piece)

    ajouter_obstacle (obstacle, piece)

    return piece

########

def afficher_info_environnement(ref_env):

    print('PIECE -----------------------' )
    for key in ref_env.keys() :
        if key not in ['ouvertures', 'obstacles']:
            print('\t', key, ' = ', ref_env[key])

    nb_ouvertures = len(ref_env['ouvertures'])
    nb_obstacles = len(ref_env['ouvertures'])
    for ouv in range (nb_ouvertures):
        print('OUVERTURE ', ouv+1, ' = ', ref_env['ouvertures'][ouv])
    for obs in range(nb_obstacles):
        print('OBSTACLE ', obs+1, ' = ', ref_env['obstacles'][obs])

    return None

########
####################################################################################
# SOUS-PROGRAMMES DE GESTION DES DEPLACEMENT DU ROBOT.        ######################
#                                                             ######################
# ajouter_trajectoire, supprimer_trajectoire                  ######################
####################################################################################


def ajouter_trajectoire(robot, trajectoire):
    robot['trajectoire'].extend(trajectoire)

def supprimer_trajectoire(robot):
    robot['trajectoire'].clear()

####################################################################################
# SOUS-PROGRAMMES DE GESTION DE LA MISSION DU ROBOT             ####################
#                                                               ####################
# definir_mission_robot donnée ci-après pour définir le robot   ####################
# et la trajectoire à effectuer lors de la mission              ####################
#                                                               ####################
# valider_position pour lisser les petites différences < delta  ####################
# entre la position courante et la positions attendue           ####################
####################################################################################

def definir_mission_robot(ref_env):

    # Caractéristiques du robot à utiliser
    robot = { 'nom' : 'r2d2', 'couleur':'red', 'trait' : 3, 'pos_robot': (), 'sens': 0, 'trajectoire' : []}

    # Définition de la trajectoire
    trajectoire = [ [(250,90), 2, 100, ()], [(150,90), 1, 50, ()], [(150, 140), 2, 250, ()],
                [(-100, 140), 3, 100, ()], [ (-100, 40), 0, 100, ()] ]

    ajouter_trajectoire(robot, trajectoire)

    nb_ouvertures = len(ref_env['ouvertures'])
    if nb_ouvertures != 0 :
        ouverture_entree = ref_env['ouvertures'][0]
        X_robot_depart = ouverture_entree['pos_porte'][0]
        Y_robot_depart = ouverture_entree['pos_porte'][1]
        X_robot_depart = X_robot_depart + 50
        Y_robot_depart = Y_robot_depart + ouverture_entree['largeur']/2

        robot['pos_robot'] = (X_robot_depart, Y_robot_depart)

        robot['sens'] = 2
    return robot

def valider_position(ref_position_courante, ref_debut_segment, delta): 
    validite_OK = False
    
    x1,y1 = ref_position_courante
    print('TRACE x1 y1 = ', x1, y1)
    x2,y2 = ref_debut_segment
    print('TRACE x2, y2 = ', x2, y2)
    intervaleX2 = range(x2-delta, x2+delta)
    intervaleY2 = range(y2-delta, y2+delta)
    if x1 in intervaleX2 and y1 in intervaleY2 :
        validite_OK = True
    return validite_OK

####################################################################################
# à compléter avec                                              ####################
# modifier_orientation, positionner_robot, exécuter_trajectoire ####################

def modifier_orientation(robot, nouvelle_orientation):
    # si differente mettre a jour l'orientation
    if robot['sens'] != nouvelle_orientation:
        robot['sens'] = nouvelle_orientation
    tl.setheading(robot["sens"] * 90)

def positionner_robot(robot, position_xy):
    tl.up()
    # aller a la position souhaitée
    tl.goto(position_xy)
    # mettre a jour la position du robot
    robot["pos_robot"] = position_xy

def executer_trajectoire(robot, piece):
    print("TRACE: début executer_trajectoire")

    # stylos du robot (une seule fois)
    tl.width(robot["trait"])
    tl.color(robot["couleur"])

    for i, segment in enumerate(robot["trajectoire"], start=1):
        depart_xy, sens_seg, distance, arrivee_xy = segment

        # se placer AU DÉPART du segment (stylet levé)
        positionner_robot(robot, depart_xy)

        # valider la position de départ (avec la fonction prof)
        if not valider_position(robot["pos_robot"], depart_xy, 5):
            print(f"TRACE: départ segment {i} invalide, on arrête.")
            break

        # orienter puis tracer le segment
        modifier_orientation(robot, sens_seg)
        tl.down()
        tl.forward(distance)
        tl.up()

        # maj de la fin de segment + position robot
        x_fin, y_fin = tl.position()
        segment[3] = (x_fin, y_fin)
        robot["pos_robot"] = (x_fin, y_fin)

        print(f"TRACE: seg {i} OK, fin = {segment[3]}")



########################################################################
# PROGRAMME PRNCIPAL A EXECUTER                     ####################
########################################################################

mode_trace = True             # permet d'activer ou désactiver le mode trace
                              # modifier vos codes en conséquence pour que 
                              # les messages de trace s'affichent ou pas suivant le cas

environnement = initialiser_environnement()

if mode_trace :
        print('TRACE =', environnement)  # S'affiche uniquement si le mode trace est actif

afficher_info_environnement(environnement)

tracer_environnement(environnement)

robot = definir_mission_robot(environnement)

executer_trajectoire(robot, environnement)


