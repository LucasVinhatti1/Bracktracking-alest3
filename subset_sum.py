
import time
import random
import sys

# Contador global de iterações para análise de complexidade
iteration_count = 0

# ============================================================
# PARTE 1: Primeira solução (encontra o PRIMEIRO subconjunto)
# ============================================================

def subset_sum_first(nums, target=0):
    """
    Encontra o PRIMEIRO subconjunto cuja soma é igual a target.
    Usa backtracking: tenta incluir/excluir cada elemento.
    
    Complexidade: O(2^n) no pior caso (explora todas combinações)
    Na prática é mais rápido pois para ao encontrar a primeira solução.
    """
    global iteration_count
    iteration_count = 0
    result = []
    
    def backtrack(index, current_subset, current_sum):
        global iteration_count
        iteration_count += 1

        # Caso base: soma atingida
        if current_sum == target:
            if current_subset:  # subconjunto não-vazio
                result.extend(current_subset)
                return True
        
        # Caso base: sem mais elementos para escolher
        if index == len(nums):
            return False
        
        # Poda: se chegou ao final sem solução
        for i in range(index, len(nums)):
            iteration_count += 1
            # Inclui o elemento atual
            current_subset.append(nums[i])
            if backtrack(i + 1, current_subset, current_sum + nums[i]):
                return True
            # Não incluiu - backtrack
            current_subset.pop()
        
        return False
    
    found = backtrack(0, [], 0)
    return result if found else None


# ============================================================
# PARTE 2: Segunda solução (encontra TODOS os subconjuntos)
# ============================================================

def subset_sum_all(nums, target=0):
    """
    Encontra TODOS os subconjuntos cuja soma é igual a target.
    Usa backtracking: explora todas as combinações possíveis.
    
    Complexidade: O(2^n) — sempre explora todas as combinações.
    """
    global iteration_count
    iteration_count = 0
    all_results = []
    
    def backtrack(index, current_subset, current_sum):
        global iteration_count
        iteration_count += 1

        # Verifica se soma é atingida (subconjunto não-vazio)
        if current_sum == target and current_subset:
            all_results.append(list(current_subset))
        
        # Explora todas as escolhas a partir do índice atual
        for i in range(index, len(nums)):
            iteration_count += 1
            current_subset.append(nums[i])
            backtrack(i + 1, current_subset, current_sum + nums[i])
            current_subset.pop()  # backtrack
    
    backtrack(0, [], 0)
    return all_results


# ============================================================
# PARTE 3: Função de teste com contagem e tempo
# ============================================================

def run_test(label, nums, mode="first"):
    global iteration_count
    print(f"\n{'='*60}")
    print(f"Conjunto: {label}")
    print(f"Elementos: {nums}")
    print(f"n = {len(nums)}, 2^n = {2**len(nums)}")
    
    iteration_count = 0
    start = time.perf_counter()
    
    if mode == "first":
        result = subset_sum_first(nums)
        elapsed = time.perf_counter() - start
        iters = iteration_count
        print(f"\n[PRIMEIRA SOLUÇÃO]")
        if result:
            print(f"  Subconjunto encontrado: {result}  (soma = {sum(result)})")
        else:
            print(f"  Nenhum subconjunto com soma zero encontrado.")
        print(f"  Iterações: {iters}")
        print(f"  Tempo: {elapsed*1000:.4f} ms")
    
    elif mode == "all":
        results = subset_sum_all(nums)
        elapsed = time.perf_counter() - start
        iters = iteration_count
        print(f"\n[TODOS OS SUBCONJUNTOS]")
        if results:
            print(f"  Total encontrado: {len(results)}")
            for r in results[:10]:  # mostra até 10
                print(f"    {r}  (soma = {sum(r)})")
            if len(results) > 10:
                print(f"    ... e mais {len(results)-10} subconjuntos.")
        else:
            print(f"  Nenhum subconjunto com soma zero encontrado.")
        print(f"  Iterações: {iters}")
        print(f"  Tempo: {elapsed*1000:.4f} ms")
    
    return iteration_count, elapsed


# ============================================================
# PARTE 4: Testes com os exemplos do enunciado
# ============================================================

