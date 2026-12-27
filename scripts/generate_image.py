"""Gera a imagem de um post de impressao 3D usando a API de imagens da OpenAI.

Uso tipico (sorteia uma cena, evitando repetir a do post anterior):

    python3 scripts/generate_image.py --random-scene \
        --out assets/posts/3d-printing-2026-12-27.png --quality high
"""
import argparse
import base64
import os
import random
import sys
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scenes import SCENES, SCENES_BY_KEY, build_prompt  # noqa: E402

API_URL = "https://api.openai.com/v1/images/generations"
MODEL = os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-2.6-sunburst")
LAST_SCENE_FILE = Path(__file__).resolve().parent.parent / "assets" / "posts" / ".last_scene"


def read_last_scene() -> str | None:
    try:
        return LAST_SCENE_FILE.read_text(encoding="utf-8").strip() or None
    except FileNotFoundError:
        return None


def write_last_scene(key: str) -> None:
    LAST_SCENE_FILE.parent.mkdir(parents=True, exist_ok=True)
    LAST_SCENE_FILE.write_text(key + "\n", encoding="utf-8")


def pick_scene(explicit: str | None) -> dict:
    if explicit:
        if explicit not in SCENES_BY_KEY:
            raise SystemExit(
                f"ERRO: cena '{explicit}' desconhecida. Disponiveis: "
                + ", ".join(SCENES_BY_KEY)
            )
        return SCENES_BY_KEY[explicit]

    last = read_last_scene()
    pool = [s for s in SCENES if s["key"] != last] or list(SCENES)
    if last:
        print(f"Cena do post anterior (evitada): {last}")
    return random.choice(pool)


def generate(scene: dict, out_path: Path, quality: str, size: str) -> None:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise SystemExit("ERRO: OPENAI_API_KEY nao definida no ambiente.")

    prompt = build_prompt(scene)
    print(f"Modelo: {MODEL} | qualidade: {quality} | tamanho: {size}")
    resp = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": MODEL,
            "prompt": prompt,
            "size": size,
            "quality": quality,
            "n": 1,
        },
        timeout=600,
    )
    if resp.status_code != 200:
        raise SystemExit(f"ERRO da API de imagens ({resp.status_code}): {resp.text[:1000]}")

    payload = resp.json()["data"][0]
    if payload.get("b64_json"):
        raw = base64.b64decode(payload["b64_json"])
    elif payload.get("url"):
        raw = requests.get(payload["url"], timeout=300).content
    else:
        raise SystemExit(f"ERRO: resposta sem imagem: {payload}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(raw)
    print(f"Imagem salva: {out_path} ({len(raw) / 1024:.0f} KB)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera a imagem de um post de impressao 3D.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--random-scene", action="store_true",
                       help="Sorteia uma cena, evitando a do post anterior.")
    group.add_argument("--scene", help="Usa uma cena especifica (chave em scripts/scenes.py).")
    parser.add_argument("--out", required=True, help="Caminho do PNG de saida.")
    parser.add_argument("--quality", default="high", choices=["low", "medium", "high"],
                        help="Qualidade da geracao (use sempre 'high' para publicar).")
    parser.add_argument("--size", default="1024x1024", help="Tamanho da imagem (padrao 1024x1024).")
    parser.add_argument("--list-scenes", action="store_true", help="Lista as cenas e sai.")
    args = parser.parse_args()

    if args.list_scenes:
        for s in SCENES:
            print(f"{s['key']:26} {s['label']}")
        return

    scene = pick_scene(None if args.random_scene else args.scene)
    print(f"Cena sorteada: {scene['label']} ({scene['key']})")

    generate(scene, Path(args.out), args.quality, args.size)
    write_last_scene(scene["key"])
    print(f"Trava de nao-repeticao atualizada: {LAST_SCENE_FILE}")


if __name__ == "__main__":
    main()
