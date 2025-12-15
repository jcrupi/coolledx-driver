/**
 * Utility module for running Python scripts from TypeScript
 * Bridges the TypeScript CLI with the existing Python Bluetooth driver
 */

import { spawn, SpawnOptions } from "child_process";
import { resolve, dirname } from "path";
import colors from "ansi-colors";

export interface PythonRunnerOptions extends SpawnOptions {
  silent?: boolean;
  timeout?: number;
}

export class PythonRunner {
  private pythonExe: string = "python3";
  private projectRoot: string;

  constructor(projectRoot?: string) {
    this.projectRoot = projectRoot || resolve(__dirname, "..");
  }

  /**
   * Run a Python script with the given arguments
   */
  async run(
    scriptName: string,
    args: string[] = [],
    options: PythonRunnerOptions = {}
  ): Promise<number> {
    const scriptPath = resolve(this.projectRoot, scriptName);

    return new Promise((resolve, reject) => {
      const pythonArgs = [scriptPath, ...args];

      const stdio = options.silent
        ? ("pipe" as const)
        : ("inherit" as const);

      const proc = spawn(this.pythonExe, pythonArgs, {
        ...options,
        stdio,
        cwd: this.projectRoot,
      });

      let stdout = "";
      let stderr = "";

      if (options.silent && proc.stdout && proc.stderr) {
        proc.stdout.on("data", (data) => {
          stdout += data.toString();
        });
        proc.stderr.on("data", (data) => {
          stderr += data.toString();
        });
      }

      let timeoutHandle: NodeJS.Timeout | null = null;

      if (options.timeout) {
        timeoutHandle = setTimeout(() => {
          proc.kill("SIGTERM");
          reject(
            new Error(
              `Python script timeout after ${options.timeout}ms: ${scriptName}`
            )
          );
        }, options.timeout);
      }

      proc.on("exit", (code) => {
        if (timeoutHandle) clearTimeout(timeoutHandle);

        if (code === 0) {
          resolve(code);
        } else {
          if (options.silent && stderr) {
            console.error(
              colors.red(`Error running ${scriptName}:`),
              stderr
            );
          }
          reject(new Error(`Python script failed with code ${code}`));
        }
      });

      proc.on("error", (err) => {
        if (timeoutHandle) clearTimeout(timeoutHandle);
        reject(
          new Error(
            `Failed to execute Python script ${scriptName}: ${err.message}`
          )
        );
      });
    });
  }

  /**
   * Run a Python script and capture output
   */
  async runSilent(
    scriptName: string,
    args: string[] = [],
    timeout: number = 30000
  ): Promise<string> {
    const scriptPath = resolve(this.projectRoot, scriptName);

    return new Promise((resolve, reject) => {
      const pythonArgs = [scriptPath, ...args];

      const proc = spawn(this.pythonExe, pythonArgs, {
        stdio: "pipe",
        cwd: this.projectRoot,
      });

      let stdout = "";
      let stderr = "";

      proc.stdout?.on("data", (data) => {
        stdout += data.toString();
      });

      proc.stderr?.on("data", (data) => {
        stderr += data.toString();
      });

      const timeoutHandle = setTimeout(() => {
        proc.kill("SIGTERM");
        reject(
          new Error(`Python script timeout after ${timeout}ms: ${scriptName}`)
        );
      }, timeout);

      proc.on("exit", (code) => {
        clearTimeout(timeoutHandle);

        if (code === 0) {
          resolve(stdout);
        } else {
          reject(
            new Error(
              `Python script failed with code ${code}: ${stderr || stdout}`
            )
          );
        }
      });

      proc.on("error", (err) => {
        clearTimeout(timeoutHandle);
        reject(
          new Error(
            `Failed to execute Python script ${scriptName}: ${err.message}`
          )
        );
      });
    });
  }

  /**
   * Check if Python is available
   */
  async checkPython(): Promise<boolean> {
    try {
      await this.runSilent("--version", [], 5000);
      return true;
    } catch {
      return false;
    }
  }
}

export default PythonRunner;
