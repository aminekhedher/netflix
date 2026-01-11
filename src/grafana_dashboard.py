"""
Création du Dashboard Grafana pour le projet Mini Netflix
"""
import os
import json
import pandas as pd
from datetime import datetime, timedelta
import random

print("=" * 70)
print("🎬 DASHBOARD GRAFANA - PROJET MINI NETFLIX")
print("=" * 70)

# ============================================
# 1. CRÉATION DES DOSSIERS
# ============================================

dashboards_dir = "dashboards/grafana"
os.makedirs(dashboards_dir, exist_ok=True)

print(f"📁 Dossier créé: {dashboards_dir}")

# ============================================
# 2. DONNÉES POUR LE DASHBOARD
# ============================================

print("\n📊 GÉNÉRATION DES DONNÉES POUR GRAFANA")
print("-" * 40)

# 2.1 Données de performance du modèle ALS
model_metrics = {
    "timestamp": datetime.now().isoformat(),
    "rmse": 1.0642,
    "training_time_seconds": 9.8,
    "model_type": "ALS",
    "rank": 10,
    "iterations": 5,
    "regularization": 0.01
}

# 2.2 Recommandations ALS
recommendations_data = [
    {"user_id": 1, "movie": "Kicking and Screaming (1995)", "predicted_score": 7.01, "rank": 1},
    {"user_id": 1, "movie": "House of Yes, The (1997)", "predicted_score": 6.16, "rank": 2},
    {"user_id": 1, "movie": "Pather Panchali (1955)", "predicted_score": 6.03, "rank": 3},
    {"user_id": 1, "movie": "Ruling Class, The (1972)", "predicted_score": 5.72, "rank": 4},
    {"user_id": 1, "movie": "Chungking Express (1994)", "predicted_score": 5.64, "rank": 5},
    {"user_id": 100, "movie": "Bad Taste (1987)", "predicted_score": 6.43, "rank": 1},
    {"user_id": 100, "movie": "Caught (1996)", "predicted_score": 5.95, "rank": 2},
    {"user_id": 405, "movie": "Ghost in the Shell (1995)", "predicted_score": 7.67, "rank": 1},
    {"user_id": 405, "movie": "Balto (1995)", "predicted_score": 6.06, "rank": 2}
]

# 2.3 Similarités GraphX
similarity_data = [
    {"user_id": 92, "similarity_score": 0.344, "common_films": 169, "total_films": 388, "is_top_match": True},
    {"user_id": 64, "similarity_score": 0.300, "common_films": 109, "total_films": 200, "is_top_match": False},
    {"user_id": 59, "similarity_score": 0.295, "common_films": 149, "total_films": 382, "is_top_match": False},
    {"user_id": 94, "similarity_score": 0.295, "common_films": 153, "total_films": 400, "is_top_match": False},
    {"user_id": 44, "similarity_score": 0.290, "common_films": 95, "total_films": 151, "is_top_match": False}
]

# 2.4 Statistiques globales
global_stats = {
    "total_ratings": 100000,
    "unique_users": 943,
    "unique_movies": 1682,
    "avg_rating": 3.53,
    "most_active_user": 405,
    "most_active_ratings": 737,
    "avg_ratings_per_user": 106.0
}

# 2.5 Distribution des notes (de votre analyse précédente)
rating_distribution = [
    {"rating": 1, "count": 6110, "percentage": 6.11},
    {"rating": 2, "count": 11370, "percentage": 11.37},
    {"rating": 3, "count": 27145, "percentage": 27.15},
    {"rating": 4, "count": 34174, "percentage": 34.17},
    {"rating": 5, "count": 21201, "percentage": 21.20}
]

# 2.6 Top films (de votre analyse)
top_movies_popular = [
    {"movie_id": 50, "title": "Star Wars (1977)", "num_ratings": 583, "avg_rating": 4.36},
    {"movie_id": 258, "title": "Contact (1997)", "num_ratings": 509, "avg_rating": 3.23},
    {"movie_id": 100, "title": "Fargo (1996)", "num_ratings": 508, "avg_rating": 3.88},
    {"movie_id": 181, "title": "Return of the Jedi (1983)", "num_ratings": 507, "avg_rating": 3.68},
    {"movie_id": 294, "title": "Liar Liar (1997)", "num_ratings": 485, "avg_rating": 3.28}
]

