noms_carburants = {
    "gazole": "Gazole",
    "sp95": "SP95",
    "sp98": "SP98",
    "e10": "SP95-E10",
    "e85": "Superéthanol E85",
    "gplc": "GPL",
}

couleurs_carburants = {
    "gazole": "#F2C200",
    "sp95": "#6CC04A",
    "e10": "#2E9E44",
    "sp98": "#1B6B30",
    "e85": "#2F80ED",
    "gplc": "#8E44AD",
}

noms_departements = {
    "01": "Ain", "02": "Aisne", "03": "Allier", "04": "Alpes-de-Haute-Provence",
    "05": "Hautes-Alpes", "06": "Alpes-Maritimes", "07": "Ardèche", "08": "Ardennes",
    "09": "Ariège", "10": "Aube", "11": "Aude", "12": "Aveyron",
    "13": "Bouches-du-Rhône", "14": "Calvados", "15": "Cantal", "16": "Charente",
    "17": "Charente-Maritime", "18": "Cher", "19": "Corrèze", "20": "Corse",
    "21": "Côte-d'Or", "22": "Côtes-d'Armor", "23": "Creuse", "24": "Dordogne",
    "25": "Doubs", "26": "Drôme", "27": "Eure", "28": "Eure-et-Loir",
    "29": "Finistère", "30": "Gard", "31": "Haute-Garonne", "32": "Gers",
    "33": "Gironde", "34": "Hérault", "35": "Ille-et-Vilaine", "36": "Indre",
    "37": "Indre-et-Loire", "38": "Isère", "39": "Jura", "40": "Landes",
    "41": "Loir-et-Cher", "42": "Loire", "43": "Haute-Loire", "44": "Loire-Atlantique",
    "45": "Loiret", "46": "Lot", "47": "Lot-et-Garonne", "48": "Lozère",
    "49": "Maine-et-Loire", "50": "Manche", "51": "Marne", "52": "Haute-Marne",
    "53": "Mayenne", "54": "Meurthe-et-Moselle", "55": "Meuse", "56": "Morbihan",
    "57": "Moselle", "58": "Nièvre", "59": "Nord", "60": "Oise",
    "61": "Orne", "62": "Pas-de-Calais", "63": "Puy-de-Dôme", "64": "Pyrénées-Atlantiques",
    "65": "Hautes-Pyrénées", "66": "Pyrénées-Orientales", "67": "Bas-Rhin", "68": "Haut-Rhin",
    "69": "Rhône", "70": "Haute-Saône", "71": "Saône-et-Loire", "72": "Sarthe",
    "73": "Savoie", "74": "Haute-Savoie", "75": "Paris", "76": "Seine-Maritime",
    "77": "Seine-et-Marne", "78": "Yvelines", "79": "Deux-Sèvres", "80": "Somme",
    "81": "Tarn", "82": "Tarn-et-Garonne", "83": "Var", "84": "Vaucluse",
    "85": "Vendée", "86": "Vienne", "87": "Haute-Vienne", "88": "Vosges",
    "89": "Yonne", "90": "Territoire de Belfort", "91": "Essonne", "92": "Hauts-de-Seine",
    "93": "Seine-Saint-Denis", "94": "Val-de-Marne", "95": "Val-d'Oise",
}

noms_services = {
    "Automate CB 24/24": "Automate CB 24/24",
    "Boutique alimentaire": "Boutique alimentaire",
    "Bornes électriques": "Bornes électriques",
    "DAB (Distributeur automatique de billets)": "Distributeur automatique de billets",
    "Lavage automatique": "Lavage automatique",
    "Lavage manuel": "Lavage manuel",
    "Relais colis": "Relais colis",
    "Restauration sur place": "Restauration sur place",
    "Station de gonflage": "Station de gonflage",
    "Toilettes publiques": "Toilettes publiques",
    "Wifi": "Wifi",
}

def nom_carburant(code):
    """Donne le nom d'un carburant à partir de son code"""
    return noms_carburants.get(code, code)

def couleur_carburant(code):
    """Donne la couleur d'un carburant"""
    return couleurs_carburants.get(code, "#888888")

def nom_departement(code):
    """Donne le code et le nom d'un département"""
    return f"{code} - {noms_departements.get(code, 'Inconnu')}"

def nom_service(service):
    """Donne le nom affiché d'un service"""
    return noms_services.get(service, service)