# test_java_force.py - Test Java et Spark
import os
import subprocess

print("=== Test Java le plus basique ===")
print("=" * 50)

# Force Java - VOTRE CHEMIN EXACT
java_path = r"C:\Users\lenovo\AppData\Local\Programs\Eclipse Adoptium\jdk-11.0.29.7-hotspot"
os.environ['JAVA_HOME'] = java_path
os.environ['PATH'] = f"{java_path}\\bin;{os.environ.get('PATH', '')}"

print(f"JAVA_HOME: {os.environ['JAVA_HOME']}")

# Test 1: Java fonctionne-t-il ?
print("\n1. Test Java directement:")
try:
    result = subprocess.run(['java', '-version'], capture_output=True, text=True)
    print("✓ Java commande fonctionne")
    print(f"   Version: {result.stderr.splitlines()[0]}")
except Exception as e:
    print(f"✗ Java échoue: {e}")

# Test 2: Pyspark simple
print("\n2. Test PySpark minimal:")
try:
    # Import ABSOLUMENT après avoir défini JAVA_HOME
    import findspark
    findspark.init()
    print("✓ findspark initialisé")
    
    from pyspark.sql import SparkSession
    print("✓ pyspark importé")
    
    # Configuration MINIMALE
    spark = SparkSession.builder \
        .appName("MinimalTest") \
        .master("local[1]") \
        .config("spark.driver.memory", "512m") \
        .getOrCreate()
    
    print("✓ Spark session créée!")
    
    # Test vraiment minimal
    data = [(1,), (2,)]
    df = spark.createDataFrame(data, ["id"])
    print(f"✓ DataFrame test: {df.count()} lignes")
    df.show()
    
    spark.stop()
    print("\n" + "=" * 50)
    print("✅ SUCCÈS COMPLET ! Spark fonctionne avec Java")
    print("=" * 50)
    
except Exception as e:
    print(f"\n✗ Erreur PySpark: {type(e).__name__}")
    print(f"   Détail: {str(e)[:200]}")