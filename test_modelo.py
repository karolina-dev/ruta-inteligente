import pytest
from modelo_transporte import predecir_calidad_ruta

def test_prediccion_media():
    """Prueba: una ruta con tiempo promedio y sin transbordos debería predecirse como 'media'."""
    resultado = predecir_calidad_ruta(5, 0, 'media')
    assert resultado == 'media'

def test_prediccion_alta_congestion():
    """Prueba: una ruta con alta congestión debería predecirse como 'alta'."""
    resultado = predecir_calidad_ruta(10, 1, 'alta')
    assert resultado == 'alta'

def test_prediccion_baja_congestion():
    """Prueba: una ruta rápida y sin transbordos debería predecirse como 'baja'."""
    resultado = predecir_calidad_ruta(3, 0, 'baja')
    assert resultado == 'baja'
