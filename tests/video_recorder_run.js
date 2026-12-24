// Runs the page's video_recorder.js on pretended browser objects, and prints which camera
// each recorded segment came from. Usage: node video_recorder_run.js video_recorder.js
const fs = require('fs');
const vm = require('vm');

const element = () => ({
  classList: { add() {}, remove() {} }, play: async () => {}, textContent: '',
});
const elements = {};
const openTracks = new Set();
let refusesFrontCamera = false;
const segments = [];

class MediaRecorder {
  constructor(stream) { this.stream = stream; this.state = 'inactive'; }
  start() { this.state = 'recording'; segments.push(this.stream.facingMode); }
  stop() { this.state = 'inactive'; this.onstop(); }
}

const page = {
  console: { log() {} }, Date, Error, MediaRecorder, space: 'test',
  Blob: class { size = 0; },
  FormData: class { append() {} },
  document: { getElementById: id => (elements[id] ??= element()) },
  fetch: async () => ({ json: async () => ({ path: 'saved' }) }),
  setTimeout: () => {},  // no segment ends by itself here
  navigator: { mediaDevices: { getUserMedia: async ({ video: { facingMode } }) => {
    if (openTracks.size) throw new Error('another camera is in use');
    if (refusesFrontCamera && facingMode === 'user') throw new Error('no front camera');
    const track = { stop: () => openTracks.delete(track) };
    openTracks.add(track);
    return { facingMode, getTracks: () => [track] };
  } } },
};
vm.runInNewContext(fs.readFileSync(process.argv[2], 'utf8'), page);

const settled = () => new Promise(resolve => setImmediate(resolve));

(async () => {
  const { toggle, recordToggle } = elements;
  await recordToggle.onclick(); await settled();
  toggle.onclick(); await settled();
  toggle.onclick(); await settled();
  refusesFrontCamera = true;
  toggle.onclick(); await settled();
  console.log(JSON.stringify({
    segments, camerasLeftOpen: openTracks.size,
    status: elements.status.textContent, button: recordToggle.textContent,
  }));
})();
