const youtubeChannel = {
  name: 'YouTube',
  category: 'YouTube',
  language: 'Turkish',
  source: 'https://www.youtube.com/@GameXOS',
  note: '@GameXOS ↗',
  sourceLabel: 'YouTube channel',
  type: 'youtube'
};

const starterChannels = [
  youtubeChannel,
  { name: 'TRT 1', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT 2', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Kanal D', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Show TV', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'ATV', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Star TV', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'NOW', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TV8', category: 'National', language: 'Turkish', source: 'https://tv8.daioncdn.net/tv8/tv8.m3u8?app=7ddc255a-ef47-4e81-ab14-c0e5f2949788&ce=3', note: 'TV8 • HD' },
  { name: 'Kanal 7', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT Haber', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'CNN Türk', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'NTV', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Habertürk', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'A Haber', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TGRT Haber', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT Spor', category: 'Sports', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT Belgesel', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'A Spor', category: 'Sports', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Sports TV', category: 'Sports', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'beIN SPORTS 1', category: 'Sports', language: 'Turkish', source: '', note: 'No public internet stream available; official Digiturk subscription stream required' },
  { name: 'beIN SPORTS 2', category: 'Sports', language: 'Turkish', source: '', note: 'No public internet stream available; official Digiturk subscription stream required' },
  { name: 'beIN SPORTS 3', category: 'Sports', language: 'Turkish', source: '', note: 'No public internet stream available; official Digiturk subscription stream required' },
  { name: 'beIN SPORTS 4', category: 'Sports', language: 'Turkish', source: '', note: 'No public internet stream available; official Digiturk subscription stream required' },
  { name: 'beIN SPORTS 5', category: 'Sports', language: 'Turkish', source: '', note: 'No public internet stream available; official Digiturk subscription stream required' },
  { name: 'beIN SPORTS MAX 1', category: 'Sports', language: 'Turkish', source: '', note: 'No public internet stream available; official Digiturk subscription stream required' },
  { name: 'beIN SPORTS MAX 2', category: 'Sports', language: 'Turkish', source: '', note: 'No public internet stream available; official Digiturk subscription stream required' },
  { name: 'beIN SPORTS HABER', category: 'Sports', language: 'Turkish', source: '', note: 'Official public stream URL required' },
  { name: 'beIN SPORTS XTRA', category: 'Sports', language: 'English', source: '', note: 'Free public internet live stream' },
  { name: 'beIN SPORTS XTRA en Español', category: 'Sports', language: 'Spanish', source: '', note: 'Free public internet live stream' },
  { name: 'TRT Çocuk', category: 'Kids', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Minika Çocuk', category: 'Kids', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Minika GO', category: 'Kids', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Kral Pop TV', category: 'Music', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Dream Türk', category: 'Music', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT Müzik', category: 'Music', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: '24 TV', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Beyaz TV', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Tele 1', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Halk TV', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Bloomberg HT', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Ülke TV', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Kanal B', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Flash Haber', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TV 100', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Ekotürk', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT Avaz', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT Türk', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'TRT World', category: 'News', language: 'English', source: '', note: 'Official stream URL required' },
  { name: 'Kanal 24', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Dost TV', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Semerkand TV', category: 'National', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Kon TV', category: 'Local', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Kanal 26', category: 'Local', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Kayseri TV', category: 'Local', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Çay TV', category: 'Local', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Kanal Urfa', category: 'Local', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Bengütürk TV', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Akit TV', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' },
  { name: 'Ulusal Kanal', category: 'News', language: 'Turkish', source: '', note: 'Official stream URL required' }
];

const publicStreamOverrides = {
  'TRT 1': 'https://tv-trt1.medya.trt.com.tr/master.m3u8',
  'TRT 2': 'https://tv-trt2.medya.trt.com.tr/master.m3u8',
  'TRT Haber': 'https://tv-trthaber.medya.trt.com.tr/master.m3u8',
  'TRT Spor': 'https://tv-trtspor1.medya.trt.com.tr/master.m3u8',
  'TRT Çocuk': 'https://tv-trtcocuk.medya.trt.com.tr/master.m3u8',
  'TRT Müzik': 'https://tv-trtmuzik.medya.trt.com.tr/master.m3u8',
  'TRT World': 'https://tv-trtworld.medya.trt.com.tr/master.m3u8',
  'beIN SPORTS XTRA': 'https://bein-xtra-bein.amagi.tv/playlist.m3u8',
  'beIN SPORTS XTRA en Español': 'https://bein-esp-klowdtv.amagi.tv/playlist.m3u8'
};

starterChannels.forEach((channel) => {
  const stream = publicStreamOverrides[channel.name];
  if (!stream) return;
  channel.source = stream;
  channel.note = channel.name.startsWith('beIN SPORTS XTRA') ? 'Free public internet HLS stream' : 'Public internet HLS stream';
  channel.sourceLabel = channel.name.startsWith('beIN SPORTS XTRA') ? 'beIN SPORTS XTRA public FAST stream' : 'TRT public web stream';
});

const remotePlaylists = [{ label: 'IPTV-Org Turkey public playlist', url: 'https://iptv-org.github.io/iptv/countries/tr.m3u' }];
const state = { channels: [...starterChannels], favorites: new Set(JSON.parse(localStorage.getItem('turksatFavorites') || '[]')), filter: 'all', query: '', selectedChannel: null };
const channelList = document.querySelector('#channel-list');
const channelTemplate = document.querySelector('#channel-template');
const channelCount = document.querySelector('#channel-count');
const searchInput = document.querySelector('#channel-search');
const chips = document.querySelectorAll('.chip');
const player = document.querySelector('#tv-player');
const youtubePanel = document.querySelector('#youtube-panel');
const youtubeOpenButton = document.querySelector('#youtube-open-button');
let youtubeFrame = document.querySelector('#youtube-frame');
const playerEmpty = document.querySelector('#player-empty');
const playerTitle = document.querySelector('#player-title');
const channelMeta = document.querySelector('#channel-meta');
const streamForm = document.querySelector('#stream-form');
const streamName = document.querySelector('#stream-name');
const streamUrl = document.querySelector('#stream-url');
const playlistForm = document.querySelector('#playlist-form');
const playlistFile = document.querySelector('#playlist-file');
const favoriteButton = document.querySelector('#favorite-button');
const remotePlaylistButton = document.querySelector('#remote-playlist-button');
const remotePlaylistStatus = document.querySelector('#remote-playlist-status');
const signalLabel = document.querySelector('#signal-label');
const playerCard = document.querySelector('.player-card');
const previousChannelButton = document.querySelector('#previous-channel-button');
const nextChannelButton = document.querySelector('#next-channel-button');
const volumeUpButton = document.querySelector('#volume-up-button');
const volumeDownButton = document.querySelector('#volume-down-button');
const fullscreenButton = document.querySelector('#fullscreen-button');
let hlsInstance = null;

const countries = {tr:'Türkiye',us:'ABD',ir:'İran',bh:'Bahreyn'};
const catalogs = new Map();
let country = 'tr';
const nightX = {
  name: 'NIGHTX TV', category: 'Internet TV', language: 'Türkçe',
  note: 'Canlı yayın · NightX', sourceLabel: 'Owncast',
  source: 'https://parasail-unlinked-kelp.ngrok-free.dev/hls/stream.m3u8'
};
function currentList() {
  const list = country === 'tr' ? state.channels : catalogs.get(country) || [];
  return [nightX, ...list.filter(channel => channel.source !== nightX.source &&
    !/^nightx tv(?: · .*)?$/i.test(channel.name))];
}
function normalize(value) { return value.toLocaleLowerCase('tr-TR'); }
function getVisibleChannels() {
  const query = normalize(state.query.trim());
  return currentList().filter((channel) => {
    const searchable = normalize(`${channel.name} ${channel.category} ${channel.language} ${channel.note || ''}`);
    return (state.filter === 'all' || channel.category === state.filter) && (!query || searchable.includes(query));
  });
}
function getInitials(name) { return name.split(/\s+/).filter(Boolean).slice(0, 2).map((part) => part[0]).join('').toLocaleUpperCase('tr-TR'); }
function setSignal(message) { signalLabel.textContent = message; }
function renderChannels() {
  const visibleChannels = getVisibleChannels();

  channelCount.textContent = `${visibleChannels.length}/${currentList().length}`;
  let cursor=0;
  const batch=()=>{
  const fragment=document.createDocumentFragment();
  visibleChannels.slice(cursor,cursor+80).forEach((channel) => {
    const item = channelTemplate.content.firstElementChild.cloneNode(true);
    item.dataset.name = channel.name;
    item.classList.toggle('is-selected', state.selectedChannel?.name === channel.name);
    item.querySelector('.channel-logo').textContent = getInitials(channel.name);
    item.querySelector('strong').textContent = channel.name;
    item.querySelector('small').textContent = `${channel.language} • ${channel.note || 'Ready to play'}`;
    item.querySelector('.channel-badge').textContent = channel.category;
    item.addEventListener('click', () => {
      selectChannel(channel);
      if(channel.type==='youtube') youtubeOpenButton.click();
    });
    fragment.append(item);
  });
  cursor+=80;
  channelList.append(fragment);
  };
  channelList.replaceChildren();
  channelList.scrollTop=0;
  batch();
  channelList.onscroll=()=>{
    if(cursor<visibleChannels.length && channelList.scrollHeight-channelList.scrollTop-channelList.clientHeight<700)batch();
  };
}
const quiet = document.querySelector('#quiet');
const sponsors = document.querySelector('#sponsors');
const sponsorStatus = document.querySelector('#sponsor-status');
const quietStatus = document.querySelector('#quiet-status');
for (const box of [quiet,sponsors]) {
  box.checked = localStorage.getItem('hub-'+box.id)==='1';
  box.addEventListener('change',()=>localStorage.setItem('hub-'+box.id,box.checked?'1':'0'));
}
let mutedByHub=false, releaseTimer;
function restoreAudio(){
  clearTimeout(releaseTimer);
  if(mutedByHub) player.muted=false;
  mutedByHub=false;
  quietStatus.textContent='';
}
quiet.onchange=restoreAudio;
function handleBreak(tags){
  if(!quiet.checked)return;
  for(const [tag,attributes=''] of tags){
    const key=tag.replace(/^#?(EXT-X-)?/,'');
    if(key==='CUE-IN'){restoreAudio();continue;}
    if(key!=='CUE-OUT'&&key!=='CUE-OUT-CONT')continue;
    if(!player.muted){
      player.muted=true;
      mutedByHub=true;
    }
    const seconds=Number(attributes.match(/^(?:Duration=)?([0-9.]+)$/i)?.[1]);
    clearTimeout(releaseTimer);
    releaseTimer=setTimeout(restoreAudio,1000*(seconds>0?Math.min(300,seconds):120));
    quietStatus.textContent='Reklam aralığı • sessiz';
  }
}
let videoKey='', sponsorTimer, sponsorGeneration=0, ytApi, embeddedPlayer;
function stopSponsor(){
  sponsorGeneration++;
  clearInterval(sponsorTimer);
  sponsorStatus.textContent='';
}
function youtubeApi(){
  if(window.YT?.Player)return Promise.resolve(window.YT);
  if(!ytApi)ytApi=new Promise((resolve,reject)=>{
    window.onYouTubeIframeAPIReady=()=>resolve(window.YT);
    const script=document.createElement('script');
    script.src='https://www.youtube.com/iframe_api';
    script.onerror=()=>{ytApi=null;reject(new Error('YouTube API'));};
    document.head.append(script);
  });
  return ytApi;
}
async function watchSponsors(){
  stopSponsor();
  if(!sponsors.checked||!videoKey)return;
  const generation=sponsorGeneration, id=videoKey;
  sponsorStatus.textContent='SponsorBlock aranıyor…';
  try{
    const hash=new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(id)));
    const prefix=Array.from(hash.slice(0,2),v=>v.toString(16).padStart(2,'0')).join('');
    const response=await fetch('https://sponsor.ajay.app/api/skipSegments/'+prefix+'?categories=%5B%22sponsor%22%5D');
    if(!response.ok&&response.status!==404)throw new Error('SponsorBlock');
    const list=response.ok?await response.json():[];
    if(generation!==sponsorGeneration)return;
    const marks=(list.find(v=>v.videoID===id)?.segments||[]).filter(v=>v.category==='sponsor'&&v.actionType==='skip'&&Array.isArray(v.segment)&&v.segment.every(Number.isFinite)&&v.segment[0]>=0&&v.segment[1]>v.segment[0]);
    if(!marks.length){sponsorStatus.textContent='İşaretli sponsor bölümü yok';return;}
    const api=await youtubeApi();
    if(generation!==sponsorGeneration)return;
    if(!embeddedPlayer)embeddedPlayer=new api.Player(youtubeFrame);
    sponsorStatus.textContent=marks.length+' sponsor bölümü';
    sponsorTimer=setInterval(()=>{
      if(embeddedPlayer.getPlayerState?.()!==1||embeddedPlayer.getVideoData?.().video_id!==id)return;
      const t=embeddedPlayer.getCurrentTime();
      const i=marks.findIndex(({segment:[start,end]})=>start<=t&&t<end&&end<=embeddedPlayer.getDuration()+1);
      if(i>=0){
        embeddedPlayer.seekTo(marks[i].segment[1],true);
        marks.splice(i,1);
        sponsorStatus.textContent='Sponsor bölümü atlandı';
      }
      if(!marks.length)clearInterval(sponsorTimer);
    },400);
  }catch{
    if(generation===sponsorGeneration)sponsorStatus.textContent='SponsorBlock bağlantısı kurulamadı';
  }
}
sponsors.onchange=watchSponsors;

