#!/bin/bash

echo "============================================"
echo " Generando gráficas del Método de Newton-Raphson"
echo "============================================"

# Verificar que gnuplot está instalado
if ! command -v gnuplot &> /dev/null; then
    echo "Error: gnuplot no está instalado."
    echo "Instalalo con: brew install gnuplot"
    exit 1
fi

echo ""
for file in grafica_*.gep; do
    echo "Procesando: $file"
    gnuplot "$file"
    if [ $? -eq 0 ]; then
        echo "  ✓ OK -> ${file%.gep}.png"
    else
        echo "  ✗ Error en $file"
    fi
done

echo ""
echo "============================================"
echo "¡Todas las gráficas generadas!"
echo ""
echo "Archivos PNG generados:"
ls -la *.png 2>/dev/null || echo "No se encontraron archivos PNG"
echo "============================================"
