# LTspice with an AI agent (optional)

Nothing in this course needs this page.

LTspice 26 comes with an **MCP server**. MCP is a standard way to give an AI agent tools. With it, an agent such as Claude Code can open a schematic, change it, run it and read the results.

## Connect it

The server is a file in the LTspice folder, `ltspice-mcp-bridge.exe`. Any client that starts MCP servers as a local command can use it. For Claude Code:

```text
claude mcp add ltspice -- "C:\Program Files\ADI\LTspice\ltspice-mcp-bridge.exe"
```

If LTspice is open, the agent works in your window and you can watch. If not, it starts a hidden copy.

## Try it

- *Open `1-core/02-rlc-and-damping/rlc-step.asc`, run it, and explain the overshoot.*
- *Open `1-core/07-loop-gain-and-stability/bug.asc`. Do not change anything. What is wrong with it?*
- *Change C1 so that the corner frequency becomes 5 kHz, run it, and show me the measured value.*

## Rules that work

1. **Give it a number to check.** "Overshoot below 5%" can be verified. "Make it better" cannot.
2. **Predict first yourself.** An agent is as confident when it is wrong as when it is right. Your hand calculation is the only independent opinion in the room.
3. **Make it re-check everything.** Let it run `python scripts/run.py <lesson>` after each change, not only the simulation it was working on.
4. **Look at the schematic.** Wires can end one grid step before a pin. The netlist tells the truth: a node called `NC_01` is not connected.

This repository was made with the help of an AI agent, using these rules.