let playId = 0;
const fallback = document.querySelector('#tv8-fallback');
let startupTimer;
function failedPlayback(reason) {
  clearTimeout(startupTimer);
  setSignal('Stream unavailable');
  const tv8 = station(state.selectedChannel?.name || '') === 'tv8';
  fallback.hidden = !tv8;
  channelMeta.textContent = tv8 ? (reason || 'TV8 yayınına bağlantı kurulamadı. Yayıncı bu siteye erişim izni vermiyor olabilir.') : 'Stream blocked or offline. Try the broadcaster’s website.';
}
let nativeFailure;
function playSource(source, attempt = 0) {
  clearPlayer();
  const id = playId;
  const nativeHls = player.canPlayType('application/vnd.apple.mpegurl');
  const tv8=station(state.selectedChannel?.name || '')==='tv8';
  const nativeFirst=tv8 && nativeHls && location.hostname==='gamexos.github.io';
  const nativeOnly=attempt===0 ? nativeFirst : !nativeFirst;
  const retryNative = () => {
    if (id !== playId) return;
    if (nativeHls && attempt===0) {
      setSignal(nativeOnly?'HLS.js':'Native HLS');
      playSource(source, 1);
    } else {
      clearPlayer();
      failedPlayback();
    }
  };
  if (station(state.selectedChannel?.name || '') === 'tv8') {
    startupTimer = setTimeout(retryNative, nativeOnly ? 15000 : 7000);
  }
  const begin = () => {
    if (id !== playId) return;
    player.play().catch(() => { if (id === playId && !player.error) { clearTimeout(startupTimer); setSignal('Press play'); } });
  };
  if (!nativeOnly && /\.m3u8/i.test(source)) {
    if (!window.Hls) {
      const script = document.querySelector('script[src="assets/hls.min.js"]');
      const retry = () => { if (id === playId) playSource(source,attempt); };
      script.addEventListener('load', retry, {once:true});
      setTimeout(() => { if (id === playId && !window.Hls) retryNative(); }, 5000);
      return;
    }
    if (!Hls.isSupported()) { retryNative(); return; }
    const hls = hlsInstance = new Hls({startLevel:0,capLevelToPlayerSize:true,backBufferLength:15});
    hls.on(Hls.Events.FRAG_CHANGED,(_,data)=>{
      if(id===playId)handleBreak(data.frag.tagList||[]);
    });
    hls.on(Hls.Events.MANIFEST_PARSED,begin);
    hls.on(Hls.Events.ERROR,(_,data)=>{
      if (id !== playId || !data.fatal) return;
      retryNative();
    });
    hls.loadSource(source);
    hls.attachMedia(player);
  } else {
    if(tv8 && nativeOnly) nativeFailure=retryNative;
    player.src = source;
    begin();
  }
}
function clearPlayer() {
  restoreAudio();
  playId++;
  nativeFailure=null;
  clearTimeout(startupTimer);
  fallback.hidden = true;
  if (hlsInstance) { hlsInstance.destroy(); hlsInstance = null; }
  player.removeAttribute('src');
  player.load();
}

