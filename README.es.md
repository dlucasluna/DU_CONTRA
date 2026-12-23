[Português](README.md)　/　[English](README.en.md)　/　[Español](README.es.md)

# DU_CONTRA

**Si algo falla, te lo digo sin rodeos.**

Usa el agente para obtener una segunda opinión independiente. La skill original sigue disponible más abajo.

## Agente · DU_CONTRA

| Agente | |
|---|---|
| **DU_CONTRA** · `review` | Empieza por el defecto de mayor impacto. |
| **SEM PIEDADE** · `deep` | Investiga también causas, casos límite, integraciones y detalles mínimos. |
| **FISCAL** · `fiscal` | Compara con el informe anterior y señala bloqueos, dudas y regresiones. |

### Instala un perfil nativo

```sh
git clone https://github.com/dlucasluna/DU_CONTRA.git
cd DU_CONTRA
```

Elige una línea de instalación. Ejecuta los comandos desde la carpeta clonada. En Windows cambia `python3` por `python` o `py -3`.

```sh
python3 du_contra.py install codex es
python3 du_contra.py install claude es
python3 du_contra.py install gemini es
```

Reinicia la aplicación y pide que delegue la revisión al agente `du-contra`. Los perfiles son de solo lectura. Comprueba la compatibilidad con subagentes personalizados si no aparece. El instalador conserva los perfiles existentes. Antes de actualizar, mueve el perfil anterior fuera de la carpeta de agentes.

[Codex](agents/es/codex/du-contra.toml) · [Claude Code](agents/es/claude/du-contra.md) · [Gemini CLI](agents/es/gemini/du-contra.md)

### Auditorías con memoria mediante Codex CLI

Requiere Python 3.9+ y Codex CLI actualizado con sesión iniciada. El comando `run` es independiente de los perfiles nativos. Sustituye la ruta y el archivo por los tuyos.

```sh
python3 du_contra.py run ../project "Comprueba si la media de dos números es correcta." --lang es --mode deep --include calc.py
python3 du_contra.py run ../project "Revisa otra vez los requisitos y busca regresiones." --lang es --mode fiscal --include calc.py --watch 60
```

El monitor revisa al inicio y cada vez que cambia el contenido seleccionado. Detén el proceso con Ctrl+C. Cada ejecución puede consumir cuota. No hay servicio en segundo plano ni aprobación automática.

El modo predeterminado solicita solo lectura. Con `--include`, el texto elegido se envía al modelo. Repite la opción para archivos UTF-8 de hasta 120.000 bytes en total. Sin ella, el CLI puede inspeccionar el proyecto dentro de sus permisos. Usa solo material autorizado y retira secretos. Los informes se guardan en `~/.du-contra/history/` por ruta de proyecto. La siguiente ejecución recibe hasta 16.000 caracteres del último informe. Usa `--no-memory` para evitar la lectura y escritura de estos informes.

Usa `--fix` solo en proyectos de confianza. Permite escribir en el espacio de trabajo, excluye `--watch` y `--include` y requiere revisar los cambios. Los entornos restringidos pueden bloquear comandos.

```sh
python3 du_contra.py run ../project "Corrige solo la fórmula de la media y comprueba los resultados." --lang es --fix
```

