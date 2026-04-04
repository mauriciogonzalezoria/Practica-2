def procesar_competencia(rounds):
    stats = {}

    for ronda_num, ronda in enumerate(rounds, start=1):
        print(f"\nRonda {ronda_num} - {ronda['theme']}:")

        scores = ronda["scores"]
        resultados_ronda = {}

        # Calcular puntajes de la ronda
        for participante, jueces in scores.items():
            total = sum(jueces.values())
            resultados_ronda[participante] = total

            if participante not in stats:
                stats[participante] = {
                    "total": 0,
                    "wins": 0,
                    "best": 0,
                    "rounds": 0
                }

            stats[participante]["total"] += total
            stats[participante]["rounds"] += 1

            if total > stats[participante]["best"]:
                stats[participante]["best"] = total

        # Ganador de la ronda
        ganador = max(resultados_ronda, key=resultados_ronda.get)
        stats[ganador]["wins"] += 1

        print(f"  Ganador: {ganador} ({resultados_ronda[ganador]} pts)")

        # Tabla parcial
        print("  Tabla parcial:")
        for p, s in sorted(stats.items(), key=lambda x: x[1]["total"], reverse=True):
            print(f"    {p}: {s['total']} pts")

    return stats