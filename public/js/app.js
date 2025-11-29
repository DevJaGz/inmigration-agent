import { startAudioPlayerWorklet } from './audio-player.js';
import { startAudioRecorderWorklet } from './audio-recorder.js';

let websocket = null;
let audioPlayerNode;
let audioPlayerContext;
let audioRecorderNode;
let audioRecorderContext;
let micStream;
let isAudio = true;

const connectButton = document.getElementById('connectButton');

const MESSAGE_TYPE = {
  AUDIO_B64: 'AUDIO_B64',
  IMAGE_B64: 'IMAGE_B64',
  MARKER: 'MARKER',
  TEXT: 'TEXT',
};

connectButton.addEventListener('click', () => {
  console.log('Connect button clicked');
  connectWebsocket();
  startAudio();
});

function startAudio() {

  startAudioPlayerWorklet().then(([node, ctx]) => {
    audioPlayerNode = node;
    audioPlayerContext = ctx;
  });

  startAudioRecorderWorklet(audioRecorderHandler).then(
    ([node, ctx, stream]) => {
      audioRecorderNode = node;
      audioRecorderContext = ctx;
      micStream = stream;
    },
  );
}

function connectWebsocket() {
  console.log('WebSocket connecting...');
  websocket = new WebSocket(
    `ws://${window.location.host}/test-user/${crypto.randomUUID()}`,
  );
  websocket.onopen = function () {
    console.log('WebSocket connection opened.');
    connectButton.classList.add('listening');
    connectButton.setAttribute('disabled', true);
  };
  websocket.onmessage = function (event) {
    // Parse the incoming ADK Event
    const adkEvent = JSON.parse(event.data);
    console.log('[AGENT TO CLIENT] ', adkEvent);
    if (adkEvent.type === MESSAGE_TYPE.AUDIO_B64) {
      audioPlayerNode.port.postMessage(base64ToArray(adkEvent.audio));
    }
    if (adkEvent.type === MESSAGE_TYPE.MARKER) {
      audioPlayerNode.port.postMessage({ command: 'endOfAudio' });
    }
  };
}


function base64ToArray(base64) {
  // Convert base64url to standard base64
  // Replace URL-safe characters: - with +, _ with /
  let standardBase64 = base64.replace(/-/g, '+').replace(/_/g, '/');

  // Add padding if needed
  while (standardBase64.length % 4) {
    standardBase64 += '=';
  }

  const binaryString = window.atob(standardBase64);
  const len = binaryString.length;
  const bytes = new Uint8Array(len);
  for (let i = 0; i < len; i++) {
    bytes[i] = binaryString.charCodeAt(i);
  }
  return bytes.buffer;
}

function audioRecorderHandler(pcmData) {
  if (websocket && websocket.readyState === WebSocket.OPEN && isAudio) {
    // Send audio as binary WebSocket frame (more efficient than base64 JSON)
    websocket.send(pcmData);
    console.log("[CLIENT TO AGENT] Sent audio chunk: %s bytes", pcmData.byteLength);

    // Log to console panel (optional, can be noisy with frequent audio chunks)
    // addConsoleEntry('outgoing', `Audio chunk: ${pcmData.byteLength} bytes`);
  }
}