from jinja2 import Environment, FileSystemLoader

def generate_html_report(data, output_path):
    """
    Génère un rapport HTML à partir des données d'analyse.

    Args:
        data (dict): Données du scan (résultats, score, url, etc.)
        output_path (str): Chemin du fichier HTML à générer
    """

    # Initialisation de l'environnement Jinja2
    # FileSystemLoader indique où se trouvent les templates HTML
    env = Environment(loader=FileSystemLoader("templates"))

    # Chargement du template HTML
    template = env.get_template("report.html")

    # Injection des données dans le template
    # **data permet de passer toutes les variables au HTML
    html_content = template.render(**data)

    # Écriture du fichier HTML final
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    # Message de confirmation
    print(f"✅ HTML généré : {output_path}")