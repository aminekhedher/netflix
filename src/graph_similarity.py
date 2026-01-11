
import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, collect_list, array
from pyspark.sql.types import FloatType
import numpy as np

# ============================================
# CONFIGURATION
# ============================================

JAVA_HOME_PATH = r"C:\Users\lenovo\AppData\Local\Programs\Eclipse Adoptium\jdk-11.0.29.7-hotspot"
os.environ['JAVA_HOME'] = JAVA_HOME_PATH
os.environ['PATH'] = f"{JAVA_HOME_PATH}\\bin;{os.environ.get('PATH', '')}"


# ============================================
# INITIALISATION SPARK
# ============================================

import findspark
findspark.init()

spark = SparkSession.builder \
    .appName("GraphSimilarityFixed") \
    .master("local[*]") \
    .config("spark.executor.memory", "2g") \
    .config("spark.driver.memory", "2g") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# ============================================
# CHARGEMENT DES DONNÉES
# ============================================

print("\n📥 CHARGEMENT DES DONNÉES")
print("-" * 40)

# Ratings
ratings = spark.read.csv(
    "data/raw/ml-100k/u.data",
    sep='\t',
    schema="user_id INT, movie_id INT, rating INT, timestamp LONG"
)

print(f"✅ {ratings.count():,} ratings")
print(f"✅ {ratings.select('user_id').distinct().count()} utilisateurs uniques")
print(f"✅ {ratings.select('movie_id').distinct().count()} films uniques")

# ============================================
# 1. SIMILARITÉS SIMPLIFIÉES (JACCARD)
# ============================================

print("\n🔢 1. CALCUL DES SIMILARITÉS JACCARD")
print("-" * 40)

# Collecter les films par utilisateur
user_films = ratings.groupBy("user_id") \
    .agg(collect_list("movie_id").alias("films")) \
    .cache()

print(f"✓ Films collectés pour {user_films.count()} utilisateurs")

# Fonction de similarité Jaccard
def jaccard_similarity(list1, list2):
    """Calcule la similarité Jaccard entre deux listes"""
    set1 = set(list1)
    set2 = set(list2)
    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))
    return intersection / union if union > 0 else 0

# Prendre un échantillon d'utilisateurs pour la démo
sample_users = user_films.limit(10).collect()

print("\n🔍 SIMILARITÉS ENTRE 5 PREMIERS UTILISATEURS :")
print("   User1 | User2 | Films communs | Similarité Jaccard")
print("   " + "-" * 50)

for i in range(min(5, len(sample_users))):
    for j in range(i+1, min(5, len(sample_users))):
        user1 = sample_users[i]
        user2 = sample_users[j]
        
        set1 = set(user1.films)
        set2 = set(user2.films)
        intersection = len(set1.intersection(set2))
        union = len(set1.union(set2))
        similarity = intersection / union if union > 0 else 0
        
        print(f"   {user1.user_id:5d} | {user2.user_id:5d} | {intersection:13d} | {similarity:17.3f}")

# ============================================
# 2. UTILISATEURS SIMILAIRES À USER 1
# ============================================

print("\n🎯 2. UTILISATEURS LES PLUS SIMILAIRES À L'UTILISATEUR 1")
print("-" * 40)

# Films de l'utilisateur 1
user1_films = ratings.filter(col("user_id") == 1) \
    .select("movie_id") \
    .rdd.flatMap(lambda x: x).collect()
user1_set = set(user1_films)

print(f"✓ Utilisateur 1 a noté {len(user1_set)} films différents")

# Chercher les utilisateurs similaires
print("\n   Recherche des utilisateurs similaires...")

similar_users = []
user_count = 0

# Parcourir un échantillon d'utilisateurs
for user_row in user_films.filter(col("user_id") != 1).limit(100).collect():
    user_count += 1
    user_set = set(user_row.films)
    
    intersection = len(user1_set.intersection(user_set))
    if intersection > 0:  # Au moins un film en commun
        union = len(user1_set.union(user_set))
        similarity = intersection / union
        
        if similarity > 0.1:  # Seuil minimal
            similar_users.append({
                'user_id': user_row.user_id,
                'similarity': similarity,
                'common_films': intersection,
                'total_films': len(user_set)
            })

# Trier par similarité
similar_users.sort(key=lambda x: x['similarity'], reverse=True)

