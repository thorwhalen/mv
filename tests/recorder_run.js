// Runs the script of a recorder page on pretended browser objects, and prints what the page
// shows after each step. Usage: node recorder_run.js <video_recorder.js or audio_recorder.js>
const fs = require('fs');
const vm = require('vm');

const element = () => ({
  classList: { add() {}, remove() {} }, play: async () => {}, textContent: '', disabled: false,
});
const elements = { audioPreview: null };  // the audio page has no such element
const openTracks = new Set();
const timers = [];    // segments end when the last of these is called
const segments = [];  // the camera of each
const urls = [];
let refusesFrontCamera = false;
let refusesUploads = false;
let canRecord = true;

class MediaRecorder {
  static isTypeSupported() { return true; }
  constructor(stream) {
    if (!canRecord) throw new Error('mimeType not supported');
    this.stream = stream;
    this.state = 'inactive';
  }
  start() { this.state = 'recording'; segments.push(this.stream.facingMode); }
  stop() { this.state = 'inactive'; this.onstop(); }
}

async function getUserMedia({ video }) {
  await null;
  if (openTracks.size) throw new Error('the device is in use');
  if (refusesFrontCamera && video.facingMode === 'user') throw new Error('no front camera');
  const track = { stop: () => openTracks.delete(track) };
  openTracks.add(track);
  return { facingMode: video.facingMode, getTracks: () => [track] };
}

async function fetch(url) {
  urls.push(url);
  return refusesUploads
    ? { ok: false, json: async () => ({ detail: 'the disk is full' }) }
    : { ok: true, json: async () => ({ path: 'saved' }) };
}

vm.runInNewContext(fs.readFileSync(process.argv[2], 'utf8'), {
  console: { log() {} }, Date, Error, MediaRecorder, fetch, space: 'a?b',
  Blob: class { size = 0; },
  FormData: class { append() {} },
  document: { getElementById: id => (id in elements ? elements[id] : (elements[id] = element())) },
  setTimeout: callback => timers.push(callback),
  navigator: { mediaDevices: { getUserMedia } },
});

const { toggle, recordToggle, status } = elements;
const shown = {};

// Do something, let the page settle, and note what it shows then
async function step(name, action) {
  action();
  await new Promise(resolve => setTimeout(resolve, 5));
  shown[name] = {
    status: status.textContent, button: recordToggle.textContent,
    disabled: recordToggle.disabled, open: openTracks.size,
  };
}
const press = button => () => { if (!button.disabled) button.onclick(); };
const endSegment = () => timers.pop()();

(async () => {
  await step('started', () => { press(recordToggle)(); press(recordToggle)(); });
  if (toggle) {
    await step('front', press(toggle));
    await step('back', press(toggle));
    refusesFrontCamera = true;
    await step('no front camera', press(toggle));
    refusesFrontCamera = false;
    await step('started again', press(recordToggle));
  }
  refusesUploads = true;
  await step('segment refused', endSegment);
  refusesUploads = false;
  await step('segment saved', endSegment);
  refusesUploads = true;
  press(recordToggle)();
  await step('stopped, last segment refused', endSegment);
  await step('started after that', press(recordToggle));
  canRecord = false;
  await step('recorder fails later', endSegment);
  await step('recorder fails at once', press(recordToggle));
  console.log(JSON.stringify({ shown, segments, urls }));
})();