def run_all_examples():
    print("\n" + "#"*60)
    print("# TESTES COM EXEMPLOS DO ENUNCIADO")
    print("#"*60)

    examples = [
        ("Exemplo 1 (enunciado)", [-7, -3, -2, 5, 8]),
        ("Exemplo 2", [1, 2, 3, 4, 5, 10]),
        ("Exemplo 3", [-5, 2, 3, -1, 1]),
    ]

    table_rows = []

    for label, nums in examples:
        i1, t1 = run_test(label, nums, mode="first")
        i2, t2 = run_test(label, nums, mode="all")
        table_rows.append((label, len(nums), 2**len(nums), i1, t1*1000, i2, t2*1000))

    print("\n\n" + "="*100)
    print("TABELA DE RESULTADOS - EXEMPLOS")
    print("="*100)
    print(f"{'Conjunto':<30} {'n':>4} {'2^n':>8} {'Iter1ª':>10} {'Tempo1ª(ms)':>12} {'IterTodas':>12} {'TempoTodas(ms)':>15}")
    print("-"*100)
    for row in table_rows:
        label, n, pow2, i1, t1, i2, t2 = row
        print(f"{label:<30} {n:>4} {pow2:>8} {i1:>10} {t1:>12.4f} {i2:>12} {t2:>15.4f}")


# ============================================================
# PARTE 5: Teste de performance com conjuntos grandes
# ============================================================

def run_performance_tests():
    print("\n\n" + "#"*60)
    print("# TESTES DE PERFORMANCE - CONJUNTOS GRANDES")
    print("#"*60)

    sizes = [10, 15, 20, 25, 30]  # 2^30 ~1 bilhão - limite prático

    table_rows = []
    
    for n in sizes:
        # Gera conjunto com garantia de ter solução (adiciona pares opostos)
        half = n // 2
        positives = [random.randint(1, 50) for _ in range(half)]
        negatives = [-x for x in positives[:half//2]]  # garante solução
        rest = [random.randint(-30, 30) for _ in range(n - len(positives) - len(negatives))]
        nums = positives + negatives + rest
        random.shuffle(nums)

        # Primeira solução
        i1, t1 = run_test(f"Aleatório n={n}", nums, mode="first")
        
        # Todos (apenas para n<=25 para não travar)
        if n <= 22:
            i2, t2 = run_test(f"Aleatório n={n}", nums, mode="all")
        else:
            i2, t2 = -1, -1
            print(f"\n  [TODAS as soluções] n={n}: pulado (muito grande para exibir, 2^n={2**n})")

        table_rows.append((n, 2**n, i1, t1*1000, i2, t2*1000 if t2 != -1 else -1))

    print("\n\n" + "="*110)
    print("TABELA DE RESULTADOS - PERFORMANCE")
    print("="*110)
    print(f"{'n':>4} {'2^n':>12} {'Iter1ª':>12} {'Tempo1ª(ms)':>14} {'IterTodas':>14} {'TempoTodas(ms)':>16}")
    print("-"*110)
    for row in table_rows:
        n, pow2, i1, t1, i2, t2 = row
        iter_all = str(i2) if i2 != -1 else "N/A"
        time_all = f"{t2:.4f}" if t2 != -1 else "N/A"
        print(f"{n:>4} {pow2:>12} {i1:>12} {t1:>14.4f} {iter_all:>14} {time_all:>16}")


# ============================================================
# ANÁLISE DE COMPLEXIDADE (impressa)
# ============================================================

def print_complexity_analysis():
    print("\n\n" + "#"*60)
    print("# ANÁLISE DE COMPLEXIDADE")
    print("#"*60)
    print("""
PROBLEMA DA SOMA DOS SUBCONJUNTOS - BACKTRACKING
-------------------------------------------------

1. PRIMEIRA SOLUÇÃO (subset_sum_first):
   - Estratégia: DFS com backtracking, para ao encontrar o 1º resultado.
   - Melhor caso:  O(n)     — solução encontrada logo no início
   - Caso médio:   O(2^n/2) — depende de onde a solução está
   - Pior caso:    O(2^n)   — sem solução ou solução no final
   - Espaço:       O(n)     — pilha de recursão

2. TODAS AS SOLUÇÕES (subset_sum_all):
   - Estratégia: DFS com backtracking, explora TODAS as combinações.
   - Melhor caso:  O(2^n)   — sempre explora tudo
   - Caso médio:   O(2^n)
   - Pior caso:    O(2^n)
   - Espaço:       O(n)     — pilha de recursão + resultados

CONCLUSÃO:
  Ambas são O(2^n) no pior caso.
  A 1ª solução é mais rápida na prática (termina cedo se achar).
  A 2ª sempre percorre O(2^n) combinações.
  
  Crescimento: para n=20 → ~1 milhão combinações
               para n=30 → ~1 bilhão combinações
               para n=50 → inviável na prática
""")


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    print_complexity_analysis()
    run_all_examples()
    run_performance_tests()