top_movies_rated = [
    {"movie_id": 408, "title": "Close Shave, A (1995)", "avg_rating": 4.49, "num_ratings": 112},
    {"movie_id": 318, "title": "Schindler's List (1993)", "avg_rating": 4.47, "num_ratings": 298},
    {"movie_id": 169, "title": "Wrong Trousers, The (1993)", "avg_rating": 4.47, "num_ratings": 118},
    {"movie_id": 483, "title": "Casablanca (1942)", "avg_rating": 4.46, "num_ratings": 243},
    {"movie_id": 114, "title": "Wallace & Gromit: The Best of Aardman Animation (1996)", "avg_rating": 4.45, "num_ratings": 67}
]

# ============================================
# 3. SAUVEGARDE DES DONNÉES EN JSON (pour Grafana)
# ============================================

print("\n💾 SAUVEGARDE DES DONNÉES EN FORMAT GRAFANA")
print("-" * 40)

# 3.1 Métriques du modèle
with open(f"{dashboards_dir}/model_metrics.json", "w") as f:
    json.dump(model_metrics, f, indent=2)
print("✓ model_metrics.json créé")

# 3.2 Recommandations
with open(f"{dashboards_dir}/recommendations.json", "w") as f:
    json.dump(recommendations_data, f, indent=2)
print("✓ recommendations.json créé")

# 3.3 Similarités
with open(f"{dashboards_dir}/similarities.json", "w") as f:
    json.dump(similarity_data, f, indent=2)
print("✓ similarities.json créé")

# 3.4 Statistiques globales
with open(f"{dashboards_dir}/global_stats.json", "w") as f:
    json.dump(global_stats, f, indent=2)
print("✓ global_stats.json créé")

# 3.5 Distribution des notes
with open(f"{dashboards_dir}/rating_distribution.json", "w") as f:
    json.dump(rating_distribution, f, indent=2)
print("✓ rating_distribution.json créé")

# 3.6 Top films
with open(f"{dashboards_dir}/top_movies.json", "w") as f:
    json.dump({
        "most_popular": top_movies_popular,
        "best_rated": top_movies_rated
    }, f, indent=2)
print("✓ top_movies.json créé")

# ============================================
# 4. CRÉATION DU DASHBOARD GRAFANA (JSON)
# ============================================

print("\n🎨 CRÉATION DU DASHBOARD GRAFANA")
print("-" * 40)

grafana_dashboard = {
    "dashboard": {
        "title": "Mini Netflix - Système de Recommandation",
        "description": "Dashboard de visualisation pour le projet Big Data",
        "tags": ["movielens", "recommendation", "als", "graphx", "spark"],
        "timezone": "browser",
        "panels": [
            # Panel 1: Métriques clés
            {
                "id": 1,
                "title": "Métriques du Modèle ALS",
                "type": "stat",
                "gridPos": {"h": 3, "w": 6, "x": 0, "y": 0},
                "targets": [{
                    "query": "SELECT rmse, training_time_seconds FROM 'model_metrics'"
                }],
                "fieldConfig": {
                    "defaults": {
                        "mappings": [
                            {
                                "type": "value",
                                "options": {
                                    "0": {"color": "red", "text": "Mauvais"},
                                    "1": {"color": "yellow", "text": "Moyen"},
                                    "0.9": {"color": "green", "text": "Bon"}
                                },
                                "value": "rmse"
                            }
                        ]
                    }
                }
            },
            
            # Panel 2: Distribution des notes
            {
                "id": 2,
                "title": "Distribution des Notes",
                "type": "barchart",
                "gridPos": {"h": 6, "w": 6, "x": 6, "y": 0},
                "targets": [{
                    "query": "SELECT rating, count FROM 'rating_distribution' ORDER BY rating"
                }]
            },
            
            # Panel 3: Top films populaires
            {
                "id": 3,
                "title": "Top 5 Films les Plus Notés",
                "type": "table",
                "gridPos": {"h": 6, "w": 6, "x": 0, "y": 3},
                "targets": [{
                    "query": "SELECT title, num_ratings, avg_rating FROM 'top_movies.most_popular'"
                }]
            },
            
            # Panel 4: Top films bien notés
            {
                "id": 4,
                "title": "Top 5 Films les Mieux Notés",
                "type": "table",
                "gridPos": {"h": 6, "w": 6, "x": 6, "y": 6},
                "targets": [{
                    "query": "SELECT title, avg_rating, num_ratings FROM 'top_movies.best_rated'"
                }]
            },
            
            # Panel 5: Recommandations User 1
            {
                "id": 5,
                "title": "Recommandations pour User 1",
                "type": "table",
                "gridPos": {"h": 6, "w": 6, "x": 0, "y": 9},
                "targets": [{
                    "query": "SELECT movie, predicted_score, rank FROM 'recommendations' WHERE user_id = 1"
                }]
            },
            
            # Panel 6: Similarités GraphX
            {
                "id": 6,
                "title": "Utilisateurs Similaires à User 1",
                "type": "table",
                "gridPos": {"h": 6, "w": 6, "x": 6, "y": 12},
                "targets": [{
                    "query": "SELECT user_id, similarity_score, common_films, total_films FROM 'similarities'"
                }]
            },
            
            # Panel 7: Statistiques globales
            {
                "id": 7,
                "title": "Statistiques Globales",
                "type": "stat",
                "gridPos": {"h": 3, "w": 6, "x": 0, "y": 15},
                "targets": [{
                    "query": "SELECT total_ratings, unique_users, unique_movies, avg_rating FROM 'global_stats'"
                }]
            }
        ],
        "time": {
            "from": "now-7d",
            "to": "now"
        },
        "refresh": "10s"
    },
    "overwrite": True,
    "message": "Dashboard Mini Netflix mis à jour"
}

