# Markkdown to HTML compiler

![](https://github.com/sreyonpeuy/ralp_lab/markdown-compiler/workflows/doctests/badge.svg)&nbsp;
![](https://github.com/sreyonpeuy/ralph_lab/markdown-compiler/workflows/flake8/badge.svg)&nbsp;
![](https://github.com/sreyonpeuy/ralph_lab/markdown-compiler/workflows/command_line/badge.svg)&nbsp;

A simple project for converting markdown files to HTML.

Basic usage:
```
$ markdown-compiler example/README.md
```

<img src='examples/example.png' width=300px>

Fancy CSS formatting can be included with the flag `--add_css`:
```
$ markdown-compiler example/README.md --add_css
```

<img src='examples/example-css.png' width=300px>
