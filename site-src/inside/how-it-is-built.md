---
title: How it is built
description: The parts of plasmux that are useful to read when you write a terminal program in Blood.
order: 50
group: Inside plasmux
edit: false
---

plasmux is one program with three roles. A server owns the shells and their screens, a client draws them in your terminal, and a small holder keeps the programs running if the server crashes.

## A terminal emulator from a package

Every pane is a `vt.Terminal` from the `vt` package that comes with Blood. The server feeds it what the program printed, then drains the events that came out of it:

```blood
let term = vt.Terminal.new(rows, cols)

s.panes[i].term.feed(s.scratch.view_of())
s.panes[i].term.drain_events(mut s.events)
```

When a pane has been quiet for a while, the server compresses its old history a few pages at a time, to keep the wait for other panes short. See [server.blood](../server.blood).

## Logic that cannot touch the system

A Blood function lists the services it uses after `needs`. The files for layout, the wire protocol, key bindings, agent states, copy mode and drawing list none, so their tests need no terminal, no socket and no files:

```blood
test "a split leaves one column for the line" {
    let l = Layout.single(1)
    assert l.split(1, .Row, 2)
    let p = l.place(AREA)
    assert p.dividers.len() == 1
    assert p.dividers[0].rect.x == 40
}
```

That is shortened from [layout_tests.blood](../layout_tests.blood). The code is in [layout.blood](../layout.blood).

## Passing an open terminal on

The holder has a copy of every open terminal. If the server crashes, it starts a new one and hands the terminals back. See [handoff.blood](../handoff.blood) and [hold.blood](../hold.blood).

## Tests in a real terminal

Two Python scripts run the built program in a pseudo-terminal. [drive.py](../e2e/drive.py) uses it as a person and as a script would. [fuzz.py](../e2e/fuzz.py) sends broken escape sequences, random keys and damaged frames, and fails if the server or the holder crashes. They need only Python's standard library.

```sh
git clone https://github.com/juanpalopez/plasmux
cd plasmux
blood pkg fetch
blood test
mkdir -p out
blood build -o out/plasmux --release --opt z
python3 e2e/drive.py out/plasmux
python3 e2e/fuzz.py out/plasmux
```

`package.blood` says which version of Blood it needs. The build also needs Clang 16 or newer.
