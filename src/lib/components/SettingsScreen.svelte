<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { config } from '#lib/config';
  import { session } from '#lib/game/session.svelte.ts';
  import { loadPrefs, savePrefs } from '#lib/prefs';
  import { syncAudio } from '#lib/audio';
  import { asset } from '#lib/worlds';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  let prefs = $state(loadPrefs());
  const world = $derived(liveWorld());

  function toggle(key: 'music' | 'sfx') {
    prefs = savePrefs({ [key]: !prefs[key] });
    syncAudio();
  }

  function close() {
    session.screen = session.back === 'settings' ? (session.name ? 'name' : 'splash') : session.back;
  }
</script>

<Header title="SETTINGS / ABOUT" right="v0.1" />
<div class="pad">
  <div class="kv"><span>VERSION</span><span class="mid as-typed">v{session.version} · {session.commit}</span></div>
  <div class="row">
    <img src={asset(world.id, prefs.music ? world.art.musicOn : world.art.musicOff)} alt="" width="32" height="32" />
    <span>MUSIC</span>
    <PxButton label={prefs.music ? 'ON' : 'OFF'} kind={prefs.music ? 'on' : 'n'} width={112} onclick={() => toggle('music')} />
  </div>
  <div class="row last">
    <img src={asset(world.id, prefs.sfx ? world.art.sfxOn : world.art.sfxOff)} alt="" width="32" height="32" />
    <span>SFX</span>
    <PxButton label={prefs.sfx ? 'ON' : 'OFF'} kind={prefs.sfx ? 'on' : 'n'} width={112} onclick={() => toggle('sfx')} />
  </div>
  <Panel label="DONATE">
    <p>LIKE THE GAME? IT'S FREE FOR ALL; DONATING UNLOCKS NOTHING BUT MY <span class="hi">OVERWHELMING APPRECIATION.</span></p>
    <a class="px link" href={config.coffeeUrl} target="_blank" rel="noopener noreferrer">
      <img src={asset(world.id, world.art.coffee)} alt="" />
      <span>BUY ME A COFFEE</span>
    </a>
    <a class="px link" href={config.lunchUrl} target="_blank" rel="noopener noreferrer">
      <img src={asset(world.id, world.art.burger)} alt="" />
      <span>BUY ME LUNCH</span>
    </a>
  </Panel>
  <Panel label="LICENSES">
    <div class="kv"><span class="mid">CODE</span><span>MIT (C) 2026 {config.author.toUpperCase()}</span></div>
    <div class="kv"><span class="mid">ART/MAPS</span><span>CC BY 4.0 {config.author.toUpperCase()}</span></div>
    <div class="kv"><span class="mid">MUSIC</span><span>CC BY 4.0 {config.author.toUpperCase()}</span></div>
    <div class="kv"><span class="mid">SFX</span><span>ORIGINAL</span></div>
    <div class="kv"><span class="mid">FONTS</span><span>PRESS START 2P, VT323: OFL</span></div>
    <p class="mid fine">CLASSIC LOOP BY {config.author.toUpperCase()}, GENERATED WITH ELEVENLABS.</p>
    <p class="mid fine">NOT AFFILIATED WITH DOPE WARS OR ANY FRANCHISE. FICTIONAL, MATURE THEMES.</p>
  </Panel>
  <p class="hi credit">GAME, ART & MUSIC BY {config.author.toUpperCase()}</p>
  <div class="go">
    <PxButton label="BACK" kind="on" width={160} onclick={close} />
    <a class="more" href="/licenses">ALL LICENSES</a>
  </div>
</div>

<style>
  .row { display: flex; align-items: center; gap: 8px; margin-top: 6px; }
  .row.last { margin-bottom: 10px; }
  .row img { width: 32px; height: 32px; }
  .row span { flex: 1; }
  a.link {
    display: inline-flex;
    width: 100%;
    margin-top: 6px;
    text-decoration: none;
    box-sizing: border-box;
  }
  .fine { margin: 6px 0 0; }
  .credit { text-align: center; margin: 6px 0; }
  .go { display: flex; align-items: center; justify-content: center; gap: 12px; }
  .more { color: var(--mid); }
</style>
