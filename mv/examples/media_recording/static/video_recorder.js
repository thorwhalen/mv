// static/video_recorder.js

let mediaStream       = null;
let isRecording       = false;
let currentRecorder   = null;
let currentSessionId  = null;
const CHUNK_DURATION_MS = 5000;   // adjust chunk size here

const preview      = document.getElementById('preview');
const toggleButton = document.getElementById('toggle');
const recordToggleButton = document.getElementById('recordToggle');
const statusDiv    = document.getElementById('status');

let useFront = false;        // the camera asked for
let streamIsFront = false;   // the camera that mediaStream comes from

let whyNotSaved = '';  // what kept the latest segment from being saved, if anything

function updateStatus(msg) {
  if (whyNotSaved) msg += ` (The last segment was not saved: ${whyNotSaved})`;
  statusDiv.textContent = msg;
  console.log(msg);
}

// Toggle front/back camera
toggleButton.onclick = () => {
  useFront = !useFront;
  toggleButton.textContent = useFront
    ? 'Use Back Camera'
    : 'Use Front Camera';
  updateStatus(`Next segments will use the ${useFront ? 'front' : 'back'} camera.`);
  // While recording, end the current segment now: the next one starts with the other camera
  if (isRecording && currentRecorder && currentRecorder.state !== 'inactive') {
    currentRecorder.stop();
  }
};

// Open the camera asked for, and show it. The old stream is stopped first, since a phone
// may refuse to open one camera while the other is in use.
async function startStream() {
  cleanupStream();
  const front = useFront;
  mediaStream = await navigator.mediaDevices.getUserMedia({
    video: { facingMode: front ? 'user' : 'environment' },
    audio: false
  });
  streamIsFront = front;
  preview.srcObject = mediaStream;
  await preview.play();
}

// Toggle recording state
recordToggleButton.onclick = async () => {
  if (isRecording) {
    // Stop recording
    isRecording = false;
    updateStatus('Will stop after current segment…');
    
    // Visual feedback that stopping is in progress
    recordToggleButton.textContent = 'Stopping...';
    recordToggleButton.classList.remove('recording');
    recordToggleButton.classList.add('stopping');
    recordToggleButton.disabled = true;
  } else {
    // Start recording
    whyNotSaved = '';
    recordToggleButton.disabled = true;  // until it can stop what it starts
    updateStatus('Requesting camera access…');
    try {
      await startStream();
      
      // Generate session ID in YYMMDD_HHMMSS format
      const now = new Date();
      currentSessionId = now.toISOString()
        .replace(/[-:]/g, '')
        .replace(/T/, '_')
        .replace(/\..+/, '')
        .slice(2); // Get YYMMDD_HHMMSS format
      
      updateStatus(`Camera ready. Beginning session ${currentSessionId}…`);

      isRecording = true;
      recordToggleButton.disabled = false;
      recordToggleButton.textContent = 'Stop Recording';
      recordToggleButton.classList.add('recording');

      continueRecording();
    } catch (err) {
      showStopped(`Error accessing camera: ${err.message}`);
    }
  }
};

// Release the camera, and get the page ready for another recording
function showStopped(msg) {
  cleanupStream();
  recordToggleButton.textContent = 'Start Recording';
  recordToggleButton.classList.remove('recording');
  recordToggleButton.classList.remove('stopping');
  recordToggleButton.disabled = false;
  updateStatus(msg);
}

// Record the next segment, or end the recording when that fails
async function continueRecording() {
  try {
    await recordNextSegment();
  } catch (err) {
    isRecording = false;
    showStopped(`Recording stopped. Error: ${err.message}`);
  }
}

// Record one segment, then upload and recurse
async function recordNextSegment() {
  while (isRecording && streamIsFront !== useFront) {  // the button was pressed
    await startStream();
  }

  if (!isRecording) {
    showStopped('Recording fully stopped.');
    return;
  }

  const recorder = new MediaRecorder(mediaStream, { mimeType: 'video/webm; codecs=vp8' });
  currentRecorder = recorder;
  const chunks = [];
  const startTs = new Date().toISOString();  // mark beginning

  recorder.ondataavailable = e => {
    if (e.data && e.data.size > 0) chunks.push(e.data);
  };

  recorder.onstop = async () => {
    const endTs = new Date().toISOString();  // mark end
    const blob = new Blob(chunks, { type: 'video/webm' });
    const safeStartTs = startTs.replace(/[:.\-]/g,'');
    const safeEndTs = endTs.replace(/[:.\-]/g,'');
    const filename = `${safeStartTs}_${safeEndTs}.webm`;
    updateStatus(`Uploading segment ${filename} (${(blob.size/1024).toFixed(1)}KB)…`);

    try {
      const form = new FormData();
      form.append('file', blob, filename);
      form.append('start_ts', startTs);
      form.append('end_ts', endTs);
      form.append('session', currentSessionId);
      const res = await fetch(`/upload_chunk/${encodeURIComponent(space)}`, {
        method: 'POST',
        body: form
      });
      const info = await res.json();
      if (!res.ok) throw new Error(info.detail);
      whyNotSaved = '';
      updateStatus(`Saved: ${info.path}`);
    } catch (err) {
      whyNotSaved = err.message;
    }

    // proceed to the next segment immediately
    continueRecording();
  };

  recorder.start();  // no timeslice → full segment on stop
  updateStatus(`Recording segment for ${CHUNK_DURATION_MS/1000}s…`);

  // schedule stop of this segment
  setTimeout(() => {
    if (recorder.state !== 'inactive') recorder.stop();
  }, CHUNK_DURATION_MS);
}

// Release camera when done
function cleanupStream() {
  if (mediaStream) {
    mediaStream.getTracks().forEach(t => t.stop());
    mediaStream = null;
  }
}

// Initialize UI
toggleButton.textContent = 'Use Front Camera';
updateStatus("Ready. Click 'Start Recording' to begin.");