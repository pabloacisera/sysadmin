#!/usr/bin/env python3
"""
Validador de coherencia del repositorio (ESTRUCTURA.md y AGENTS.md).

Usa únicamente la librería estándar de Python 3 (sin dependencias externas).
Se ejecuta igual en local (manual o hook .githooks/pre-push) y en GitHub Actions.

Por defecto revisa los archivos trackeados/indexados en git (`git ls-files`),
de modo que borradores locales sueltos sin `git add` no bloqueen un push limpio
y el resultado local coincida con el de GitHub Actions.

Uso:
    python3 scripts/validar_repo.py
    python3 scripts/validar_repo.py --base <sha_base>   # exige plantilla RB/SOP a los RB/SOP nuevos
    python3 scripts/validar_repo.py --include-untracked # incluye archivos sin trackear (no ignorados)
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

errors: list[str] = []
warnings: list[str] = []
stats = {"md_files": 0, "links_checked": 0}


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def run_git(args: list[str]) -> str:
    res = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if res.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} falló: {res.stderr.strip()}")
    return res.stdout


def get_tracked_files(include_untracked: bool = False) -> list[Path]:
    cmd = ["ls-files", "-z"]
    if include_untracked:
        cmd = ["ls-files", "-co", "--exclude-standard", "-z"]
    out = run_git(cmd)
    paths = []
    for rel in out.split("\0"):
        if not rel:
            continue
        p = ROOT / rel
        if p.is_file():
            paths.append(p)
    return sorted(set(paths))


def strip_fences_and_inline_code(text: str) -> list[str]:
    """Devuelve líneas fuera de bloques ``` / ~~~ y sin spans de código inline."""
    out = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            ch = s[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
                fence_char = ""
            out.append("")
            continue
        if in_fence:
            out.append("")
            continue
        clean = re.sub(r"``.*?``|`[^`]+`", "", line)
        out.append(clean)
    return out


def github_slug(heading: str) -> str:
    t = heading.strip().lower()
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)  # [texto](url) -> texto
    t = re.sub(r"<[^>]+>", "", t)
    for ch in ("`", "*", "~"):
        t = t.replace(ch, "")
    out = []
    for ch in t:
        cat = unicodedata.category(ch)
        if ch in ("-", "_", " ") or cat.startswith("L") or cat.startswith("N"):
            out.append(ch)
    return "".join(out).replace(" ", "-")


_anchors_cache: dict[Path, set[str]] = {}


def get_anchors(md_path: Path) -> set[str]:
    key = md_path.resolve()
    if key in _anchors_cache:
        return _anchors_cache[key]
    anchors: set[str] = set()
    try:
        text = md_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        _anchors_cache[key] = anchors
        return anchors

    in_fence = False
    fence_char = ""
    counts: dict[str, int] = {}
    for line in text.splitlines():
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            ch = s[0]
            if not in_fence:
                in_fence = True
                fence_char = ch
            elif ch == fence_char:
                in_fence = False
                fence_char = ""
            continue
        if in_fence:
            continue
        m = re.match(r"^#{1,6}\s+(.+?)\s*#*$", line)
        if m:
            base = github_slug(m.group(1))
            if base in counts:
                counts[base] += 1
                anchors.add(f"{base}-{counts[base]}")
            else:
                counts[base] = 0
                anchors.add(base)
        for am in re.finditer(r"<a\s+(?:id|name)=[\"']([^\"']+)[\"']", line):
            anchors.add(am.group(1))
    _anchors_cache[key] = anchors
    return anchors


LINK_RE = re.compile(
    r"(?<!!)\[([^\]]*)\]\(([^)]+)\)"          # enlaces markdown
    r"|!\[([^\]]*)\]\(([^)]+)\)"              # imágenes markdown
    r"|(src|href)=[\"']([^\"']+)[\"']"        # html src/href
)


def extract_target(raw: str) -> tuple[str, str | None]:
    """Devuelve (ruta, ancla_o_None) desde un destino crudo de enlace."""
    t = raw.strip()
    if t.startswith("<"):
        end = t.find(">")
        t = t[1:end] if end != -1 else t[1:]
    else:
        t = t.split()[0] if t.split() else ""
    if t.startswith("#"):
        return "", unquote(t[1:])
    path_part, sep, anchor = t.partition("#")
    anchor_val = unquote(anchor) if sep else None
    return unquote(path_part), anchor_val