Guías oficiales · [Codex](https://developers.openai.com/codex/subagents/) · [Claude Code](https://code.claude.com/docs/en/sub-agents) · [Gemini CLI](https://geminicli.com/docs/core/subagents/)

## Skill y versión portátil

**¿Tu proyecto está listo? Que aguante una segunda opinión.**

DU_CONTRA es una herramienta de revisión que busca exclusivamente los puntos negativos. Compara el encargo con la entrega, localiza los fallos y explica cómo corregirlos y comprobar el resultado. Sirve para código, animación, interfaces, planes y trabajos de personas o de IA. El sarcasmo viene incluido. Las críticas requieren pruebas.

> “Pediste exportar sin conexión y el único botón llama a un servidor. ¿Qué demonios tiene eso de modo sin conexión? Genera el archivo en el dispositivo. Desconecta la red, crea un registro nuevo y comprueba que aparezca en la exportación.”

## Elige un formato

[**Descargar ZIP de la skill en español**](https://github.com/dlucasluna/DU_CONTRA/raw/refs/heads/main/downloads/du-contra-es.zip)　·　[**Texto para copiar**](downloads/du-contra-es.md)　·　[SKILL.md](skills/es/du-contra/SKILL.md)

## Instalación en las aplicaciones

### Claude

Si tu cuenta permite añadir skills, abre **Personalizar → Skills → + → Crear skill**. Sube el ZIP en español y activa DU_CONTRA. Usa el ZIP del idioma, no el del repositorio completo. Si no tienes esa opción, pega las instrucciones en el chat.

### Gemini

En [Gemini](https://gemini.google.com/), abre **Gems → Nuevo Gem**. Ponle el nombre DU_CONTRA, pega el contenido íntegro de **Texto para copiar** en las instrucciones y guarda los cambios. Abre el Gem y comparte el trabajo.

### ChatGPT

Abre **Texto para copiar** y pega el contenido completo al inicio de una conversación. Para reutilizarlo, guárdalo en las instrucciones de un proyecto si tienes esa opción. Adjunta el trabajo y explica el objetivo original.

## Codex · Claude Code · Gemini CLI

La instalación local usa Git y Python 3.9 o posterior. El instalador solo copia la skill elegida. No pide claves ni paquetes adicionales y evita sobrescribir una carpeta existente.

```sh
git clone https://github.com/dlucasluna/DU_CONTRA.git
cd DU_CONTRA
```

Ejecuta **solo la línea de tu aplicación**. En Windows, sustituye `python3` por `py -3` o `python`. Elige un idioma por aplicación.

```sh
python3 install.py codex es
python3 install.py claude es
python3 install.py gemini es
```

**Sin Python** — Extrae el ZIP del idioma y coloca la carpeta `du-contra` en la ruta correspondiente. `~` representa tu carpeta personal. El archivo `SKILL.md` debe estar directamente dentro de `du-contra`.

| CLI | Carpeta personal | Activación o verificación |
|---|---|---|
| Codex | `~/.agents/skills/du-contra/` | `$du-contra` |
| Claude Code | `~/.claude/skills/du-contra/` | `/du-contra` |
| Gemini CLI | `~/.gemini/skills/du-contra/` | `/skills list` |

Reinicia la aplicación. En Codex o Claude Code, usa el comando de la última columna seguido de la petición. En Gemini CLI, comprueba la lista y pide una revisión con DU_CONTRA. Gemini CLI puede detectar la instalación de Codex. Evita duplicarla si ya aparece. Para cambiar el idioma, actualizar o desinstalar, mueve primero solo la carpeta de esta skill fuera del directorio de skills. Instala después la versión que quieras, si procede.

## Prueba de un minuto

> DU_CONTRA, el límite era de 20 horas. El plan asigna 8 horas a investigación, 9 a ejecución y 6 a revisión. El proveedor dice que encaja. ¿Qué falla y cómo compruebo la corrección?

La revisión debe detectar **23 horas, 3 por encima del límite**. El nombre del proyecto no da acceso a conversaciones privadas. Comparte solo material autorizado y sin credenciales. La instalación se probó en carpetas temporales. Las respuestas pueden variar según el modelo y la plataforma.

## Generar los paquetes y ejecutar las pruebas

```sh
python3 package_skill.py
python3 -m unittest discover -s tests -v
```

### Documentación oficial

[Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills) · [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [Gemini Gems](https://support.google.com/gemini/answer/15146780)

---
**DU_CONTRA** · [Lucas Luna](https://github.com/dlucasluna)
