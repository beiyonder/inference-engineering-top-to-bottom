# Website source

GitHub Pages builds this directory with Jekyll. The build output is deployed at [the public site](https://beiyonder.github.io/inference-engineering-top-to-bottom/). The workflow does not copy `labs/`, `scenarios/`, or `docs/` into the site artifact.

- `index.html`: landing page and collection indexes.
- `_layouts/`: shared page chrome.
- `_questions/`: question pages. Add `title`, `summary`, `phase`, `status`, and `order` in front matter. The home page lists them automatically.
- `_experiments/` and `_concepts/`: future published reports and explainers. Add a page when there is content to publish; the home page lists collection entries automatically.
- `assets/`: stylesheet and favicon.

Link from a site report to its reviewed protocol, manifest, data, and analysis in `labs/` on GitHub. Keep one canonical run record there; the site page explains and navigates it. Use `relative_url` for links inside the website so project Pages paths work. The site excludes this README and working data files.