function getPlayableChannels() {
  return currentList().filter((channel) => channel.source);
}

function toggleYoutubePanel(channel) {
  const isYoutube = channel?.type === 'youtube';
  youtubePanel.classList.toggle('is-hidden', !isYoutube);
  player.classList.toggle('is-hidden', isYoutube);
  stopSponsor();
  videoKey='';
  if(embeddedPlayer){
    const fresh=youtubeFrame.cloneNode(false);
    fresh.src='about:blank';
    embeddedPlayer.destroy();
    embeddedPlayer=null;
    youtubeFrame=fresh;
    youtubePanel.append(fresh);
  }
  youtubeFrame.hidden=true;
  if(youtubeFrame.src!=='about:blank') youtubeFrame.src='about:blank';
}
const ytInput=document.querySelector('#yt-url');
ytInput.addEventListener('input',()=>ytInput.setCustomValidity(''));
document.querySelector('#yt-tools').addEventListener('submit',event=>{
  event.preventDefault();
  const url=new URL(ytInput.value);
  const parts=url.pathname.split('/');
  const host=url.hostname.replace(/^(www|m|music)\./,'');
  const id=host==='youtu.be'?parts[1]:host==='youtube.com'?
    (parts[1]==='watch'?url.searchParams.get('v'):['shorts','live','embed'].includes(parts[1])?parts[2]:''):'';
  if(!/^[A-Za-z0-9_-]{11}$/.test(id||'')){
    ytInput.setCustomValidity('Geçerli bir YouTube video bağlantısı gir.');
    ytInput.reportValidity();
    return;
  }
  selectChannel(youtubeChannel);
  youtubeFrame.hidden=false;
  youtubeFrame.src='https://www.youtube.com/embed/'+id+'?playsinline=1&autoplay=1&enablejsapi=1&origin='+encodeURIComponent(location.origin);
  videoKey=id;
  watchSponsors();
  channelMeta.textContent='YouTube • '+id;
  playerCard.scrollIntoView({block:'center'});
});

