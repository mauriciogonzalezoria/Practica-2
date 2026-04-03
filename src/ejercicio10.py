def simular_competencia(rounds):
    stats = {}

    for ronda in rounds:
        theme = ronda['theme']
        scores = ronda['scores']

        print(f"\n--- Ronda: {theme} ---")

        ganador = None
        max_puntaje = -1

        for participante, jueces in scores.items():
            puntaje = sum(jueces.values())

            if participante not in stats:
                stats[participante] = {
                    'total': 0,
                    'wins': 0,
                    'best': 0,
                    'rounds': 0
                }

            stats[participante]['total'] += puntaje
            stats[participante]['rounds'] += 1

            if puntaje > stats[participante]['best']:
                stats[participante]['best'] = puntaje

            if puntaje > max_puntaje:
                max_puntaje = puntaje
                ganador = participante

        stats[ganador]['wins'] += 1

        print(f"Ganador de la ronda: {ganador} ({max_puntaje} puntos)")

        # ranking parcial
        ranking = sorted(stats.items(), key=lambda x: x[1]['total'], reverse=True)

        print("Tabla parcial:")
        for nombre, data in ranking:
            print(f"{nombre}: {data['total']} pts")

    # tabla final
    print("\n=== RESULTADO FINAL ===")

    ranking_final = sorted(stats.items(), key=lambda x: x[1]['total'], reverse=True)

    for nombre, data in ranking_final:
        promedio = data['total'] / data['rounds']
        print(f"{nombre} | Total: {data['total']} | Wins: {data['wins']} | Best: {data['best']} | Prom: {promedio:.2f}")