#!/usr/bin/env bun
/**
 * Display text on CoolLEDX device
 * TypeScript wrapper around the Python display_text.py script
 */

import PythonRunner from "./python-runner";
import colors from "ansi-colors";

async function main(): Promise<void> {
  const args = process.argv.slice(2);

  if (args.length === 0 || args[0] === "--help" || args[0] === "-h") {
    console.log(colors.bold.cyan("Display Text on CoolLEDX Device\n"));
    console.log(colors.bold("Usage:"));
    console.log("  display_text <text> [options]\n");
    console.log(colors.bold("Options:"));
    console.log(
      "  --color <color>              Text color (red, green, blue, yellow, cyan, magenta, white)"
    );
    console.log("  --background <color>         Background color");
    console.log(
      "  --pattern <pattern>          Scroll pattern (left, right, up, down, static)"
    );
    console.log("  --speed <speed>              Animation speed (0-255, default: 200)");
    console.log("  --address <addr>             Device address (AA:BB:CC:DD:EE:FF)");
    console.log("  --font <font>                Font name");
    console.log("  --font-size <size>           Font size");
    console.log("  --help                       Show this help message\n");

    console.log(colors.bold("Examples:"));
    console.log(
      '  display_text "Hello World" --color red --pattern left --speed 128'
    );
    console.log('  display_text "Test" --color blue --pattern static\n');

    process.exit(args.length === 0 ? 1 : 0);
  }

  try {
    const runner = new PythonRunner();

    // Check if Python is available
    const pythonAvailable = await runner.checkPython();
    if (!pythonAvailable) {
      console.error(
        colors.red("Error: Python 3 is required but not found in PATH")
      );
      process.exit(1);
    }

    // Run the Python script
    const exitCode = await runner.run("display_text.py", args);
    process.exit(exitCode);
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    console.error(colors.red("Error:"), message);
    process.exit(1);
  }
}

main();
