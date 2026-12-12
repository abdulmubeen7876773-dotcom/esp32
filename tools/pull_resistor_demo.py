"""Opt-in, dependency-free logic lesson; not a hardware simulator."""


def pull_resistor_demo(enabled=False):
    if not enabled:
        return ""
    return '''<section class="mission-section pull-demo" id="interactive-pull-demo" aria-labelledby="interactive-pull-demo-heading" data-pull-demo>
  <link rel="stylesheet" href="/assets/demos/pull-resistor-demo.css">
  <h2 id="interactive-pull-demo-heading" tabindex="-1">Try the button: pull-up vs pull-down</h2>
  <p>Choose a pull resistor, then press or release the virtual button. This ideal-switch model uses <strong>classic ESP32 GPIO27</strong> and 3.3 V logic.</p>
  <div class="pd-controls">
    <div><label for="pd-mode">Pull resistor and Arduino mode</label>
      <select id="pd-mode" data-pd-mode disabled>
        <option value="internal-up">Internal pull-up — INPUT_PULLUP</option>
        <option value="internal-down">Internal pull-down — INPUT_PULLDOWN</option>
        <option value="external-up">External 10 kΩ pull-up — INPUT</option>
        <option value="external-down">External 10 kΩ pull-down — INPUT</option>
      </select>
    </div>
    <button type="button" class="pd-button" data-pd-button aria-pressed="false" disabled>Press button</button>
  </div>
  <figure class="pd-circuit">
    <svg viewBox="0 0 460 280" role="img" aria-labelledby="pd-svg-title pd-svg-desc">
      <title id="pd-svg-title">GPIO27 with an internal pull-up and an open button to ground</title>
      <desc id="pd-svg-desc">The resistor connects GPIO27 to 3.3 V. The released button leaves the path to ground open, so GPIO27 is HIGH.</desc>
      <g class="pd-wires" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
        <path d="M45 35H415 M45 245H415"/>
        <path data-pd-resistor d="M220 140H90V105 L82 100 98 92 82 84 98 76 82 68 90 60 V35"/>
        <path data-pd-switch-leads d="M220 140H340V175 M340 215V245"/>
        <path data-pd-switch d="M340 175L355 205"/>
        <circle data-pd-contact-a cx="340" cy="175" r="4"/>
        <circle data-pd-contact-b cx="340" cy="215" r="4"/>
      </g>
      <circle class="pd-node" cx="220" cy="140" r="6"/>
      <g fill="currentColor" font-family="system-ui,sans-serif" font-size="18">
        <text x="45" y="24">3.3 V</text><text x="45" y="273">GND</text>
        <text x="175" y="122">GPIO27</text>
        <text x="175" y="174" data-pd-level>HIGH</text>
        <text x="108" y="76" font-size="16" data-pd-resistor-label>Internal pull</text>
        <text x="350" y="160" font-size="16" data-pd-switch-label>Open</text>
      </g>
    </svg>
    <figcaption>Logical connections, not physical breadboard placement. The internal resistor is inside the ESP32; external modes use a separate 10 kΩ resistor.</figcaption>
  </figure>
  <output class="pd-status" data-pd-status aria-live="polite" aria-atomic="true">GPIO27 is HIGH. Button released. Sketch prints RELEASED.</output>
  <p data-pd-wiring>Button: GPIO27 to GND. Pull: internal resistor toward 3.3 V; no external resistor.</p>
  <div class="pd-lines" aria-label="Relevant Arduino lines, not a complete sketch">
    <p><code data-pd-pinmode>pinMode(BUTTON_PIN, INPUT_PULLUP);</code></p>
    <p><code data-pd-read>bool pressed = digitalRead(BUTTON_PIN) == LOW;</code></p>
  </div>
  <p><a href="#code-heading">Continue to the complete sketches and matching wiring</a>. Mode changes in this demo keep the current pressed/released state.</p>
  <p class="pd-limits">These are predicted logic states, not measured voltages. The model does not simulate contact bounce, leakage, reset-time behavior or hardware faults. Pull resistors do not make 5 V safe for an ESP32 input.</p>
  <noscript><p>JavaScript is off: the diagram shows the initial internal pull-up, released state. Use the comparison table above for all four arrangements.</p></noscript>
  <script type="module" src="/assets/demos/pull-resistor-demo.js"></script>
</section>'''
