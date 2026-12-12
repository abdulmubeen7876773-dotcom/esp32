import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
// Load the browser module bytes without changing this repository's package type.
const browserModule = await readFile(new URL('../assets/demos/pull-resistor-demo.js', import.meta.url));
const { stateFor } = await import('data:text/javascript;base64,' + browserModule.toString('base64'));

// Independent expected states from the guide's wiring comparison table.
const cases = [
  ['internal-up', false, 'HIGH', 'LOW', 'INPUT_PULLUP', 'GND', '3.3 V'],
  ['internal-up', true, 'LOW', 'LOW', 'INPUT_PULLUP', 'GND', '3.3 V'],
  ['external-up', false, 'HIGH', 'LOW', 'INPUT', 'GND', '3.3 V'],
  ['external-up', true, 'LOW', 'LOW', 'INPUT', 'GND', '3.3 V'],
  ['internal-down', false, 'LOW', 'HIGH', 'INPUT_PULLDOWN', '3.3 V', 'GND'],
  ['internal-down', true, 'HIGH', 'HIGH', 'INPUT_PULLDOWN', '3.3 V', 'GND'],
  ['external-down', false, 'LOW', 'HIGH', 'INPUT', '3.3 V', 'GND'],
  ['external-down', true, 'HIGH', 'HIGH', 'INPUT', '3.3 V', 'GND']
];
for (const [mode, pressed, level, activeLevel, pinMode, switchedRail, pullRail] of cases) {
  const actual = stateFor(mode, pressed);
  assert.deepEqual([actual.level, actual.activeLevel, actual.pinMode, actual.switchedRail, actual.pullRail],
    [level, activeLevel, pinMode, switchedRail, pullRail], `${mode}, pressed=${pressed}`);
  assert.equal(actual.level === actual.activeLevel, pressed);
  assert.equal(actual.external, mode.startsWith('external'));
}
assert.throws(() => stateFor('floating', false), RangeError);
assert.throws(() => stateFor('__proto__', false), RangeError);
console.log('PASS: eight wiring/polarity states and two invalid modes. No hardware execution.');
