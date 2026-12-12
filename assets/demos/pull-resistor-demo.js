// Predicted digital states for the guide's four GPIO27 button arrangements.
export const MODES = Object.freeze({
  'internal-up': { pullUp: true, external: false, pinMode: 'INPUT_PULLUP' },
  'internal-down': { pullUp: false, external: false, pinMode: 'INPUT_PULLDOWN' },
  'external-up': { pullUp: true, external: true, pinMode: 'INPUT' },
  'external-down': { pullUp: false, external: true, pinMode: 'INPUT' }
});

export function stateFor(mode, pressed) {
  if (!Object.hasOwn(MODES, mode)) throw new RangeError('Unknown pull mode');
  const config = MODES[mode];
  const level = (pressed ? !config.pullUp : config.pullUp) ? 'HIGH' : 'LOW';
  return {
    ...config, level, pressed,
    activeLevel: config.pullUp ? 'LOW' : 'HIGH',
    switchedRail: config.pullUp ? 'GND' : '3.3 V',
    pullRail: config.pullUp ? '3.3 V' : 'GND'
  };
}

function initialize(root) {
  const mode = root.querySelector('[data-pd-mode]');
  const button = root.querySelector('[data-pd-button]');
  let pressed = false;
  const find = name => root.querySelector(`[data-pd-${name}]`);
  function render() {
    const state = stateFor(mode.value, pressed);
    const pull = state.pullUp ? 'pull-up' : 'pull-down';
    const position = pressed ? 'pressed' : 'released';
    find('level').textContent = state.level;
    find('status').textContent = `GPIO27 is ${state.level}. Button ${position}. Sketch prints ${pressed ? 'PRESSED' : 'RELEASED'}.`;
    find('wiring').textContent = `Button: GPIO27 to ${state.switchedRail}. Pull: ${state.external ? 'external 10 kΩ resistor' : 'internal resistor'} toward ${state.pullRail}${state.external ? '.' : '; no external resistor.'}`;
    find('pinmode').textContent = `pinMode(BUTTON_PIN, ${state.pinMode});`;
    find('read').textContent = `bool pressed = digitalRead(BUTTON_PIN) == ${state.activeLevel};`;
    button.setAttribute('aria-pressed', String(pressed));
    button.textContent = pressed ? 'Release button' : 'Press button';
    root.dataset.level = state.level;
    find('resistor').setAttribute('d', state.pullUp
      ? 'M220 140H90V105 L82 100 98 92 82 84 98 76 82 68 90 60 V35'
      : 'M220 140H90V175 L82 180 98 188 82 196 98 204 82 212 90 220 V245');
    find('switch-leads').setAttribute('d', state.pullUp
      ? 'M220 140H340V175 M340 215V245'
      : 'M220 140H340V105 M340 65V35');
    find('switch').setAttribute('d', state.pullUp
      ? (pressed ? 'M340 175V215' : 'M340 175L355 205')
      : (pressed ? 'M340 105V65' : 'M340 105L355 75'));
    find('contact-a').setAttribute('cy', state.pullUp ? '175' : '105');
    find('contact-b').setAttribute('cy', state.pullUp ? '215' : '65');
    find('resistor-label').textContent = state.external ? '10 kΩ external' : 'Internal pull';
    find('resistor-label').setAttribute('y', state.pullUp ? '76' : '205');
    find('switch-label').textContent = pressed ? 'Closed' : 'Open';
    find('switch-label').setAttribute('y', state.pullUp ? '160' : '130');
    root.querySelector('#pd-svg-title').textContent = `GPIO27 with an ${state.external ? 'external' : 'internal'} ${pull} and a ${pressed ? 'closed' : 'released'} button`;
    root.querySelector('#pd-svg-desc').textContent = `The resistor connects GPIO27 toward ${state.pullRail}. The button ${pressed ? 'connects' : 'leaves open the path from'} GPIO27 to ${state.switchedRail}. The predicted GPIO state is ${state.level}.`;
  }
  mode.addEventListener('change', render);
  button.addEventListener('click', () => { pressed = !pressed; render(); });
  render();
  mode.disabled = false;
  button.disabled = false;
}

if (typeof document !== 'undefined') {
  document.querySelectorAll('[data-pull-demo]').forEach(initialize);
}
