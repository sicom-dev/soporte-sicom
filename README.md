# Soporte Sicom

**Soporte Sicom** es el escritorio remoto que Grupo Sicom usa para dar soporte a sus clientes.
Es una versión de [RustDesk](https://github.com/rustdesk/rustdesk) 1.5.5 con la marca de Grupo
Sicom, que solo se conecta a nuestro servidor (`soporte.sicom.me`) y que no llama a los servidores
de sus autores. Se publica bajo la misma licencia, **AGPL-3.0** (fichero [`LICENCE`](LICENCE)).

Este repositorio es el **código fuente completo y exacto** de lo que se compila: la historia de
RustDesk hasta la 1.5.5 y, encima, nuestros cambios (`git log`, los commits que empiezan por
«Soporte Sicom»). El proyecto original y sus avisos de copyright se mantienen
([`README-RUSTDESK.md`](README-RUSTDESK.md)). Ni RustDesk ni sus autores están detrás de esta versión.

## Qué cambia respecto a RustDesk

- Nombre, iconos y colores de Soporte Sicom.
- Servidor y clave fijos; no se pueden cambiar desde el programa ni por el nombre del `.exe`.
- La configuración (`custom.txt`) va **dentro** del programa, firmada con nuestra clave
  (`soporte-sicom/config/`); se ignora cualquier otra.
- No llama a los servidores de RustDesk (comprobación de versión, API) y nunca abre una sesión sin cifrar.
- Dos variantes: **clientes** (solo se deja controlar, se acepta con un clic) y **técnicos**.

## Cómo se compila

Solo en GitHub Actions, sin firma de código: **Actions → Soporte Sicom → Run workflow**, eligiendo la
variante. Genera Windows (`.exe` y `.msi`), macOS (`.dmg`, Apple Silicon e Intel), Linux (`.deb` y `.rpm`)
y Android (`.apk`), como artefactos de la ejecución. El workflow es `.github/workflows/soporte-sicom.yml`
(llama a `flutter-build.yml`, el de RustDesk recortado). Como no van firmados, Windows y macOS
enseñan un aviso al abrirlos la primera vez.

## Licencia

AGPL-3.0, como RustDesk. Quien reciba el programa puede pedir y obtener este código fuente. Los cambios
de Grupo Sicom están en los commits de este repositorio.

---

*English:* "Soporte Sicom" is a branded build of RustDesk 1.5.5 for Grupo Sicom's own support server.
This repository is the exact source of the binaries (AGPL-3.0). See `README-RUSTDESK.md` for the original project.
