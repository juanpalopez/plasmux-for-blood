# plasmux

plasmux is a terminal multiplexer for coding agents, written in [Blood](https://blood-lang.org). It keeps shells and agents running side by side, and shows which agent needs you.

![plasmux with four agents in a sidebar. The one called release is blocked and asks for permission to push.](docs/plasmux.png)

plasmux 0.1.0 with OpenCode. The replies are scripted for the demo.

> [!WARNING]
> plasmux is young and has had little use outside its own tests. Blood itself is pre-alpha. Expect rough edges.

## Install

On Linux (x86-64 or arm64) or macOS 15+ with Apple silicon:

```sh
curl -fsSL https://juanpalopez.github.io/plasmux/install.sh | sh
```

It puts `plasmux` in `~/.local/bin`, after checking the download's SHA-256. Then follow the [quick start](docs/quick-start.md).

## Find your way

- **Use it:** [keys](docs/keys.md), [agents](docs/agents.md), [commands for scripts](docs/commands.md) and [settings](docs/settings.md).
- **Read the code:** [how it is built](docs/how-it-is-built.md), and below it every public type and function, made from the source.
- **Compare it:** the [benchmarks](https://github.com/juanpalopez/plasmux/blob/main/bench/RESULTS.md) include what plasmux loses.

These pages describe the latest release.
