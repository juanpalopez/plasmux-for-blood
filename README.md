# plasmux-for-blood

The documentation of [plasmux](https://github.com/juanpalopez/plasmux) at <https://plasmux.bloodpkgs.org>, made with [blud](https://github.com/ryuzcorp/blud).

It comes from the latest release of plasmux: its guide, split into pages, and a reference from its source. Change those there. Here are the start page, "How it is built" and the look, in `site-src/`, and the options in `blud.toml`.

`.github/workflows/site.yml` builds and publishes it on every push, and once a day for a new release. To build it yourself, with Blood and blud installed:

```sh
git clone https://github.com/juanpalopez/plasmux /tmp/plasmux
python3 build.py /tmp/plasmux /tmp/site
python3 check.py /tmp/site
```

It changes the clone, so use one of its own.