function selectAdjacentChannel(direction) {
  const playableChannels = getPlayableChannels();
  if (!playableChannels.length) {
    setSignal('No streams');
    return;
  }

  let currentIndex = playableChannels.findIndex((channel) => channel.name === state.selectedChannel?.name);
  if(currentIndex<0 && direction<0) currentIndex=0;
  const nextIndex = (currentIndex + direction + playableChannels.length) % playableChannels.length;
  selectChannel(playableChannels[nextIndex]);
}

function adjustPlayerVolume(delta) {
  player.muted = false;
  player.volume = Math.min(1, Math.max(0, player.volume + delta));
  setSignal(`Volume ${Math.round(player.volume * 100)}%`);
}

function syncFullscreenState() {
  const isFullscreen = document.fullscreenElement === playerCard;
  playerCard.classList.toggle('is-fullscreen', isFullscreen);
  fullscreenButton.textContent = isFullscreen ? '⛶ Exit full screen' : '⛶ Full screen';
  fullscreenButton.setAttribute('aria-pressed', String(isFullscreen));
}

async function togglePlayerFullscreen() {
  try {
    if (document.fullscreenElement) {
      await document.exitFullscreen();
      return;
    }
    await playerCard.requestFullscreen();
  } catch (error) {
    playerCard.classList.toggle('is-fullscreen');
    const isFullscreen = playerCard.classList.contains('is-fullscreen');
    fullscreenButton.textContent = isFullscreen ? '⛶ Exit full screen' : '⛶ Full screen';
    fullscreenButton.setAttribute('aria-pressed', String(isFullscreen));
  }
}
function selectChannel(channel) {
  if (matchMedia('(max-width:980px)').matches) playerCard.scrollIntoView({block:'center'});
  state.selectedChannel = channel;
  playerTitle.textContent = channel.name;
  document.querySelector('#official-tv8').hidden = station(channel.name) !== 'tv8';
  toggleYoutubePanel(channel);
  const streamStatus = channel.type === 'youtube' ? '@GameXOS • YouTube' : channel.source ? `Stream source${channel.sourceLabel ? ` from ${channel.sourceLabel}` : ''}` : 'Paste, import, or fetch an official/public stream URL to watch.';
  channelMeta.textContent = `${channel.category} • ${channel.language} • ${streamStatus}`;
  favoriteButton.disabled = false;
  favoriteButton.setAttribute('aria-pressed', String(state.favorites.has(channel.name)));
  favoriteButton.textContent = state.favorites.has(channel.name) ? '★ Favorite' : '☆ Favorite';
  if (channel.type === 'youtube') { clearPlayer(); playerEmpty.classList.add('is-hidden'); setSignal(navigator.onLine ? 'YouTube ready' : 'Offline'); }
  else if (channel.source) { setSignal('Connecting'); playSource(channel.source); playerEmpty.classList.add('is-hidden'); }
  else { clearPlayer(); playerEmpty.classList.remove('is-hidden'); setSignal('Needs URL'); }
  channelList.querySelector('.is-selected')?.classList.remove('is-selected');
  channelList.querySelector('[data-name="'+CSS.escape(channel.name)+'"]')?.classList.add('is-selected');
}
function upsertChannel(channel) {
  if(country!=='tr')switchCountry('tr');
  const existingIndex = state.channels.findIndex((item) => item.name === channel.name);
  if (existingIndex >= 0) { state.channels[existingIndex] = { ...state.channels[existingIndex], ...channel }; return state.channels[existingIndex]; }
  state.channels.unshift(channel);
  return channel;
}
function getM3UAttribute(line, attribute) {
  const quoted = line.match(new RegExp(`${attribute}="([^"]+)"`, 'i'));
  if (quoted) return quoted[1];
  const unquoted = line.match(new RegExp(`${attribute}=([^\\s,]+)`, 'i'));
  return unquoted?.[1] || '';
}
function parseM3U(text, defaults = {}) {
  const lines = text.split(/\r?\n/).map((line) => line.trim()).filter(Boolean);
  const imported = [];
  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index];
    if (!line.startsWith('#EXTINF')) continue;
    const name = line.split(',').pop()?.trim() || `Imported channel ${imported.length + 1}`;
    const groupTitle = getM3UAttribute(line, 'group-title');
    const logo = getM3UAttribute(line, 'tvg-logo');
    let source = '';
    for (let sourceIndex = index + 1; sourceIndex < lines.length; sourceIndex += 1) {
      if (lines[sourceIndex].startsWith('#EXTINF')) break;
      if (lines[sourceIndex].startsWith('#')) continue;
      source = lines[sourceIndex];
      break;
    }
    if (source) imported.push({ name, category: groupTitle || defaults.category || 'Imported', language: defaults.language || 'Playlist', logo, source, note: defaults.note || 'Imported legal stream', sourceLabel: defaults.sourceLabel || 'M3U playlist' });
  }
  return imported;
}
searchInput.addEventListener('input', (event) => { state.query = event.target.value; renderChannels(); });
chips.forEach((chip) => chip.addEventListener('click', () => { chips.forEach((item) => item.classList.remove('is-active')); chip.classList.add('is-active'); state.filter = chip.dataset.filter; renderChannels(); }));
streamForm.addEventListener('submit', (event) => { event.preventDefault(); const channel = upsertChannel({ name: streamName.value.trim() || 'Custom live stream', category: 'Imported', language: 'Custom', source: streamUrl.value.trim(), note: 'Manual stream URL' }); renderChannels(); selectChannel(channel); streamForm.reset(); });
const catalogKey = 'tr-catalog-v1';
let lastCatalog = '';
function station(name) {
  const key = normalize(name.split(' (')[0]).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i').replace(/[^a-z0-9]/g,'').replace(/sd$/,'');
  return ({haberturktv:'haberturk',flashhabertv:'flashhaber',kanal24:'24tv'})[key] || key;
}
function mergePublic(rows) {
  if (!Array.isArray(rows) || !rows.length || !rows.every(r=>Array.isArray(r)&&r.length===3&&r.every(v=>typeof v==='string')&&/^https?:\/\//.test(r[1]))) return false;
  const serialized = JSON.stringify(rows);
  if (serialized === lastCatalog) return true;
  const channels = state.channels.filter(c=>!c.publicRow);
  const originals = new Map(channels.slice().reverse().map(c=>[station(c.name),c]));
  const names = new Map(channels.map(c=>[c.name,c]));
  for (const [name,source,category] of rows) {
    const original = originals.get(station(name));
    if (original && (!original.source || original.fromDirectory) && source.startsWith('https:')) {
      Object.assign(original,{source,fromDirectory:true,note:'Public stream'});
    }
    if(station(name)==='24tv' && source.startsWith('https:')){
      const alias=names.get('Kanal 24');
      if(alias && !alias.source) Object.assign(alias,{source,note:'24 TV'});
    }
    if (!names.has(name)) {
      const channel={name,source,category,language:'Turkish',publicRow:true,note:source.startsWith('https:')?'IPTV-Org':'HTTP • browser may block'};
      channels.push(channel);
      names.set(name,channel);
    }
  }
  state.channels=channels;
  if(state.selectedChannel?.publicRow) state.selectedChannel=names.get(state.selectedChannel.name)||state.selectedChannel;
  lastCatalog=serialized;
  if(country==='tr')renderChannels();
  return true;
}
const countryButtons = document.querySelectorAll('[data-country]');
const pending = new Set();
function directory(code,rows){
  const unique=new Map();
  for(const [name,source,category] of rows){
    if(!/^https:\/\//i.test(source)||/adult|xxx|casino|betting|gambling|poker|erotic/i.test(name+' '+category)||unique.has(name))continue;
    unique.set(name,{name:name+' · '+countries[code],source,category,language:countries[code],note:'IPTV-Org',sourceLabel:'IPTV-Org'});
  }
  if(!unique.size) throw new Error('Empty playlist');
  catalogs.set(code,[...unique.values()]);
}
function status(){
  remotePlaylistButton.disabled=pending.has(country);
  remotePlaylistStatus.textContent=countries[country]+' · '+currentList().length+' kanal'+(pending.has(country)?' · Yükleniyor…':'');
}
async function foreign(code,refresh){
  if(pending.has(code))return;
  pending.add(code);
  status();
  const controller=new AbortController();
  const timeout=setTimeout(()=>controller.abort(),8000);
  try{
    const url=refresh?'https://iptv-org.github.io/iptv/countries/'+code+'.m3u':'assets/'+code+'.json';
    const response=await fetch(url,{signal:controller.signal});
    if(!response.ok)throw new Error();
    const rows=refresh?parseM3U(await response.text()).map(c=>[c.name,c.source,c.category]):await response.json();
    directory(code,rows);
    if(country===code)renderChannels();
  }catch{
    if(country===code) setSignal('Liste yüklenemedi');
  }finally{
    clearTimeout(timeout);
    pending.delete(code);
    status();
  }
}
function switchCountry(code){
  country=code;
  countryButtons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.country===code)));
  searchInput.value=state.query='';
  state.filter='all';
  chips.forEach(b=>{b.classList.toggle('is-active',b.dataset.filter==='all');b.hidden=code!=='tr' && ['National','Local','YouTube'].includes(b.dataset.filter);});
  searchInput.placeholder=countries[code]+' kanallarında ara';
  renderChannels();
  status();
  if(code!=='tr'&&!catalogs.has(code))foreign(code,false);
}
countryButtons.forEach(b=>b.onclick=()=>switchCountry(b.dataset.country));
async function loadRemotePlaylists() {
  if(country!=='tr')return foreign(country,true);
  if (remotePlaylistButton.disabled) return;
  pending.add('tr');
  remotePlaylistButton.disabled=true;
  remotePlaylistStatus.textContent='Channels ready • checking for updates…';
  const controller=new AbortController();
  const timer=setTimeout(()=>controller.abort(),6500);
  try {
    const response=await fetch(remotePlaylists[0].url,{signal:controller.signal,cache:'no-cache'});
    if(!response.ok) throw new Error();
    const rows=parseM3U(await response.text(),{category:'Internet TV'}).map(c=>[c.name,c.source,c.category]);
    if(!mergePublic(rows)) throw new Error();
    try{localStorage.setItem(catalogKey,lastCatalog);}catch{}
    remotePlaylistStatus.textContent=rows.length+' public entries • updated';
  } catch {
    remotePlaylistStatus.textContent='Refresh unavailable • existing list retained';
  } finally { clearTimeout(timer);pending.delete('tr');status(); }
}
fallback.onclick=()=>selectChannel(state.selectedChannel);
document.querySelector('#tv8-inline').onclick=()=>{
  if(country!=='tr')switchCountry('tr');
  selectChannel(state.channels.find(c=>c.name==='TV8'));
  playerCard.scrollIntoView({block:'center'});
};
player.addEventListener('playing',()=>{clearTimeout(startupTimer);fallback.hidden=true;setSignal('Live');});
playlistForm.addEventListener('submit', async (event) => {
  event.preventDefault();
  const file = playlistFile.files?.[0];
  if (!file) { setSignal('Choose file'); return; }
  const imported = parseM3U(await file.text());
  imported.forEach(upsertChannel);
  renderChannels();
  setSignal(imported.length ? `${imported.length} added` : 'No streams found');
  if (imported[0]) selectChannel(imported[0]);
  playlistForm.reset();
});
remotePlaylistButton.addEventListener('click', loadRemotePlaylists);
previousChannelButton.addEventListener('click', () => selectAdjacentChannel(-1));
nextChannelButton.addEventListener('click', () => selectAdjacentChannel(1));
volumeUpButton.addEventListener('click', () => adjustPlayerVolume(0.1));
volumeDownButton.addEventListener('click', () => adjustPlayerVolume(-0.1));
fullscreenButton.addEventListener('click', togglePlayerFullscreen);
document.addEventListener('fullscreenchange', syncFullscreenState);
window.turksatPlayerControls = {
  nextChannel: () => selectAdjacentChannel(1),
  previousChannel: () => selectAdjacentChannel(-1),
  volumeUp: () => adjustPlayerVolume(0.1),
  volumeDown: () => adjustPlayerVolume(-0.1),
  toggleFullscreen: togglePlayerFullscreen
};
favoriteButton.addEventListener('click', () => {
  if (!state.selectedChannel) return;
  if (state.favorites.has(state.selectedChannel.name)) state.favorites.delete(state.selectedChannel.name); else state.favorites.add(state.selectedChannel.name);
  localStorage.setItem('turksatFavorites', JSON.stringify([...state.favorites]));
  const active=state.favorites.has(state.selectedChannel.name);
  favoriteButton.setAttribute('aria-pressed',String(active));
  favoriteButton.textContent=active?'★ Favorite':'☆ Favorite';
});
player.addEventListener('error', () => {
  if (player.error && !hlsInstance && player.hasAttribute('src')) {
    if(nativeFailure) return nativeFailure();
    failedPlayback(player.error.code === 4 ? 'Tarayıcı TV8 canlı yayın kaynağını açamadı. Resmî yayın bağlantısını kullanabilirsin.' : undefined);
  }
});
favoriteButton.disabled = true;
let saved;
try{saved=JSON.parse(localStorage.getItem(catalogKey));}catch{}
if(!mergePublic(saved)&&!mergePublic(window.trSnapshot))renderChannels();
loadRemotePlaylists();

