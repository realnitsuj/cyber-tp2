import math
import time
import hashlib
import random

# Configuration de la simulation
TOTAL_BITS = 32
SIMULATION_BATCH_SIZE = 1000 
NUM_TRIALS = 5               
MASTER_SECRET = b"Aimless_Master_Secret_Key_2026"

def format_identity(base, total_bits):
    if base == 2:
        return ''.join(str(random.randint(0, 1)) for _ in range(total_bits))
    elif base == 4:
        depth = total_bits // 2
        return ''.join(str(random.randint(0, 3)) for _ in range(depth))
    return ""

def simulate_hibe_derivation(identity, depth):
    current_key = MASTER_SECRET
    for i in range(depth):
        current_key = hashlib.pbkdf2_hmac('sha256', current_key, identity[:i+1].encode(), 500)
    return current_key

def demonstrate_bandwidth_problem():
    print("==================================================")
    print("  PARTIE 1 : LA BANDE PASSANTE                    ")
    print("==================================================\n")
    
    # Données issues de l'article (Section 9.5)
    aimless_size_kb = 3
    tor_current_nodes = 7400
    tor_current_size_kb = 632
    
    # Projection pour un passage à l'échelle (ex: WhatsApp)
    scale_factor = 10
    tor_future_nodes = tor_current_nodes * scale_factor
    tor_future_size_kb = tor_current_size_kb * scale_factor
    
    print(f"Réseau actuel ({tor_current_nodes} nœuds) :")
    print(f"- Téléchargement Consensus (État de l'art) : {tor_current_size_kb} KiB")
    print(f"- Téléchargement Paramètres (Aimless)      : {aimless_size_kb} KiB\n")
    
    print(f"Projection mondiale ({tor_future_nodes} nœuds) :")
    print(f"- Téléchargement Consensus (État de l'art) : ~{tor_future_size_kb} KiB (6.3 MB) ! ")
    print(f"- Téléchargement Paramètres (Aimless)      : {aimless_size_kb} KiB (Constant)\n")
    print("-> Conclusion : Sans Aimless Onions, le passage à l'échelle sature la bande passante côté client.\n")

def run_benchmark():
    print("==================================================")
    print("  PARTIE 2 : OPTIMISATION                         ")
    print("==================================================\n")

    bases = [2, 4]
    avg_results = {}

    for base in bases:
        bits_per_level = int(math.log2(base))
        depth = TOTAL_BITS // bits_per_level
        
        print(f"--- Configuration en BASE {base} ---")
        print(f"Profondeur de l'arbre HIBE : {depth} niveaux")
        print(f"Lancement de {NUM_TRIALS} tests de {SIMULATION_BATCH_SIZE} oignons...")
        
        times = []
        for trial in range(NUM_TRIALS):
            start_time = time.time()
            for _ in range(SIMULATION_BATCH_SIZE):
                target_id = format_identity(base, TOTAL_BITS)
                simulate_hibe_derivation(target_id, depth)
            
            trial_time = time.time() - start_time
            times.append(trial_time)
            # Affichage de la progression restauré ici
            print(f"  Test {trial+1}/{NUM_TRIALS} : {trial_time:.2f} s")
            
        avg_time = sum(times) / NUM_TRIALS
        avg_results[base] = avg_time
        
        print(f"\nTemps moyen de calcul      : {avg_time:.2f} secondes\n")

    print("==================================================")
    print("                    CONCLUSION                    ")
    print("==================================================")
    gain = 100 - ((avg_results[4] / avg_results[2]) * 100)
    print(f"Moyenne Base 2 (État de l'art) : {avg_results[2]:.2f} s")
    print(f"Moyenne Base 4 (Perspective)   : {avg_results[4]:.2f} s")
    print(f"-> Gain de performance moyen   : {gain:.2f} %")
    print("==================================================")

if __name__ == "__main__":
    demonstrate_bandwidth_problem()
    run_benchmark()
