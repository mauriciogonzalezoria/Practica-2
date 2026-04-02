def analizar_texto(text):
    lines = text.split("\n")
    
    total_lines = len(lines)
    total_words = 0
    words_per_line = []

    for line in lines:
        words = line.split()
        count = len(words)
        total_words += count
        words_per_line.append((line, count))

    average = total_words / total_lines

    lineas_mayores = [
        (line, count)
        for line, count in words_per_line
        if count > average
    ]

    return total_lines, total_words, average, lineas_mayores