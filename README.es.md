[Português](README.md)　/　[English](README.en.md)　/　[Español](README.es.md)

# DU_CONTRA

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