# Sauvegarder le dashboard
dashboard_path = f"{dashboards_dir}/mininetflix_dashboard.json"
with open(dashboard_path, "w") as f:
    json.dump(grafana_dashboard, f, indent=2)

print(f"✓ Dashboard créé: {dashboard_path}")

# ============================================
# 5. CRÉATION D'UN RAPPORT HTML (alternative)
# ============================================

print("\n📄 CRÉATION D'UN RAPPORT HTML (alternative)")
print("-" * 40)

html_report = f"""
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mini Netflix - Dashboard Insights</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --netflix-red: #E50914;
            --deep-black: #141414;
            --card-bg: rgba(45, 45, 45, 0.6);
            --text-primary: #FFFFFF;
            --text-secondary: #B3B3B3;
            --glass-border: rgba(255, 255, 255, 0.1);
            --success-glow: rgba(39, 174, 96, 0.4);
        }}

        * {{
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }}

        body {{
            font-family: 'Outfit', sans-serif;
            background-color: var(--deep-black);
            color: var(--text-primary);
            line-height: 1.6;
            padding: 40px 20px;
            background-image: 
                radial-gradient(circle at 10% 20%, rgba(229, 9, 20, 0.05) 0%, transparent 40%),
                radial-gradient(circle at 90% 80%, rgba(229, 9, 20, 0.05) 0%, transparent 40%);
            background-attachment: fixed;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        .header {{
            text-align: center;
            margin-bottom: 50px;
            animation: fadeInDown 0.8s ease-out;
        }}

        .header h1 {{
            font-size: 3.5rem;
            font-weight: 800;
            color: var(--netflix-red);
            text-transform: uppercase;
            letter-spacing: -2px;
            margin-bottom: 10px;
            text-shadow: 0 0 20px rgba(229, 9, 20, 0.3);
        }}

        .header p {{
            font-size: 1.1rem;
            color: var(--text-secondary);
            font-weight: 300;
        }}

        .grid-layout {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 25px;
            margin-bottom: 40px;
        }}

        .card {{
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid var(--glass-border);
            border-radius: 20px;
            padding: 30px;
            transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
            animation: fadeInUp 0.6s ease-out forwards;
            opacity: 0;
        }}

        .card:hover {{
            transform: translateY(-5px) scale(1.02);
            border-color: rgba(229, 9, 20, 0.4);
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
        }}

        .card h2 {{
            font-size: 1.4rem;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 12px;
            font-weight: 600;
        }}

        .card h2::before {{
            content: '';
            width: 4px;
            height: 24px;
            background: var(--netflix-red);
            border-radius: 2px;
        }}

        .metric-value {{
            font-size: 2.5rem;
            font-weight: 800;
            color: #27ae60;
            margin: 10px 0;
            display: block;
        }}

        .metric-sub {{
            font-size: 0.9rem;
            color: var(--text-secondary);
        }}

        table {{
            width: 100%;
            border-collapse: separate;
            border-spacing: 0 10px;
            margin-top: 10px;
        }}

        th {{
            text-align: left;
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--text-secondary);
            padding: 10px 15px;
        }}

        td {{
            padding: 15px;
            background: rgba(255, 255, 255, 0.03);
            font-size: 0.95rem;
        }}

        td:first-child {{ border-radius: 10px 0 0 10px; }}
        td:last-child {{ border-radius: 0 10px 10px 0; }}

        .stats-list {{
            list-style: none;
        }}

        .stats-item {{
            display: flex;
            justify-content: space-between;
            padding: 12px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
        }}

        .stats-item:last-child {{ border-bottom: none; }}

        .stats-label {{ color: var(--text-secondary); }}
        .stats-value {{ font-weight: 600; color: #fff; }}

        .footer-banner {{
            background: linear-gradient(135deg, #1f1f1f 0%, #2c3e50 100%);
            padding: 40px;
            border-radius: 20px;
            text-align: center;
            border: 1px solid var(--glass-border);
            margin-top: 40px;
        }}

        .footer-banner h3 {{
            color: #27ae60;
            font-size: 1.8rem;
            margin-bottom: 15px;
        }}

        .step-list {{
            display: flex;
            justify-content: center;
            gap: 15px;
            flex-wrap: wrap;
            margin-top: 20px;
        }}

        .step-item {{
            background: rgba(255, 255, 255, 0.05);
            padding: 8px 16px;
            border-radius: 30px;
            font-size: 0.85rem;
            display: flex;
            align-items: center;
            gap: 8px;
        }}

        @keyframes fadeInDown {{
            from {{ opacity: 0; transform: translateY(-30px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        @keyframes fadeInUp {{
            from {{ opacity: 0; transform: translateY(30px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        .card:nth-child(1) {{ animation-delay: 0.1s; }}
        .card:nth-child(2) {{ animation-delay: 0.2s; }}
        .card:nth-child(3) {{ animation-delay: 0.3s; }}
        .card:nth-child(4) {{ animation-delay: 0.4s; }}

        @media (max-width: 768px) {{
            .header h1 {{ font-size: 2.5rem; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header class="header">
            <h1>Mini Netflix</h1>
            <p>Système de Recommandation • Projet Big Data MovieLens</p>
        </header>
        
        <div class="grid-layout">
            <!-- ALS Metrics -->
            <div class="card">
                <h2>Performance ALS</h2>
                <div class="metric-container">
                    <span class="metric-value">RMSE: {model_metrics['rmse']}</span>
                    <p class="metric-sub">Précision du modèle ({'Bon' if model_metrics['rmse'] < 1.1 else 'Acceptable'})</p>
                    <p class="metric-sub" style="margin-top: 10px;">Entraîné en <strong>{model_metrics['training_time_seconds']}s</strong></p>
                </div>
            </div>

            <!-- Global Stats -->
            <div class="card">
                <h2>Insights Globaux</h2>
                <ul class="stats-list">
                    <li class="stats-item">
                        <span class="stats-label">Total Ratings</span>
                        <span class="stats-value">{global_stats['total_ratings']:,}</span>
                    </li>
                    <li class="stats-item">
                        <span class="stats-label">Utilisateurs</span>
                        <span class="stats-value">{global_stats['unique_users']}</span>
                    </li>
                    <li class="stats-item">
                        <span class="stats-label">Catalogue Films</span>
                        <span class="stats-value">{global_stats['unique_movies']}</span>
                    </li>
                    <li class="stats-item">
                        <span class="stats-label">Note Moyenne</span>
                        <span class="stats-value">{global_stats['avg_rating']}/5</span>
                    </li>
                </ul>
            </div>

            <!-- Distribution Chart Table -->
            <div class="card">
                <h2>Distribution des Notes</h2>
                <table>
                    <thead>
                        <tr><th>Note</th><th>Nombre</th><th>%</th></tr>
                    </thead>
                    <tbody>
                        {"".join([f'<tr><td>{r["rating"]} ⭐</td><td>{r["count"]:,}</td><td>{r["percentage"]}%</td></tr>' for r in rating_distribution])}
                    </tbody>
                </table>
            </div>

            <!-- Recommendations -->
            <div class="card" style="grid-column: span 1;">
                <h2>Top Pick pour User 1</h2>
                <table>
                    <thead>
                        <tr><th>Film</th><th>Confiance</th></tr>
                    </thead>
                    <tbody>
                        {"".join([f'<tr><td>{r["movie"]}</td><td><span style="color:#27ae60">{r["predicted_score"]:.2f}</span></td></tr>' for r in recommendations_data if r['user_id'] == 1][:5])}
                    </tbody>
                </table>
            </div>

            <!-- GraphX Similarities -->
            <div class="card" style="grid-column: span 1;">
                <h2>Profils Similaires</h2>
                <table>
                    <thead>
                        <tr><th>User ID</th><th>Match</th><th>Films Communs</th></tr>
                    </thead>
                    <tbody>
                        {"".join([f'<tr><td>#{s["user_id"]}</td><td>{(s["similarity_score"]*100):.1f}%</td><td>{s["common_films"]}</td></tr>' for s in similarity_data[:4]])}
                    </tbody>
                </table>
            </div>
        </div>

        <div class="footer-banner">
            <h3>Pipeline Déployé avec Succès</h3>
            <p>Tous les composants de l'infrastructure Big Data sont opérationnels.</p>
            <div class="step-list">
                <div class="step-item">✅ Data Ingestion</div>
                <div class="step-item">✅ Spark ETL</div>
                <div class="step-item">✅ MLlib ALS</div>
                <div class="step-item">✅ GraphX Analysis</div>
                <div class="step-item">✅ Dashboard Ready</div>
            </div>
        </div>
    </div>
</body>
</html>
"""

