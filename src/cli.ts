#!/usr/bin/env bun
/**
 * CoolLEDX CLI - TypeScript wrapper around Python driver
 * Provides a modern TypeScript interface while leveraging the stable Python Bluetooth driver
 */

import { spawn } from "child_process";
import { resolve } from "path";
import colors from "ansi-colors";

interface CommandConfig {
  script: string;
  description: string;
}

const COMMANDS: Record<string, CommandConfig> = {
  text: {
    script: "display_text.py",
    description: "Display text on the CoolLEDX device",
  },
  scan: {
    script: "utils/scan.py",
    description: "Scan for nearby CoolLEDX devices",
  },
  info: {
    script: "utils/device_info.py",
    description: "Get information about connected device",
  },
  connect: {
    script: "utils/connect.py",
    description: "Connect to a CoolLEDX device",
  },
  analyze: {
    script: "utils/bt_analyzer.py",
    description: "Analyze Bluetooth traffic",
  },
  generate: {
    script: "utils/generate_testdata.py",
    description: "Generate test data for development",
  },
};

function printHelp(): void {
  console.log(colors.bold.cyan("\nCoolLEDX Command Line Interface\n"));
  console.log(colors.bold("Usage:"));
  console.log("  coolledx-cli <command> [options]\n");

  console.log(colors.bold("Commands:"));
  Object.entries(COMMANDS).forEach(([cmd, config]) => {
    console.log(`  ${colors.green(cmd.padEnd(12))} ${config.description}`);
  });

  console.log("\nExamples:");
  console.log("  coolledx-cli text \"Hello World\" --color red");
  console.log("  coolledx-cli scan");
  console.log("  coolledx-cli info --address AA:BB:CC:DD:EE:FF");
  console.log("  coolledx-cli text \"Scroll\" --pattern left --speed 128\n");

  console.log(
    `Use '${colors.cyan("coolledx-cli <command> --help")}' for command-specific options.\n`
  );
}

function runPythonScript(scriptPath: string, args: string[]): void {
  const projectRoot = resolve(__dirname, "..");
  const fullPath = resolve(projectRoot, scriptPath);

  const pythonArgs = [fullPath, ...args];

  const childProcess = spawn("python3", pythonArgs, {
    stdio: "inherit",
    cwd: projectRoot,
  });

  childProcess.on("exit", (code) => {
    globalThis.process.exit(code ?? 0);
  });

  childProcess.on("error", (err) => {
    console.error(colors.red(`Error executing ${scriptPath}:`), err.message);
    globalThis.process.exit(1);
  });
}

async function main(): Promise<void> {
  const args = process.argv.slice(2);

  if (args.length === 0) {
    printHelp();
    process.exit(1);
  }

  const command = args[0];
  const commandArgs = args.slice(1);

  if (command === "--help" || command === "-h") {
    printHelp();
    process.exit(0);
  }

  const config = COMMANDS[command];
  if (!config) {
    console.error(colors.red(`Error: Unknown command '${command}'`));
    printHelp();
    process.exit(1);
  }

  runPythonScript(config.script, commandArgs);
}

main().catch((err) => {
  console.error(colors.red("Fatal error:"), err);
  process.exit(1);
});
