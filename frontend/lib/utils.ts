/**
 * Formats a number as a percentage string.
 * @param value - The numeric value to format (e.g., 75.5).
 * @returns A string representing the percentage (e.g., "76%").
 */
export function formatPercentage(value: number): string {
  if (typeof value !== 'number' || isNaN(value)) {
    return '0%';
  }
  return `${Math.round(value)}%`;
}