print(f"\n   {len(similar_users)} utilisateurs similaires trouvés (sur {user_count} testés)")

if similar_users:
    print("\n   🏆 TOP 5 UTILISATEURS LES PLUS SIMILAIRES :")
    print("   " + "-" * 60)
    print("   Rang | User ID | Similarité | Films communs | Films totaux")
    print("   " + "-" * 60)
    
    for i, user in enumerate(similar_users[:5], 1):
        print(f"   {i:4d} | {user['user_id']:7d} | {user['similarity']:10.3f} | {user['common_films']:13d} | {user['total_films']:12d}")
    
    best_match = similar_users[0]
    print(f"\n   ✅ Meilleur match: Utilisateur {best_match['user_id']}")
    print(f"      • Similarité Jaccard: {best_match['similarity']:.3f}")
    print(f"      • Films en commun: {best_match['common_films']}")
    print(f"      • Films totaux de l'utilisateur: {best_match['total_films']}")
else:
    print("   ❌ Aucun utilisateur similaire trouvé avec le seuil > 0.1")

# ============================================
# 3. STATISTIQUES DU RÉSEAU
# ============================================

print("\n📈 3. STATISTIQUES DU RÉSEAU D'UTILISATEURS")
print("-" * 40)

# Nombre moyen de films notés par utilisateur
user_stats = ratings.groupBy("user_id") \
    .agg(count("*").alias("num_ratings")) \
    .selectExpr(
        "avg(num_ratings) as avg_ratings",
        "stddev(num_ratings) as std_ratings",
        "min(num_ratings) as min_ratings",
        "max(num_ratings) as max_ratings"
    ).collect()[0]

print(f"📊 STATISTIQUES DES RATINGS PAR UTILISATEUR :")
print(f"   • Moyenne: {user_stats.avg_ratings:.1f} films/utlisateur")
print(f"   • Écart-type: {user_stats.std_ratings:.1f}")
print(f"   • Minimum: {user_stats.min_ratings} films")
print(f"   • Maximum: {user_stats.max_ratings} films")

# Utilisateur le plus actif
most_active = ratings.groupBy("user_id") \
    .agg(count("*").alias("num_ratings")) \
    .orderBy(col("num_ratings").desc()) \
    .first()

print(f"\n👑 UTILISATEUR LE PLUS ACTIF :")
print(f"   • ID: {most_active.user_id}")
print(f"   • Nombre de ratings: {most_active.num_ratings}")

# ============================================
# 4. VISUALISATION DES DONNÉES POUR GRAFANA
# ============================================

print("\n📊 4. PRÉPARATION DES DONNÉES POUR VISUALISATION")
print("-" * 40)

# Créer un DataFrame avec les similarités pour Grafana
if similar_users:
    # Préparer les données
    similarity_data = []
    for user in similar_users[:20]:  # Limiter à 20 pour la visualisation
        similarity_data.append({
            'user_id': user['user_id'],
            'similarity_score': float(user['similarity']),
            'common_films': user['common_films'],
            'is_top_match': 1 if user == similar_users[0] else 0
        })
    
    # Créer le DataFrame
    from pyspark.sql import Row
    similarity_df = spark.createDataFrame([Row(**d) for d in similarity_data])
    
    # Afficher un aperçu
    print("   📋 APERÇU DES SIMILARITÉS (pour Grafana):")
    similarity_df.orderBy(col("similarity_score").desc()).show(5)
    
    # Compter les utilisateurs par niveau de similarité
    print("   📊 DISTRIBUTION DES SIMILARITÉS:")
    similarity_df.createOrReplaceTempView("similarities")
    
    distribution = spark.sql("""
        SELECT 
            CASE 
                WHEN similarity_score >= 0.3 THEN 'Haute (≥0.3)'
                WHEN similarity_score >= 0.2 THEN 'Moyenne (0.2-0.3)'
                WHEN similarity_score >= 0.1 THEN 'Faible (0.1-0.2)'
                ELSE 'Très faible (<0.1)'
            END as similarity_level,
            COUNT(*) as count_users
        FROM similarities
        GROUP BY 1
        ORDER BY similarity_score DESC
    """)
    
    distribution.show()
else:
    print("   ⚠️  Pas assez de données de similarité pour la visualisation")


user_films.unpersist()
spark.stop()
print("\nSession Spark arrêtée.")