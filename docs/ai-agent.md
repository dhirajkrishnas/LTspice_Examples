# LTspice with an AI agent (optional)

Nothing in this course needs this page.

LTspice 26.1 and later come with an **MCP server**. MCP is a standard way to give an AI agent tools. With it, an agent such as Claude Code can open a schematic, change it, run it and read the results.

## Connect it

In LTspice, choose **Tools** → **Configure Third-Party AI Assistants**. It sets up GitHub Copilot, Claude Code, Claude Desktop and Cursor.

For any other client, use `ltspice-mcp-bridge.exe` as a local command. It is in the same folder as `LTspice.exe`. By hand, for Claude Code:

```text
claude mcp add ltspice -- "C:\Program Files\ADI\LTspice\ltspice-mcp-bridge.exe"
```

If you installed LTspice only for yourself, the folder is `C:\Users\<your name>\AppData\Local\Programs\ADI\LTspice`. Restart the agent afterwards.

If LTspice is open, the agent works in your window and you can watch. If not, it starts a hidden copy. LTspice itself stays on your computer, but most agents send what they read to their provider. Do not connect one to a design that you may not share.

## Try it

- *Open `1-core/02-rlc-and-damping/rlc-step.asc`, run it, and explain the overshoot.*
- *Open `1-core/07-loop-gain-and-stability/bug.asc`. Do not change anything. What is wrong with it?*
- *Open `1-core/00-first-circuit/rc-sweep.asc`. Change C1 so that the corner frequency becomes 5 kHz, run it, and show me the measured value.*

## Rules that work

1. **Give it a number to check.** "Overshoot below 5%" can be verified. "Make it better" cannot.
2. **Predict first yourself.** An agent is as confident when it is wrong as when it is right. Your hand calculation is the only independent opinion in the room.
3. **Make it re-check everything.** Let it run `python scripts/run.py <lesson>` after each change, not only the simulation it was working on.
4. **Look at the schematic.** Wires can end one grid step before a pin. The netlist tells the truth: a node called `NC_01` is not connected.

This repository was made with the help of an AI agent, using these rules.
