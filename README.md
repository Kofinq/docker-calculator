# Calculator App

A tiny Python calculator packaged as a Docker image.

Image on Docker Hub: `kelvindartel/calculator-app:latest`

Usage:

- Run the image (non-interactive, default calculation 2 + 3):

```bash
docker run --rm kelvindartel/calculator-app
```

- Run interactively (prompts for input):

```bash
docker run -it --rm kelvindartel/calculator-app
```

- Pass custom arguments (example: 4 * 5):

```bash
docker run --rm kelvindartel/calculator-app 4 "*" 5
```

Build locally (if you want to rebuild):

```bash
docker build -t calculator-app .
```

Notes:
- Quote the `*` operator in many shells to avoid glob expansion.
- The container defaults to `2 + 3` for non-interactive runs. To change default CMD, edit the `Dockerfile`.