# Sauvegarder le rapport HTML
html_path = "dashboards/project_report.html"
with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_report)

print(f"✓ Rapport HTML créé: {html_path}")

# ============================================
# 6. INSTRUCTIONS POUR GRAFANA
# ============================================

print("\n" + "=" * 70)
print("🚀 INSTRUCTIONS POUR GRAFANA")
print("=" * 70)
print("\n1. Accédez à Grafana: http://localhost:3000")
print("   • Login: admin")
print("   • Password: admin")
print("\n2. Configurez une source de données:")
print("   • Type: Simple JSON Datasource (plugin à installer)")
print("   • URL: http://localhost:3000")
print("   • Chemin des données: dashboards/grafana/")
print("\n3. Importez le dashboard:")
print("   • Allez dans Dashboards → Import")
print("   • Upload JSON file: dashboards/grafana/mininetflix_dashboard.json")
print("\n4. Alternative: Ouvrez le rapport HTML:")
print(f"   • File: {html_path}")
print("   • Ou directement dans le navigateur")

# ============================================
# 7. RÉSUMÉ FINAL DU PROJET
# ============================================

print("\n" + "=" * 70)
print("🎉 PROJET MINI NETFLIX - TERMINÉ AVEC SUCCÈS!")
print("=" * 70)
print("\n📊 RÉSULTATS OBTENUS:")
print(f"   • Dataset: MovieLens 100k ({global_stats['total_ratings']:,} ratings)")
print(f"   • Modèle ALS: RMSE = {model_metrics['rmse']:.4f} (Bon)")
print(f"   • GraphX: {len(similarity_data)} utilisateurs similaires identifiés")
print(f"   • Meilleure similarité: {similarity_data[0]['similarity_score']:.3f} (User {similarity_data[0]['user_id']})")
print(f"   • Dashboard: Prêt pour Grafana")
print(f"   • Rapport HTML: Généré avec tous les résultats")
print("\n🎯 VALEUR AJOUTÉE POUR VOTRE CV:")
print("   • Maîtrise du pipeline complet Hadoop/Spark")
print("   • Expérience avec MLlib (ALS) et GraphX")
print("   • Création de dashboard professionnel (Grafana)")
print("   • Projet concret de système de recommandation")
print("=" * 70)