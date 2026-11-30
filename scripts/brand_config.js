function mountBrandConfig(root, projects) {
  const get = id => root.querySelector('#brand-' + id);
  const panel = get('projects');
  const title = get('title');
  const logoInput = get('logo');
  const colorPicker = get('color');
  const hexInput = get('hex');
  const colorError = get('color-error');
  const status = get('status');
  const sample = get('sample');
  const styles = [...root.querySelectorAll('input[name=brand-style]')];
  const styleNames = new Set(styles.map(input => input.value));
  const names = root.querySelectorAll('[data-brand-name]');
  const drafts = projects.map(project => loadProfile(project));
  let active = drafts[0];
  let invalidColor = false;

  function normalize(value) {
    if (typeof value !== 'string') return null;
    if (/^#[a-f\d]{6}$/i.test(value)) return value.toUpperCase();
    if (/^#[a-f\d]{3}$/i.test(value)) return value.toUpperCase().replace(/[A-F\d]/g, digit => digit + digit);
    return null;
  }

  function loadProfile(project) {
    const {asset, darkAsset, oldAsset, iconAsset, iconDarkAsset} = project.assets;
    const logos = new Map();
    function add(source, label, dark = null) {
      if (source && !logos.has(source.sha256)) logos.set(source.sha256, {source, label, dark});
    }
    add(oldAsset, project.oldAssetLabel || '对照标识');
    const progress = project.reviewProgress;
    add(asset, progress?.decision ? progress.decision + ' · 草案' : '项目标识', darkAsset);
    add(iconAsset, '应用图标', iconDarkAsset);
    (progress?.shapeOptions || []).forEach(option => add(option.asset, option.name + ' · 探索稿'));

    const key = 'logo-brand:config:' + project.id;
    let saved = null;
    try {
      const item = JSON.parse(localStorage.getItem(key) || 'null');
      if (item && normalize(item.themeColor) && styleNames.has(item.style)) saved = item;
    } catch (_) { /* The workspace still works with an unavailable or invalid store. */ }

    const useSavedLogo = logos.has(saved?.logo) || (!logos.size && saved?.logo === '');
    const values = {
      logo: useSavedLogo ? saved.logo : (logos.keys().next().value || ''),
      themeColor: normalize(saved?.themeColor) || normalize(project.tokens.primary) || '#27614B',
      style: saved?.style || 'clean',
    };
    return {project, logos, key, values, saved: useSavedLogo ? saved : null};
  }

  function luminance(channels) {
    const rgb = channels.map(value => {
      const s = value / 255;
      return s <= .04045 ? s / 12.92 : ((s + .055) / 1.055) ** 2.4;
    });
    return .2126 * rgb[0] + .7152 * rgb[1] + .0722 * rgb[2];
  }

  function showLogo(id, artwork) {
    const image = get(id);
    image.hidden = !artwork;
    if (artwork) image.src = artwork.dataUri;
    else image.removeAttribute('src');
  }

  function renderPreview() {
    const {values, logos} = active;
    const color = values.themeColor;
    const channels = color.slice(1).match(/../g).map(value => parseInt(value, 16));
    const lightness = luminance(channels);
    const linkColor = lightness > .1 ? `rgb(${channels.map(value => Math.round(value * .34)).join(',')})` : color;
    sample.style.setProperty('--brand-theme', color);
    sample.style.setProperty('--brand-on-theme', lightness > .179 ? '#000' : '#fff');
    sample.style.setProperty('--brand-link', linkColor);
    sample.dataset.style = values.style;

    const artwork = logos.get(values.logo);
    get('marks').hidden = !artwork;
    showLogo('logo-navigation', artwork?.source);
    showLogo('logo-light', artwork?.source);
    showLogo('logo-dark', artwork?.dark || artwork?.source);
  }

  function dirty() {
    return Object.keys(active.values).some(key => active.values[key] !== active.saved?.[key]);
  }

  function renderActions(message) {
    const hasChanges = dirty();
    save.disabled = invalidColor || !hasChanges;
    exportButton.disabled = invalidColor;
    const copy = message || (hasChanges ? (active.saved ? '有未保存的改动。' : '预览配置，保存后保留在此浏览器。') : '已保存到此浏览器。');
    if (status.textContent !== copy) status.textContent = copy;
  }

  function saveConfig() {
    if (invalidColor) return;
    try {
      localStorage.setItem(active.key, JSON.stringify(active.values));
    } catch (_) {
      renderActions('浏览器无法保存。可以导出当前配置。');
      return;
    }
    active.saved = {...active.values};
    renderActions();
  }

  function exportConfig() {
    const {project, values, logos} = active;
    const artwork = logos.get(values.logo);
    const logo = artwork ? {
      name: artwork.label,
      filename: artwork.source.filename,
      sha256: artwork.source.sha256,
      dataUri: artwork.source.dataUri,
      darkDataUri: artwork.dark?.dataUri,
    } : null;
    return {project: {id: project.id, name: project.name}, logo, themeColor: values.themeColor, style: values.style};
  }

  function patch(changes) {
    active.values = {...active.values, ...changes};
    renderPreview();
    renderActions();
  }

  function validateColor(invalid) {
    invalidColor = invalid;
    hexInput.setAttribute('aria-invalid', String(invalid));
    colorError.hidden = !invalid;
  }

  function switchProject(profile) {
    active = profile;
    const {project, values, logos} = active;
    title.textContent = project.name;
    names.forEach(name => { name.textContent = project.name; });
    projectButtons.forEach((item, index) => item.setAttribute('aria-pressed', String(drafts[index] === profile)));
    const options = [...logos].map(([sha, artwork]) => {
      const option = el('option', artwork.label);
      option.value = sha;
      return option;
    });
    logoInput.replaceChildren(...(options.length ? options : [el('option', '此项目还没有 Logo')]));
    logoInput.value = options.length ? values.logo : '此项目还没有 Logo';
    logoInput.disabled = !options.length;
    colorPicker.value = hexInput.value = values.themeColor;
    styles.forEach(input => { input.checked = input.value === values.style; });
    validateColor(false);
    renderPreview();
    renderActions();
  }

  logoInput.addEventListener('change', () => patch({logo: logoInput.value}));
  colorPicker.addEventListener('input', () => {
    hexInput.value = normalize(colorPicker.value);
    validateColor(false);
    patch({themeColor: hexInput.value});
  });
  hexInput.addEventListener('input', () => {
    const hex = hexInput.value.trim();
    const valid = /^#[a-f\d]{6}$/i.test(hex);
    validateColor(!valid);
    if (valid) {
      const themeColor = normalize(hex);
      colorPicker.value = themeColor;
      patch({themeColor});
    } else {
      renderActions();
    }
  });
  styles.forEach(input => input.addEventListener('change', () => patch({style: input.value})));
  const save = button('保存配置', saveConfig);
  save.className = 'brand-save';
  const exportButton = jsonDownload('导出配置', 'brand-config.json', exportConfig);
  get('actions').append(save, exportButton);
  const projectButtons = drafts.map(profile => button(profile.project.name, () => switchProject(profile)));
  panel.append(...projectButtons);
  switchProject(active);
}
