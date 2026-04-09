# 🚀 URL Scanner – Analyse de Sécurité & Performance

## 📌 Description

Ce projet est un outil d’analyse d’URL développé en Python.
Il permet d’évaluer un site web selon plusieurs critères de sécurité et de performance.

Le scanner exécute plusieurs modules d’analyse et génère automatiquement des rapports détaillés.

---

## 🎯 Fonctionnalités

### 🔍 Analyse complète

* 🔐 Analyse des headers HTTP (sécurité)
* 🔒 Analyse du certificat SSL
* ⚡ Analyse des performances (Google PageSpeed API)

### 📊 Génération de rapports

* JSON (données brutes)
* HTML (rapport lisible)
* PDF (rapport professionnel)

### 🔒 Mode anonymisé (N0)

* Masquage des données sensibles dans les résultats

---

## ⚙️ Installation

```bash
git clone <repo>
cd project

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

---

## 🔑 Configuration

Créer un fichier `.env` à la racine du projet :

```env
PAGESPEED_API_KEY=your_api_key_here
```

---

## ▶️ Utilisation

### Scan standard

```bash
python scan_url.py https://example.com
```

### Scan avec anonymisation (mode N0)

```bash
python scan_url.py https://example.com N0
```

---

## 📂 Structure du projet

```bash
project/
│
├── modules/
│   ├── http/        → Analyse des headers HTTP
│   ├── ssl/         → Analyse du certificat SSL
│   └── pagespeed/   → Analyse des performances
│
├── utils/
│   ├── generate_html.py
│   ├── generate_pdf.py
│   ├── generate_json.py
│   ├── blur.py
│   └── validators_url.py
│
├── templates/
│   └── report.html  → Template du rapport HTML
│
├── reports/         → Rapports générés automatiquement
│
├── scan_url.py      → Script principal
├── requirements.txt
└── README.md
```

---

## 📊 Résultats

Après un scan, les rapports sont générés automatiquement dans :

```bash
reports/html/
reports/pdf/
reports/json/
```

Chaque rapport contient :

* Score global
* Détails par module
* Recommandations de sécurité et performance

---

## 🧠 Fonctionnement

1. Validation de l’URL
2. Exécution des modules :

   * HTTP
   * SSL
   * PageSpeed
3. Calcul du score global
4. Génération des rapports (JSON, HTML, PDF)

---

## 🛠️ Technologies utilisées

* Python
* requests
* jinja2
* weasyprint
* python-dotenv
* validators

---

## 👨‍💻 Auteur

Projet réalisé dans le cadre d’un scanner web automatisé.