def check_links(md_files: list[Path]) -> None:
    rel_md = {p.relative_to(ROOT).as_posix() for p in md_files}
    root_resolved = ROOT.resolve()

    for p in md_files:
        rel = p.relative_to(ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        clean_lines = strip_fences_and_inline_code(text)

        for i, line in enumerate(clean_lines, 1):
            for m in LINK_RE.finditer(line):
                raw = m.group(2) or m.group(4) or m.group(6) or ""
                if not raw:
                    continue
                raw_stripped = raw.strip()
                if raw_stripped.startswith(("http://", "https://", "mailto:", "tel:", "//")):
                    continue
                stats["links_checked"] += 1
                path_part, anchor = extract_target(raw_stripped)
                dest = p.resolve() if not path_part else (p.parent / path_part).resolve()

                # No permitir enlaces que escapen de la raíz del repo
                if dest != root_resolved and root_resolved not in dest.parents:
                    err(f"{rel}:{i} enlace sale de la raíz del repositorio: {raw_stripped}")
                    continue
                if not dest.exists():
                    err(f"{rel}:{i} enlace/imagen roto (no existe el destino): {raw_stripped}")
                    continue
                if anchor and dest.suffix.lower() == ".md":
                    ancs = get_anchors(dest)
                    if anchor not in ancs and anchor.lower() not in ancs:
                        dest_rel = dest.relative_to(ROOT).as_posix()
                        err(f"{rel}:{i} ancla #{anchor} inexistente en {dest_rel}")

        # Rutas internas de repo mencionadas entre backticks (prosa o tablas)
        for i, raw_line in enumerate(text.splitlines(), 1):
            for bt in re.findall(r"`([^`\n]+)`", raw_line):
                bt_clean = bt.strip()
                if re.match(r"^(?:\./|\.\./)*(?:docs|ops|tools|flow)/[^<>\s*]+\.md$", bt_clean):
                    dest = (p.parent / bt_clean).resolve() if bt_clean.startswith(".") else (ROOT / bt_clean).resolve()
                    if not dest.exists():
                        err(f"{rel}:{i} ruta mencionada entre backticks no existe: `{bt_clean}`")

        # Strings citados en bloques Mermaid con rutas a .md del repo
        in_fence = False
        in_mermaid = False
        for i, raw_line in enumerate(text.splitlines(), 1):
            s = raw_line.lstrip()
            if s.startswith("```") or s.startswith("~~~"):
                if not in_fence:
                    in_fence = True
                    in_mermaid = s.startswith("```mermaid")
                else:
                    in_fence = False
                    in_mermaid = False
                continue
            if in_mermaid:
                for q in re.findall(r'"([^"\n]+)"', raw_line):
                    q0 = q.split("<br")[0].strip()
                    if re.match(r"^(?:docs|ops|tools|flow)/[^<>\s*]+\.md$", q0):
                        if not (ROOT / q0).exists():
                            err(f"{rel}:{i} ruta en nodo Mermaid no existe: {q0}")


KEBAB_FILE_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*(\.[a-z0-9]+)*$")
KEBAB_DIR_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LESSON_RE = re.compile(r"^(\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$")


def check_naming_and_modules(tracked_files: list[Path]) -> None:
    md_files = [p for p in tracked_files if p.suffix.lower() == ".md"]
    md_set = set(md_files)

    # Nombres kebab-case en docs/guides/ y tools/
    for p in tracked_files:
        rel_parts = p.relative_to(ROOT).parts
        if len(rel_parts) >= 2 and (rel_parts[0] == "tools" or (rel_parts[0] == "docs" and rel_parts[1] == "guides")):
            base = rel_parts[1] if rel_parts[0] == "docs" else rel_parts[0]
            if base == "guides" and rel_parts[1] == "guides":
                rel_parent_parts = rel_parts[2:-1]
            elif base == "tools":
                rel_parent_parts = rel_parts[1:-1]
            else:
                rel_parent_parts = ()
            for d in rel_parent_parts:
                if not KEBAB_DIR_RE.match(d):
                    err(f"{p.relative_to(ROOT).as_posix()}: carpeta no kebab-case ('{d}')")
            if not KEBAB_FILE_RE.match(p.name):
                err(f"{p.relative_to(ROOT).as_posix()}: nombre de archivo no kebab-case en minúsculas")

    # Directorios de módulos
    module_dirs: dict[str, list[Path]] = {}
    for p in md_files:
        parts = p.relative_to(ROOT).parts
        if len(parts) >= 2 and parts[0] == "docs" and parts[1].startswith("modulo"):
            mod_name = parts[1]
            if not re.match(r"^modulo\d+$", mod_name):
                err(f"{p.relative_to(ROOT).as_posix()}: nombre de módulo inválido '{mod_name}' (esperado modulo<N> sin tildes)")
            if len(parts) != 3:
                err(f"{p.relative_to(ROOT).as_posix()}: los archivos de módulo van directamente en docs/{mod_name}/")
                continue
            module_dirs.setdefault(mod_name, []).append(p)

    guide_path = ROOT / "guide.md"
    guide_text = guide_path.read_text(encoding="utf-8") if guide_path.exists() else ""

    for mod_name, mod_mds in sorted(module_dirs.items()):
        mod_dir = ROOT / "docs" / mod_name
        lessons = []
        for p in mod_mds:
            if p.name == "README.md":
                continue
            m = LESSON_RE.match(p.name)
            if not m:
                err(f"docs/{mod_name}/{p.name}: lección debe llamarse NN-kebab-case.md (dos dígitos)")
                continue
            lessons.append((int(m.group(1)), m.group(1), p))

        lessons.sort(key=lambda x: x[0])
        nums = [n for n, _, _ in lessons]
        expected_nums = list(range(1, len(lessons) + 1))
        if nums != expected_nums:
            err(f"docs/{mod_name}/: numeración no correlativa desde 01 (encontrada {nums}, esperada {expected_nums})")

        readme = mod_dir / "README.md"
        if readme not in md_set and not readme.exists():
            err(f"docs/{mod_name}/: falta README.md índice del módulo")
            readme_text = ""
        else:
            readme_text = readme.read_text(encoding="utf-8")

        total = len(lessons)
        readme_positions = []
        guide_positions = []

        for idx, (num_int, num_str, p) in enumerate(lessons):
            rel = p.relative_to(ROOT).as_posix()
            t = p.read_text(encoding="utf-8")
            clean = strip_fences_and_inline_code(t)

            # 1) Un único H1
            h1s = [l for l in clean if l.startswith("# ")]
            if len(h1s) != 1:
                err(f"{rel}: debe tener exactamente un H1 (`# ...`), tiene {len(h1s)}")

            # 2) Metadatos con Módulo, Lección y Relacionados
            has_meta = any(re.match(r"^##\s+Metadatos\s*$", l) for l in clean)
            if not has_meta:
                err(f"{rel}: falta bloque `## Metadatos`")
            for field in ("Módulo", "Lección", "Relacionados"):
                if not any(re.match(rf"^\s*[*-]\s+\*\*{re.escape(field)}:\*\*", l) for l in clean):
                    err(f"{rel}: falta `* **{field}:**` en metadatos")

            m_lec = re.search(r"\*\*Lección:\*\*\s*(\d+)\s+de\s+(\d+)", t)
            if not m_lec:
                err(f"{rel}: formato de `Lección` inválido (esperado `NN de MM`)")
            else:
                lec_n, lec_m = int(m_lec.group(1)), int(m_lec.group(2))
                if lec_n != num_int or lec_m != total:
                    err(f"{rel}: `Lección` dice {m_lec.group(1)} de {m_lec.group(2)}, esperado {num_str} de {total:02d}")

            # 3) Barras de navegación arriba y abajo recíprocas con vecinos
            top_bars = [l for l in clean if l.startswith("> **Navegación del módulo:**")]
            bot_bars = [l for l in clean if l.startswith("**Navegación:**")]
            if len(top_bars) != 1 or len(bot_bars) != 1:
                err(f"{rel}: se esperaba 1 barra `> **Navegación del módulo:**` arriba y 1 `**Navegación:**` al pie (halladas {len(top_bars)} y {len(bot_bars)})")
            else:
                prev_fn = lessons[idx - 1][2].name if idx > 0 else None
                next_fn = lessons[idx + 1][2].name if idx < total - 1 else None
                for bar in (top_bars[0], bot_bars[0]):
                    linked = re.findall(r"\]\(\./([^)#]+)", bar)
                    if "README.md" not in linked:
                        err(f"{rel}: barra de navegación sin enlace a `./README.md`")
                    if prev_fn and prev_fn not in linked:
                        err(f"{rel}: barra de navegación no enlaza a la lección anterior `{prev_fn}`")
                    if next_fn and next_fn not in linked:
                        err(f"{rel}: barra de navegación no enlaza a la lección siguiente `{next_fn}`")
                    allowed = {"README.md"} | {x for x in (prev_fn, next_fn) if x}
                    for lnk in linked:
                        if lnk not in allowed:
                            err(f"{rel}: barra de navegación enlaza a `{lnk}` que no es vecino ni README del módulo")

            # 4) Presencia en README.md del módulo y guide.md en orden
            marker_readme = f"](./{p.name})"
            pos_r = readme_text.find(marker_readme)
            if pos_r == -1:
                err(f"docs/{mod_name}/README.md: falta enlace `./{p.name}`")
            else:
                readme_positions.append(pos_r)

            marker_guide = f"./{rel}"
            pos_g = guide_text.find(marker_guide)
            if pos_g == -1:
                err(f"guide.md: falta enlace a `{marker_guide}`")
            else:
                guide_positions.append(pos_g)

        if readme_positions and readme_positions != sorted(readme_positions):
            err(f"docs/{mod_name}/README.md: las lecciones no están listadas en orden numérico")
        if guide_positions and guide_positions != sorted(guide_positions):
            err(f"guide.md: las lecciones de {mod_name} no están listadas en orden numérico")


def parse_op_metadata(md_path: Path) -> tuple[set[Path], set[Path]]:
    """Extrae destinos de Anterior y Siguiente dentro de bloques de Metadatos."""
    ant: set[Path] = set()
    sig: set[Path] = set()
    in_meta = False
    for line in md_path.read_text(encoding="utf-8").splitlines():
        if re.match(r"^##\s+.*Metadatos", line):
            in_meta = True
            continue
        if in_meta and line.startswith("## ") and "Metadatos" not in line:
            break
        if not in_meta:
            continue
        m = re.match(r"^\s*[*-]\s+\*\*(Anterior|Siguiente)(?:\s*\([^)]*\))?\s*:?\*\*\s*:?\s*(.*)", line)
        if m:
            targets = set()
            for lnk in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", m.group(2)):
                if lnk.startswith(("http://", "https://", "mailto:")):
                    continue
                targets.add((md_path.parent / unquote(lnk)).resolve())
            if m.group(1) == "Anterior":
                ant |= targets
            else:
                sig |= targets
    return ant, sig


def check_ops_flows_and_indexes(tracked_files: list[Path]) -> None:
    md_files = [p for p in tracked_files if p.suffix.lower() == ".md"]
    rel_md_set = {p.resolve() for p in md_files}

    # 1) Reciprocidad Anterior/Siguiente en toda la documentación trackeada
    nav = {p.resolve(): parse_op_metadata(p) for p in md_files}
    for p_res, (ant, sig) in nav.items():
        rel_p = p_res.relative_to(ROOT).as_posix()
        for a in sorted(ant):
            if a in nav and p_res not in nav[a][1]:
                err(f"{rel_p}: tiene en `Anterior` a {a.relative_to(ROOT).as_posix()}, pero ese archivo no lo tiene en `Siguiente`")
        for s in sorted(sig):
            if s in nav and p_res not in nav[s][0]:
                err(f"{rel_p}: tiene en `Siguiente` a {s.relative_to(ROOT).as_posix()}, pero ese archivo no lo tiene en `Anterior`")

        # Regla 10: guías y herramientas no tienen Siguiente hacia casos concretos de ops/
        parts = Path(rel_p).parts
        if (parts[0] == "docs" and len(parts) > 1 and parts[1] == "guides") or parts[0] == "tools":
            for s in sorted(sig):
                s_rel = s.relative_to(ROOT).as_posix()
                if s_rel.startswith("ops/"):
                    err(f"{rel_p}: `Siguiente` apunta a caso concreto `{s_rel}` (regla 10: desde guías/tools usar `Relacionados`)")

    # 2) Cobertura de guide.md y flow/README.md
    guide_path = ROOT / "guide.md"
    if not guide_path.exists():
        err("Falta guide.md en la raíz")
        return
    guide_text = guide_path.read_text(encoding="utf-8")

    indexed_roots = ("docs/", "tools/", "flow/", "workshop/", "ops/")
    for p in md_files:
        rel = p.relative_to(ROOT).as_posix()
        if rel in ("guide.md",):
            continue
        if rel.startswith(indexed_roots) and rel != "AGENTS.md":
            if f"./{rel}" not in guide_text and f"({rel}" not in guide_text:
                err(f"guide.md: falta indexar `{rel}` (todo `.md` de contenido trackeado debe estar en guide.md)")

    flow_readme_path = ROOT / "flow" / "README.md"
    flow_readme_text = flow_readme_path.read_text(encoding="utf-8") if flow_readme_path.exists() else ""
    for p in md_files:
        rel_parts = p.relative_to(ROOT).parts
        if len(rel_parts) == 2 and rel_parts[0] == "flow" and p.name != "README.md":
            if f"./{p.name}" not in flow_readme_text and f"({p.name}" not in flow_readme_text:
                err(f"flow/README.md: falta indexar `{p.name}`")


RB_TEMPLATE_KEYWORDS = ("Metadatos", "Disparador", "Verificaciones", "Pasos", "Validaci", "Rollback", "Problemas")
SOP_TEMPLATE_KEYWORDS = ("Metadatos", "Propósito", "Prerrequisitos", "Procedimiento", "Criterios")


def get_new_files_since_base(base: str | None) -> set[str]:
    if not base or set(base) == {"0"}:
        return set()
    try:
        out = run_git(["diff", "--name-only", "--diff-filter=A", f"{base}...HEAD"])
    except RuntimeError:
        try:
            out = run_git(["diff", "--name-only", "--diff-filter=A", base, "HEAD"])
        except RuntimeError as exc:
            warn(f"No se pudo calcular archivos nuevos desde base `{base}` ({exc}); se omite chequeo incremental de plantillas RB/SOP")
            return set()
    return {line.strip() for line in out.splitlines() if line.strip()}


def check_runbooks_and_sops(tracked_files: list[Path], new_rel_files: set[str]) -> None:
    for p in tracked_files:
        rel = p.relative_to(ROOT).as_posix()
        parts = Path(rel).parts
        if len(parts) != 3 or parts[0] != "ops" or p.suffix != ".md":
            continue
        folder = parts[1]
        if folder not in ("runbooks", "sop"):
            continue
        prefix_expected = "RB" if folder == "runbooks" else "SOP"
        m = re.match(rf"^({prefix_expected}-\d+)-.+\.md$", p.name)
        if not m:
            err(f"{rel}: nombre de archivo debe empezar con `{prefix_expected}-NNN-`")
            continue
        expected_id = m.group(1)
        text = p.read_text(encoding="utf-8")
        clean = strip_fences_and_inline_code(text)

        h1 = next((l for l in clean if l.startswith("# ")), "")
        if not re.search(rf"(?<![A-Z0-9-]){re.escape(expected_id)}(?![0-9])", h1):
            err(f"{rel}: el H1 (`{h1}`) no coincide con el ID del archivo (`{expected_id}`)")
        if not any(re.match(r"^##\s+.*Metadatos", l) for l in clean):
            err(f"{rel}: falta bloque de `Metadatos`")

        # Plantilla completa solo en archivos nuevos
        if rel in new_rel_files:
            headings = [re.sub(r"^#{2,3}\s+", "", l) for l in clean if re.match(r"^#{2,3}\s+", l)]
            keywords = RB_TEMPLATE_KEYWORDS if folder == "runbooks" else SOP_TEMPLATE_KEYWORDS
            for kw in keywords:
                norm_kw = kw.lower()
                found = False
                for h in headings:
                    hl = h.lower()
                    if norm_kw in hl or (kw == "Propósito" and "proposito" in hl):
                        found = True
                        break
                if not found:
                    err(f"{rel} (archivo nuevo): falta sección obligatoria de la plantilla que contenga «{kw}»")


SECRETS_PATTERNS = [
    ("clave privada", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP |DSA )?PRIVATE KEY-----")),
    ("token de GitHub", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("token fine-grained de GitHub", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,}\b")),
    ("Access Key ID de AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
]


def looks_like_placeholder(token: str) -> bool:
    # Tokens de ejemplo como "ghp_xxxx..." tienen muy pocos caracteres distintos
    body = re.sub(r"^(gh[pousr]_|github_pat_|AKIA)", "", token)
    return len(set(body)) < 8


def check_format_glossary_and_secrets(tracked_files: list[Path]) -> None:
    text_exts = {".md", ".conf", ".service", ".yml", ".yaml", ".toml", ".txt"}
    text_names = {"Caddyfile", ".xbindkeysrc", ".bashrc"}

    for p in tracked_files:
        rel = p.relative_to(ROOT).as_posix()
        if p.suffix.lower() not in text_exts and p.name not in text_names and not p.name.startswith(".env"):
            continue
        try:
            content = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        # Secretos reales (no bloquear IPs privadas de ejemplo)
        for label, rx in SECRETS_PATTERNS:
            for m in rx.finditer(content):
                if looks_like_placeholder(m.group(0)):
                    continue
                line_no = content.count("\n", 0, m.start()) + 1
                err(f"{rel}:{line_no}: posible {label} real expuesto (regla 8, repo público)")

        if p.suffix.lower() == ".md":
            # Bloques de código balanceados
            fence_count = 0
            for line in content.splitlines():
                s = line.lstrip()
                if s.startswith("```"):
                    fence_count += 1
            if fence_count % 2 != 0:
                err(f"{rel}: cantidad impar de bloques de código ``` (queda un bloque sin cerrar)")

            # Archivos .md no vacíos
            if not content.strip():
                err(f"{rel}: archivo Markdown vacío (0 contenido)")

    # Glosario canónico
    glos_path = ROOT / "docs" / "glosario.md"
    if not glos_path.exists():
        err("Falta el glosario canónico docs/glosario.md")
        return
    glines = glos_path.read_text(encoding="utf-8").splitlines()
    h2_terms = [i for i, l in enumerate(glines) if l.strip() == "## Términos"]
    if len(h2_terms) != 1:
        err(f"docs/glosario.md: debe existir exactamente un `## Términos` (hay {len(h2_terms)})")
    else:
        start = h2_terms[0]
        terms_seen: dict[str, int] = {}
        for idx in range(start + 1, len(glines)):
            l = glines[idx]
            if l.startswith("## "):
                break
            if l.startswith("|"):
                cells = [c.strip() for c in l.strip().strip("|").split("|")]
                if l.count("|") != 5 or len(cells) != 4:
                    err(f"docs/glosario.md:{idx+1}: fila de tabla debe tener exactamente 4 columnas: {l[:80]}")
                    continue
                if set(cells[0]) <= {"-", " "}:
                    continue  # separador |---|---|
                if any(not c for c in cells):
                    err(f"docs/glosario.md:{idx+1}: celda vacía en la tabla del glosario")
                tkey = cells[0].lower()
                if tkey in terms_seen:
                    err(f"docs/glosario.md:{idx+1}: término duplicado '{cells[0]}' (ya definido en línea {terms_seen[tkey]})")
                else:
                    terms_seen[tkey] = idx + 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida enlaces, formato, índices y coherencia del repositorio.")
    parser.add_argument("--base", default=os.environ.get("VALIDAR_BASE"), help="SHA base para exigir plantilla RB/SOP en archivos nuevos")
    parser.add_argument("--include-untracked", action="store_true", help="Incluir también archivos untracked no ignorados por git")
    args = parser.parse_args()

    tracked = get_tracked_files(include_untracked=args.include_untracked)
    md_files = [p for p in tracked if p.suffix.lower() == ".md"]
    stats["md_files"] = len(md_files)

    print(f"🔍 Validando {stats['md_files']} archivos Markdown trackeados...")

    check_links(md_files)
    check_naming_and_modules(tracked)
    check_ops_flows_and_indexes(tracked)
    new_rel = get_new_files_since_base(args.base)
    check_runbooks_and_sops(tracked, new_rel)
    check_format_glossary_and_secrets(tracked)

    for w in warnings:
        print(f"⚠️  ADVERTENCIA: {w}")

    if errors:
        print(f"\n❌ Validación FALLIDA — {len(errors)} problema(s) encontrado(s):\n")
        for e in errors:
            print(f"  - {e}")
        print("\nCorregí los errores y volvé a correr: python3 scripts/validar_repo.py")
        return 1

    print(f"✅ Validación OK — {stats['links_checked']} enlaces locales verificados, 0 errores.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