function armBootGlitchAudio() {
  const bootScreen = document.querySelector('.boot-screen');
  const audioButton = document.querySelector('.boot-audio-button');
  if (!bootScreen || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    audioButton?.remove();
    return;
  }

  let started = false;
  const startAudio = async () => {
    if (started) return;
    started = true;
    audioButton?.classList.add('is-playing');
    audioButton && (audioButton.textContent = 'GLITCH AUDIO ON');
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (!AudioContext) return;
    const context = new AudioContext();

    try {
      await context.resume();
    } catch (error) {
      started = false;
      audioButton && (audioButton.textContent = 'TAP TO ENABLE AUDIO');
      return;
    }

    const master = context.createGain();
    master.gain.value = 0.07;
    master.connect(context.destination);

    const scheduleTone = (time, frequency, duration, type = 'square', gain = 0.12) => {
      const oscillator = context.createOscillator();
      const envelope = context.createGain();
      oscillator.type = type;
      oscillator.frequency.setValueAtTime(frequency, time);
      oscillator.frequency.exponentialRampToValueAtTime(Math.max(30, frequency * 0.32), time + duration);
      envelope.gain.setValueAtTime(0.0001, time);
      envelope.gain.exponentialRampToValueAtTime(gain, time + 0.015);
      envelope.gain.exponentialRampToValueAtTime(0.0001, time + duration);
      oscillator.connect(envelope);
      envelope.connect(master);
      oscillator.start(time);
      oscillator.stop(time + duration + 0.04);
    };

    const now = context.currentTime + 0.04;
    [0, 0.11, 0.24, 0.38, 5.1, 5.22, 5.34, 7.7, 7.82, 10.8, 11.05].forEach((offset, index) => {
      scheduleTone(now + offset, index % 2 ? 960 : 1450, index > 6 ? 0.18 : 0.09, index % 3 ? 'sawtooth' : 'square');
    });
    scheduleTone(now + 5.55, 170, 0.75, 'sawtooth', 0.15);
    scheduleTone(now + 8.05, 78, 0.55, 'square', 0.14);
    scheduleTone(now + 12.1, 520, 0.4, 'triangle', 0.1);
    window.setTimeout(() => context.close(), 14500);
  };

  const tryAutoplay = () => {
    startAudio().catch(() => {
      started = false;
      audioButton && (audioButton.textContent = 'TAP TO ENABLE AUDIO');
    });
  };

  audioButton?.addEventListener('click', startAudio, { once: true });
  bootScreen.addEventListener('pointerdown', startAudio, { once: true });
  window.addEventListener('keydown', startAudio, { once: true });
  window.addEventListener('load', tryAutoplay, { once: true });
}

if(location.search.includes('intro=1')){
  document.querySelector('.boot-screen').hidden=false;
  armBootGlitchAudio();
}
