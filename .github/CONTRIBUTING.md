# Contributing to ETL Chunk Embedding

¡Gracias por tu interés en contribuir! 🎉

## 🚀 Cómo contribuir

### 1. Fork el repositorio

Haz un fork del proyecto y clónalo localmente:

```bash
git clone https://github.com/facuvgaa/chun-embedding-to-qdrant.git
cd chun-embedding-to-qdrant
```

### 2. Crea una rama

Crea una rama para tu feature o fix:

```bash
git checkout -b feature/mi-nueva-funcionalidad
# o
git checkout -b fix/arreglo-de-bug
```

### 3. Desarrolla y prueba

```bash
# Levanta los servicios
docker compose up -d

# Realiza tus cambios
# ...

# Verifica que todo funcione
docker compose logs -f
```

### 4. Linting

Asegúrate de que tu código pase los linters:

```bash
# Instala flake8
pip install flake8 pylint

# Ejecuta el linting
flake8 dags/ --max-line-length=120
pylint dags/*.py --max-line-length=120
```

### 5. Commit y Push

```bash
git add .
git commit -m "feat: descripción clara del cambio"
git push origin feature/mi-nueva-funcionalidad
```

### 6. Abre un Pull Request

1. Ve a GitHub y abre un Pull Request
2. Describe tus cambios claramente
3. Espera el review y los checks de CI/CD

## 📝 Guía de estilo

### Commits

Usamos [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` nueva funcionalidad
- `fix:` corrección de bugs
- `docs:` cambios en documentación
- `style:` formateo, sin cambios de código
- `refactor:` refactorización de código
- `test:` agregar tests
- `chore:` mantenimiento

Ejemplos:
```
feat: agregar soporte para PDFs en inglés
fix: resolver error en carga de embeddings
docs: actualizar README con nuevas instrucciones
```

### Código Python

- Máximo 120 caracteres por línea
- Usar type hints cuando sea posible
- Docstrings en funciones públicas
- Nombres descriptivos de variables

```python
def process_pdf(url: str, chunk_size: int = 512) -> list[str]:
    """
    Procesa un PDF y lo divide en chunks.
    
    Args:
        url: URL del PDF a procesar
        chunk_size: Tamaño de cada chunk en tokens
        
    Returns:
        Lista de chunks de texto
    """
    # ...
```

## 🐛 Reportar Bugs

Abre un [issue](https://github.com/facuvgaa/chun-embedding-to-qdrant/issues) con:

- Descripción clara del problema
- Pasos para reproducir
- Comportamiento esperado vs actual
- Logs relevantes
- Versión de Docker/Python

## 💡 Sugerencias

¿Tienes una idea? Abre un [issue](https://github.com/facuvgaa/chun-embedding-to-qdrant/issues) con el label `enhancement`.

## ✅ Checklist del PR

- [ ] El código pasa los linters (flake8, pylint)
- [ ] Los tests de CI/CD pasan
- [ ] La documentación está actualizada
- [ ] Los commits siguen Conventional Commits
- [ ] Se agregaron tests si es necesario

## 📞 Preguntas

Si tienes dudas, abre un [issue](https://github.com/facuvgaa/chun-embedding-to-qdrant/issues) con el label `question`.

¡Gracias por contribuir! 🚀

