// Slack and Discord previews and the copy buttons. The colors come from theme_data.js
(() => {
  const root = document.documentElement;
  const light_query = matchMedia('(prefers-color-scheme: light)');
  const MESSAGES = [['huginn', 'The backup of asgard is done.'], ['muninn', 'Midgard is next, 24 GB left.']];
  // Close to the surfaces of the apps, only for the drawings
  const SLACK_PAGE = { dark: ['#1a1d21', '#d1d2d3'], light: ['#ffffff', '#1d1c1d'] };
  const DISCORD_PAGE = { dark: ['#111416', '#dcdee0', '#00000040'], light: ['#ffffff', '#272a2f', '#ffffff66'] };

  const icon = name => `<svg class="icon" aria-hidden="true"><use href="#${name}"/></svg>`;
  const messages = MESSAGES.map(([name, text]) => `<p class="message"><b>${name}</b>${text}</p>`).join('');
  const color_button = (color, label) =>
    `<button class="color" data-copy="${color}"><i style="background:${color}"></i><span>${color}</span><small>${label}</small></button>`;

  const draw_slack = mode => {
    const [navigation, selected, presence, notifications] = THEME_DATA.slack[mode];
    const [page, ink] = SLACK_PAGE[mode];
    const text = THEME_DATA.slack[mode].join(',');
    const title = mode === 'dark' ? 'Dark' : 'Light';
    document.getElementById('slack_cards').innerHTML = `
      <div class="card full"><div class="mock slack_mock" id="slack_preview" style="background:${navigation}">
        <nav><p class="channel"><b>Homelab</b></p><p class="channel"># general</p>
          <p class="channel" style="background:${selected}"># forge</p>
          <p class="channel"># backups<span class="badge" style="background:${notifications}">3</span></p>
          <p class="channel"><span class="dot" style="background:${presence}"></span>huginn</p></nav>
        <main style="background:${page};color:${ink}"><p><b># forge</b></p><br>${messages}</main></div>
        <div class="paste"><div class="well" id="slack_text">${text}</div>
          <button class="button" data-copy="${text}">${icon('copy')}<span>Copy</span></button></div>
        <div class="colors">${THEME_DATA.slack[mode].map((color, index) => color_button(color, THEME_DATA.slack_fields[index])).join('')}</div></div>
      <div class="card full primary"><div class="card_head"><span class="tile verdigris">${icon('download')}</span><h3>Installation</h3></div>
        <ol><li>Open Preferences, then Appearance, and pick the ${title} color mode.</li>
        <li>Open Custom theme and click Import theme.</li><li>Paste the four colors and click Apply.</li>
        <li>If the side bar stays light, turn on Darker sidebars.</li></ol></div>`;
  };

  const draw_discord = mode => {
    const [page, ink, shade] = DISCORD_PAGE[mode];
    const themes = Object.entries(THEME_DATA.discord).filter(([, theme]) => theme.variant === mode);
    document.getElementById('discord_cards').innerHTML = themes.map(([slug, theme]) => {
      const mixed = theme.colors.map(color => `color-mix(in srgb,${color} ${theme.base_mix}%,${page})`);
      return `<div class="card full"><div class="card_head"><h3>${theme.name}</h3></div><p>${theme.description}</p><br>
        <div class="mock discord_mock" id="discord_${slug}" style="--shade:${shade};color:${ink};background:linear-gradient(${theme.gradient_angle}deg,${mixed})">
          <nav><p class="channel"><b>Homelab</b></p><p class="channel"># general</p>
            <p class="channel" style="background:${shade}"># forge</p><p class="channel"># backups</p></nav>
          <main><p><b># forge</b></p>${messages}<div class="field">Message #forge</div></main></div>
        <div class="colors">${theme.colors.map((color, index) => color_button(color, `Color ${index + 1}`)).join('')}</div>
        <div class="facts"><span>Appearance <b>${mode}</b></span><span>Gradient Direction <b>${theme.gradient_angle}°</b></span><span>Color Intensity <b>${theme.base_mix}%</b></span></div></div>`;
    }).join('') + `<div class="card full primary"><div class="card_head"><span class="tile brass">${icon('download')}</span><h3>Installation</h3></div>
      <ol><li>In the desktop app or the browser, open User Settings, then Appearance, and open the custom theme editor.</li>
      <li>Pick the ${mode === 'dark' ? 'moon' : 'sun'} under Appearance.</li><li>Add squares under Colors until there are five, and give each one its color from left to right.</li>
      <li>Set the direction and the intensity, then apply the theme.</li></ol></div>`;
  };

  let drawn_mode = '';
  const draw = () => {
    const mode = root.dataset.theme || (light_query.matches ? 'light' : 'dark');
    if (mode === drawn_mode) return;
    drawn_mode = mode;
    root.dataset.mode = mode;
    draw_slack(mode);
    draw_discord(mode);
  };
  new MutationObserver(draw).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  light_query.addEventListener('change', draw);

  document.addEventListener('click', async event => {
    const button = event.target.closest('[data-copy],[data-copy_from]');
    if (!button) return;
    const label = button.querySelector('span');
    const text = button.dataset.copy || document.getElementById(button.dataset.copy_from).textContent;
    button.dataset.label ||= label.textContent;
    try {
      await navigator.clipboard.writeText(text);
      label.textContent = 'Copied';
    } catch {
      label.textContent = 'Copy by hand';
    }
    setTimeout(() => { label.textContent = button.dataset.label; }, 1400);
  });
  draw();
})();
