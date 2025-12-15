/**
 * TypeScript type definitions for CoolLEDX driver
 */

export interface DeviceInfo {
  address: string;
  name: string;
  width: number;
  height: number;
  connected: boolean;
}

export interface TextDisplayOptions {
  color?: string;
  backgroundColor?: string;
  pattern?: "left" | "right" | "up" | "down" | "static";
  speed?: number;
  fontSize?: number;
  font?: string;
  horizontalAlignment?: "left" | "center" | "right";
  verticalAlignment?: "top" | "center" | "bottom";
}

export interface AnimationOptions {
  speed?: number;
  repeat?: boolean;
}

export interface ScanOptions {
  timeout?: number;
  verbose?: boolean;
}

export interface CLICommand {
  name: string;
  description: string;
  execute(args: string[]): Promise<void>;
}
