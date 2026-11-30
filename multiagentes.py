import asyncio
import subprocess
import sys
from pathlib import Path
from mcp import Client
from mcp.types import TextContent
from mcp_requisitos import mcp
from ollama import chat

MODELO = "qwen2.5-coder:3b"
EVID = Path("evidencias")
EVID.mkdir(exist_ok=True)


# --- Paso 10: lectura del requisito por MCP ---
async def leer_requisito():
    async with Client(mcp) as cliente:
        resultado = await cliente.call_tool(
            "requisito_prioridad", {}
        )
        if resultado.is_error:
            raise RuntimeError("Falló la herramienta MCP")
        return "\n".join(
            x.text for x in resultado.content
            if isinstance(x, TextContent)
        )


# --- Paso 11: llamada al modelo con roles separados ---
def consultar(rol, instruccion, datos):
    respuesta = chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": instruccion},
            {"role": "user", "content": datos},
        ],
    )
    return respuesta.message.content or ""


# --- Paso 12: fase Planificador -> Implementador ---
async def proponer():
    req = await leer_requisito()
    base = Path("tareas.py").read_text(encoding="utf-8")
    plan = consultar(
        "planificador",
        "Eres planificador. NO escribas código Python. "
        "Responde solo en texto con estas secciones: "
        "1) Contrato de API: firma de cada función, incluyendo "
        "el parámetro prioridad en agregar. "
        "2) Prioridades permitidas y valor por defecto. "
        "3) Validaciones y errores (ValueError). "
        "4) Criterios de aceptación numerados. "
        "5) Pruebas a crear con unittest, solo descritas. "
        "No inventes requisitos.",
        "REQUISITO MCP:\n" + req + "\nCÓDIGO:\n" + base,
    )
    (EVID / "01_plan.md").write_text(plan, encoding="utf-8")
    propuesta = consultar(
        "implementador",
        "Eres implementador. Propón tareas.py y tests completos. "
        "Conserva API antigua; no uses paquetes externos.",
        "REQUISITO:\n" + req + "\nPLAN:\n" + plan
        + "\nCÓDIGO ACTUAL:\n" + base,
    )
    (EVID / "02_propuesta.md").write_text(
        propuesta, encoding="utf-8"
    )
    print("Revise 01_plan.md y 02_propuesta.md.")


# --- Paso 13: fase Revisor y punto de entrada ---
async def revisar():
    req = await leer_requisito()
    pruebas = subprocess.run(
        [sys.executable, "-m", "unittest", "discover",
         "-s", "tests", "-v"],
        capture_output=True, text=True, timeout=30,
    )
    evidencia = ("REQUISITO:\n" + req
        + "\nCÓDIGO:\n" + Path("tareas.py").read_text(encoding="utf-8")
        + "\nTESTS:\n" + Path("tests/test_tareas.py").read_text(encoding="utf-8")
        + "\nRESULTADO:\n" + pruebas.stdout + pruebas.stderr)
    informe = consultar(
        "revisor",
        "Evalúa requisito, seguridad y pruebas. Señala faltantes; "
        "no afirmes que todo pasa si no hay evidencia.",
        evidencia,
    )
    (EVID / "03_revision.md").write_text(
        informe, encoding="utf-8"
    )
    print("Exit code pruebas:", pruebas.returncode)
    print("Revise evidencias/03_revision.md")


if __name__ == "__main__":
    modo = input("Modo (proponer/revisar): ").strip()
    asyncio.run(revisar() if modo == "revisar" else proponer())