#!/usr/bin/env python3
"""Fija el número de versión propio de una compilación de «Soporte Sicom» (sesión 8).

Uso:
  python3 -I fijar-version.py --arbol DIR --compilacion N [--desfase-codigo 100]
                              [--version-esperada X.Y.Z.N] [--salida-github-env FICHERO]

DIR es el árbol de RustDesk con los parches ya aplicados (en el workflow, la raíz del repositorio) y
N es el número de ejecución del workflow (`github.run_number`), que sube con cada compilación.

Con la versión base de Cargo.toml (p. ej. 1.5.5) saca:
  versión completa  = <base>.<N>             (1.5.5.12)   deb, rpm, MSI, nombre de los ficheros y versionName de Android
  número de código  = <desfase> + N          (112)        build number de pubspec.yaml: versionCode de Android,
                                                          cuarto número del .exe de Windows y CFBundleVersion de macOS
y lo escribe en:
  - flutter/pubspec.yaml: `version: <base>+<código>`.
  - res/rpm*.spec: `Version:` (los .rpm de Linux).
  - soporte-sicom/version-compilacion.txt: lo lee build.py (parche 0009) para el .deb y los nombres.
El Cargo.toml y el Cargo.lock NO se tocan (la versión que habla el programa por la red sigue siendo la
base; así no se cambia el protocolo ni se rompe `cargo --locked`).

El desfase por defecto es 100 porque la versión 1.5.5 original ya llevaba +73 y un versionCode de Android no
puede bajar. `--version-esperada` comprueba que coincide con la que el workflow ya usa en los nombres de
fichero. Con `--salida-github-env` añade SICOM_VERSION (la lee el build.gradle de Android).
Para con un error si algo no es como se espera: no deja una compilación a medias.
"""
import argparse
import os
import re
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--arbol', required=True, help='raíz del árbol de RustDesk ya parcheado')
    ap.add_argument('--compilacion', required=True, type=int, help='número de compilación (github.run_number)')
    ap.add_argument('--desfase-codigo', type=int, default=100)
    ap.add_argument('--version-esperada', default='')
    ap.add_argument('--salida-github-env', default='', help='fichero GITHUB_ENV donde añadir SICOM_VERSION')
    a = ap.parse_args()

    if a.compilacion < 1 or a.compilacion > 60000:
        sys.exit('número de compilación fuera de rango (1-60000)')
    raiz = a.arbol

    def ruta(r):
        return os.path.join(raiz, r)

    def leer(r):
        with open(ruta(r), encoding='utf-8') as f:
            return f.read()

    def escribir(r, texto):
        with open(ruta(r), 'w', encoding='utf-8') as f:
            f.write(texto)

    cargo = leer('Cargo.toml')
    m = re.search(r'^version\s*=\s*"(\d+\.\d+\.\d+)"[ \t]*$', cargo, re.M)
    if not m:
        sys.exit('Cargo.toml: no encuentro version = "X.Y.Z"')
    base = m.group(1)
    completa = f'{base}.{a.compilacion}'
    codigo = a.desfase_codigo + a.compilacion
    if a.version_esperada and a.version_esperada != completa:
        sys.exit(f'la versión del workflow ({a.version_esperada}) no es la calculada ({completa})')

    # pubspec.yaml: «version: 1.5.5+73» -> «version: 1.5.5+112»
    pub = leer('flutter/pubspec.yaml')
    pub2, n = re.subn(r'^version:\s*' + re.escape(base) + r'\+\d+[ \t]*$', f'version: {base}+{codigo}', pub, flags=re.M)
    if n != 1:
        sys.exit(f'flutter/pubspec.yaml: esperaba una línea «version: {base}+N» y hay {n}')
    escribir('flutter/pubspec.yaml', pub2)

    # Los .spec de rpm que usan la versión de Cargo.toml (rpm-suse.spec es de otra época y no se compila)
    for spec in ('res/rpm-flutter.spec', 'res/rpm-flutter-suse.spec', 'res/rpm.spec'):
        s = leer(spec)
        s2, n = re.subn(r'^(Version:\s+)' + re.escape(base) + r'[ \t]*$', r'\g<1>' + completa, s, flags=re.M)
        if n != 1:
            sys.exit(f'{spec}: esperaba «Version: {base}» y hay {n}')
        escribir(spec, s2)

    os.makedirs(ruta('soporte-sicom'), exist_ok=True)
    escribir('soporte-sicom/version-compilacion.txt', completa + '\n')

    if a.salida_github_env:
        with open(a.salida_github_env, 'a', encoding='utf-8') as f:
            f.write(f'SICOM_VERSION={completa}\n')

    print(f'versión {completa} (código {codigo}, base {base})')


if __name__ == '__main__':
    main()
