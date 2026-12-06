"""Worked example: storyboard beats for the three walkie-agent video cuts (2026-09-14).

Rendered by the storyboard skill (gutils, linked at ~/.claude/skills/storyboard):

    python3 ~/.claude/skills/storyboard/scripts/render.py tools/storyboard_beats.py --out docs/video-storyboard-grid.html
    python3 ~/.claude/skills/storyboard/scripts/frames.py tools/storyboard_beats.py --outdir recordings/animatics/frames

The beats mirror docs/video-storyboards.md. Change a beat there first, then here.
"""
import os
import sys

sys.path.insert(0, os.path.expanduser(os.environ.get('STORYBOARD_SKILL', '~/.claude/skills/storyboard/scripts')))
from sblib import *  # noqa: E402,F401,F403

TITLE = 'walkie-agent: storyboards'
LEDE = ('Three cuts, thirty five panels, six to a page. Crude on purpose: the sketch says what is in frame, '
        'the three lines under it say what the shot does, what is heard, and what text lands. Scripts and scene '
        'tables are in <code>docs/video-storyboards.md</code>; this is the visual half. Print landscape.')


def add(cut, *args):
    cut.append(beat(*args))


# ------------------------------------------------------------- composite scenes

def pipeline(y=95, small=False):
    """Handheld ~RF~ base -> AIOC -> laptop -> cloud, on one row."""
    out = radio(20, y - 30, 0.8, 'red', rays=False)
    out += radio(80, y - 30, 0.8, 'yel', rays=False)
    out += rf(28, y - 52, 88, y - 52)
    out += usb_plug(122, y - 18, 0.8)
    out += cable([(104, y), (112, y + 6), (116, y - 6)])
    out += arrow(160, y - 8, 178, y - 8)
    out += laptop(182, y + 8, 46)
    out += arrow(236, y - 8, 256, y - 8)
    out += cloud(258, y - 30, 0.9)
    if not small:
        out += txt(32, y + 46, 'handheld', 7, 'middle')
        out += txt(92, y + 46, 'base', 7, 'middle')
        out += txt(135, y + 46, 'AIOC', 7, 'middle')
        out += txt(205, y + 46, 'radiobridge.py', 7, 'middle', 'mono')
        out += txt(284, y + 46, 'Deepgram', 7, 'middle')
        out += txt(58, y - 60, '462 MHz', 7, 'middle')
        out += txt(246, y - 16, 'wss', 6, 'middle', 'mono')
    return out


def hardware_topdown():
    out = '<rect x="10" y="10" width="300" height="160" rx="3" class="thin"/>'
    out += radio(40, 45, 1.1) + radio(90, 45, 1.1)
    out += txt(57, 130, 'TD-V2', 8, 'middle') + txt(107, 130, 'TD-V2', 8, 'middle')
    out += usb_plug(150, 60, 1.2) + txt(170, 100, 'AIOC', 8, 'middle')
    out += cable([(140, 71), (128, 100), (160, 120), (190, 150), (230, 120)])
    out += txt(190, 160, 'USB-C (data!)', 8, 'middle')
    out += laptop(230, 110, 64) + txt(262, 125, 'Mac', 8, 'middle')
    out += txt(300, 24, 'top-down', 7, 'end', 'txt', 'bold')
    return out


def trace_column():
    rows = ['[ws] Welcome', '-> Settings', '<- SettingsApplied', '-> KeepAlive',
            '<- UserStartedSpeaking', '<- ConversationText', '[tx] key', '<- AgentAudioDone', '[tx] unkey']
    out = terminal(8, 8, 120, 164, rows, 7, 'trace')
    out += '<rect x="136" y="8" width="176" height="164" rx="3" class="body"/>'
    out += '<circle cx="224" cy="50" r="18" class="fill"/>' + txt(224, 82, 'Listening', 9, 'middle')
    out += bubble(146, 96, 100, 24, 'how deep is the...', 7, 'bl')
    out += bubble(196, 132, 108, 24, 'about eleven thousand', 7, 'br')
    out += txt(224, 22, 'demo/index.html', 7, 'middle', 'mono')
    return out


def traps():
    out = '<rect x="8" y="8" width="304" height="50" rx="3" class="thin"/>'
    out += txt(14, 22, '1  AgentAudioDone is not done speaking', 8, 'start', 'txt', 'bold')
    out += '<rect x="20" y="30" width="240" height="14" class="body"/>'
    out += '<rect x="20" y="30" width="144" height="14" class="fill"/>'
    out += '<line x1="164" y1="24" x2="164" y2="50"/>' + txt(164, 56, 'event fires', 6, 'middle')
    out += txt(212, 40, '957 ms still in buffer', 6, 'middle')
    out += '<rect x="8" y="64" width="304" height="50" rx="3" class="thin"/>'
    out += txt(14, 78, '2  Never forward RX while transmitting', 8, 'start', 'txt', 'bold')
    out += radio(30, 84, 0.45, 'red', False) + sound(70, 97, 2, 1, 0.6)
    out += arrow(120, 97, 160, 97) + '<rect x="164" y="86" width="14" height="22" class="fill"/>'
    out += txt(171, 117, 'GATE', 5, 'middle') + xmark(200, 97, 6) + cloud(226, 82, 0.5)
    out += '<rect x="8" y="120" width="304" height="52" rx="3" class="thin"/>'
    out += txt(14, 134, '3  The dead-man timer stays', 8, 'start', 'txt', 'bold')
    out += '<circle cx="40" cy="154" r="12"/><line x1="40" y1="154" x2="40" y2="145"/><line x1="40" y1="154" x2="47" y2="158"/>'
    out += txt(64, 158, 'PTT_MAX_TX_MS: a stuck transmitter jams the channel', 7)
    return out


def wer_table():
    out = '<rect x="8" y="8" width="150" height="164" rx="3" class="body"/>'
    out += txt(83, 22, 'channel simulator', 7, 'middle', 'mono')
    out += '<polyline points="16,120 30,70 44,110 58,60 72,100 86,80 100,115 114,65 128,105 142,90" class="thin"/>'
    out += '<line x1="16" y1="140" x2="150" y2="140"/>'
    out += txt(83, 156, 'strong . fringe . edge', 7, 'middle')
    rows = [('bypass', '0.0%'), ('strong', '1.6%'), ('fringe', '4.8%'), ('edge', '23.8%')]
    out += '<rect x="170" y="30" width="140" height="120" class="thin"/>'
    out += txt(180, 46, 'condition', 8, 'start', 'txt', 'bold') + txt(300, 46, 'WER', 8, 'end', 'txt', 'bold')
    out += '<line x1="170" y1="52" x2="310" y2="52"/>'
    for i, (a, b) in enumerate(rows):
        out += txt(180, 72 + i * 22, a, 9) + txt(300, 72 + i * 22, b, 9, 'end', 'mono')
    return out


def kitchen(phone_lit=False, hip=False, dusk=False):
    out = '<line x1="10" y1="120" x2="200" y2="120"/><rect x="10" y="120" width="190" height="50" class="thin"/>'
    out += '<rect x="220" y="40" width="60" height="70" class="thin"/>'
    if dusk:
        out += '<line x1="220" y1="75" x2="280" y2="75" class="thin"/><circle cx="250" cy="70" r="8" class="thin"/>'
    if phone_lit:
        out += phone(90, 86, 20, 34, False, True)
    else:
        out += phone(90, 92, 34, 20, True)
    out += person(260, 170, 110, 'hip' if hip else 'down')
    return out


def event_card():
    out = '<rect x="70" y="20" width="180" height="140" rx="8" class="body"/>'
    out += '<line x1="70" y1="50" x2="250" y2="50"/>'
    out += txt(160, 41, 'EVENT', 10, 'middle', 'txt', 'bold')
    out += txt(160, 82, 'GARAGE ROOF', 16, 'middle', 'txt', 'bold')
    out += txt(160, 104, 'DAY TWO', 14, 'middle', 'txt', 'bold')
    out += txt(160, 128, 'Sat / Sun . weather permitting', 8, 'middle')
    out += '<rect x="130" y="140" width="60" height="10" class="fill"/>'
    out += '<path d="M150 20 v-10 M170 20 v-10" />'
    return out


# ------------------------------------------------------------- cut A: the technical demo

A = []
add(A, '0:00', 'Cold open: the key',
    hand_radio(120, 45, 1.3, 'red') + bubble(190, 30, 118, 34, 'How many bundles|are on site?', 8, 'bl'),
    'Tight on the handheld. Thumb presses PTT. Red LED. Nothing else in frame.',
    'RADIO Sam: How many bundles of shingles are on site?', 'none')
add(A, '0:08', 'Cold open: the answer',
    hand_radio(120, 45, 1.3, 'yel', thumb=False) + sound(112, 85, 3, -1, 1.1)
    + bubble(190, 30, 118, 34, 'Nine on site. Twelve|come Tuesday morning.', 8, 'bl') + caption('walkie-agent'),
    'Release. Yellow LED. One beat of silence, then the speaker. Hold on the radio.',
    'RADIO agent: Nine bundles on site. Twelve more come Tuesday, eight to twelve.',
    'Title card after the answer, not before.')
add(A, '0:20', 'What this is',
    desk('That is a stock|FRS walkie talkie.|Seventeen dollars.'),
    'Sam to camera at the desk. Both radios and the laptop in frame.',
    'HOST: It just asked a language model a question and got an answer back over the air.', 'none')
add(A, '0:30', 'The signal chain',
    pipeline(),
    'Diagram builds left to right as each part is named. Stays as a corner graphic through 2:30.',
    'HOST: One socket, one bill. My side is one file.',
    'handheld . 462 MHz . base . AIOC . radiobridge.py . wss . Deepgram Voice Agent')
add(A, '0:45', 'The hardware',
    hardware_topdown(),
    'Top-down. Hands place each item as it is named. Cable laid so both ends read.',
    'HOST: Two TD-V2s. This is an AIOC, an STM32 in a two-pin plug. One USB-C cable. It has to carry data.',
    'AIOC, $33 . FCC ID 2AWL3-TDV2 . no soldering')
add(A, '1:35', 'The bridge',
    terminal(8, 8, 200, 164, ['SAMPLE_RATE = 8000', 'SQUELCH_RMS = 400', 'PTT_PREROLL_MS = 250',
                              'PTT_TAIL_MS = 200', 'PTT_MAX_TX_MS = 30000', 'KEEPALIVE_S = 8'], 8, 'radiobridge.py')
    + '<rect x="216" y="8" width="96" height="164" rx="3" class="thin"/>'
    + txt(264, 30, 'four jobs', 8, 'middle', 'txt', 'bold')
    + txt(224, 56, '1 gate RX', 8) + txt(224, 80, '2 stream up', 8) + txt(224, 104, '3 key + play', 8) + txt(224, 128, '4 keepalive', 8),
    'Screen capture, the constants block. Four jobs appear as a side list.',
    'HOST: Gate, stream, key and play, keepalive every eight seconds. 8 kHz both ways.', 'linear16 @ 8000 Hz')
add(A, '2:05', 'The trace column',
    trace_column(),
    'Screen capture of the live page. Frames scroll in the left column as a turn happens.',
    'HOST: When it goes wrong, this is where you learn whether the radio was deaf or the agent was slow.', 'none')
add(A, '2:30', 'Live turns',
    hand_radio(30, 50, 1.0, 'red') + '<rect x="150" y="14" width="160" height="152" rx="3" class="body"/>'
    + bubble(158, 30, 110, 22, 'How deep is the Mariana Trench?', 6, 'bl')
    + bubble(190, 66, 112, 22, 'about eleven thousand meters', 6, 'br')
    + bubble(158, 102, 90, 22, 'Read back K7ABC', 6, 'bl')
    + bubble(190, 136, 112, 22, 'kay seven alpha bravo charlie', 6, 'br'),
    'Split. Radio left, hosted page picture-in-picture right. Two turns back to back.',
    'HOST: Eleven thousand meters, not one one zero zero zero. Identifiers digit by digit, magnitudes as words.',
    'The two prompt lines, side by side.')
add(A, '3:15', 'Something it cannot know',
    terminal(8, 8, 150, 164, ['<- FunctionCallRequest', '   get_background', '   "short delivery"', '-> FunctionCallResponse', '<- ConversationText'], 7, 'trace')
    + '<rect x="176" y="20" width="126" height="140" rx="2" class="body"/>'
    + txt(239, 40, 'roof-project.md', 7, 'middle', 'mono')
    + txt(186, 62, '## Materials on site', 6, 'start', 'mono') + txt(186, 76, '## Deliveries', 6, 'start', 'mono', 'bold')
    + '<rect x="182" y="68" width="114" height="12" class="fill"/>' + txt(186, 96, '## Safety and access', 6, 'start', 'mono')
    + arrow(160, 60, 178, 74),
    'Trace shows the tool call. Cut to the markdown file with the matching section highlighted.',
    'RADIO Sam: What is short on the current delivery? / agent: Ridge cap four feet, drip edge twenty eight.',
    '[turn] rx=1.4s reply=0.9s tx=4.1s keyed=4.6s')
add(A, '4:00', 'Three traps',
    traps(),
    'Three cards, one at a time. Card 1 is a playout bar with the event marker left of the end.',
    'HOST: The event fired with 957 ms of a 2400 ms greeting unplayed. Gate shut during TX. Dead-man stays.',
    '1 . 2 . 3 as numbered cards')
add(A, '5:15', 'What Flux hears',
    wer_table(),
    'Screen: channel simulator with the phrase from the live turn. Table lands row by row.',
    'HOST: Under two percent word error on a strong signal. Falls apart where a human stops understanding you.',
    'bypass 0.0 . strong 1.6 . fringe 4.8 . edge 23.8')
add(A, '5:50', 'Wrap',
    desk(None) + caption('github.com/.../walkie-agent', 40, 9) + caption('Deepgram Voice Agent API docs', 62, 8),
    'Sam to camera. Repo and docs URLs as lower thirds.',
    'HOST: One file, one thirty dollar cable, one API. Tell me what your first failure was. Mine was the USB cable.',
    'repo URL . docs URL')

# ------------------------------------------------------------- cut B: the fun one

B = []
g, ridge = garage(60, 160, 170, 60, 0.45)
add(B, '0:00', 'Cold open: on the roof',
    g + person(ridge[0] + 20, ridge[1] + 14, 44, 'hip', hat=True, harness=True) + txt(20, 30, 'wide, from the yard', 7),
    'Wide from the yard. Sam on the garage roof, harness on. He stops, hand goes to his hip.',
    'none yet. Ambient: shingles, a scraper.', 'none')
add(B, '0:10', 'Cold open: the answer',
    g + person(ridge[0] + 20, ridge[1] + 14, 44, 'radio', hat=True, harness=True)
    + sound(ridge[0] + 34, ridge[1] - 16, 2, 1, 0.7) + bubble(190, 20, 118, 30, 'Nine on site.|Twelve come Tuesday.', 8, 'bl')
    + caption('I left my phone inside.'),
    'Same wide. Radio to mouth, release, the answer carries across the yard. He nods, clips it back.',
    'RADIO Sam: How many bundles do I have on site? / agent: Nine. You need twenty one. Twelve come Tuesday.',
    'Title over the nod.')
add(B, '0:25', 'The event',
    event_card(),
    'Hard cut to a card styled like a race bib. The only graphic with a hard cut in the whole piece.',
    'VO: This weekend I am reshingling the garage. Two days, one roof, one rule.', 'GARAGE ROOF . DAY TWO')
add(B, '0:35', 'The rule',
    kitchen() + '<path d="M100 82 q6 -8 12 0 M104 78 q4 -6 8 0" class="thin"/>'
    + radio(236, 116, 0.5, None) + txt(60, 40, 'phone face down. hand pats it twice.', 7),
    'Kitchen. Phone goes face down on the counter, two pats. Radio comes off the charger, clips on the belt.',
    'VO: The phone stays inside. Anything I need to know, I ask the radio.', 'none')
add(B, '0:50', 'Why not the phone',
    minis([
        ('glove vs glass', phone(60, 16, 34, 56) + '<path d="M110 30 q-14 6 -20 16 l-6 -4 M108 34 q-12 8 -16 20" class="thin"/>' + xmark(77, 44, 10)),
        ('one thumb', hand_radio(56, 12, 0.9, 'red') + check(120, 40, 8)),
        ('the slide', roof_side(10, 20, 130, 40) + phone(60, 28, 14, 22) + arrow(80, 44, 118, 56)),
        ('face unlock', phone(50, 14, 34, 56) + '<circle cx="110" cy="40" r="12"/><path d="M104 46 q6 -6 12 0" class="thin"/>' + xmark(67, 42, 10) + txt(112, 70, 'sweat', 6, 'middle')),
    ]),
    'Three fast gags, one beat each. Glove taps a dead screen. Phone slides two feet to the gutter. Face unlock fails.',
    'VO: Gloves. Gravity. That is a fifteen foot ridge at six in twelve. And one button. Key, ask, release.', 'none')
add(B, '1:20', 'The kit, on the tailgate',
    '<rect x="10" y="30" width="300" height="130" rx="4" class="thin"/>' + txt(30, 22, 'tailgate, top-down', 7)
    + radio(50, 60, 0.9) + radio(95, 60, 0.9) + usb_plug(150, 80, 1.0) + cable([(142, 90), (130, 120), (170, 135), (210, 150), (235, 130)])
    + laptop(236, 130, 56) + txt(60, 132, 'stock', 7, 'middle') + txt(104, 132, 'base', 7, 'middle') + txt(165, 112, 'the plug', 7, 'middle') + txt(264, 148, 'one file', 7, 'middle'),
    'He walks past the truck. Tailgate down. Same top-down as cut A, in the world of the story.',
    'VO: Two cheap radios. This plug is the trick, a sound card and a serial port in a radio connector. One file. It fits in the glove box.',
    'labels appear as each is touched')
add(B, '1:50', 'The day, montage',
    minis([
        ('ladder: walkable?', ladder(60, 78, 66, 10) + person(90, 40, 30, 'radio') + txt(100, 74, '6 in 12', 7)),
        ('dumpster: Wednesday', '<rect x="20" y="40" width="80" height="36" class="body"/><line x1="20" y1="50" x2="100" y2="50"/>' + person(120, 76, 40, 'radio') + txt(60, 66, '12 yd', 7, 'middle')),
        ('garage: which outlet', '<rect x="20" y="30" width="10" height="14"/><rect x="120" y="30" width="10" height="14"/>' + xmark(25, 37, 5) + check(125, 37, 5) + person(70, 76, 44, 'radio') + txt(25, 60, 'east', 6, 'middle') + txt(125, 60, 'north', 6, 'middle')),
        ('gutter, then the weather', roof_side(10, 26, 100, 26) + '<path d="M110 52 q4 8 12 4"/>' + person(130, 76, 34, 'radio') + cloud(20, 6, 0.5)),
    ]),
    'Four spots, four checkable questions. Each is a real place. Cut on the answer, not the question.',
    'RADIO: walkable but tied off / Wednesday / north wall, east is dead / clear the gutter first. Then the weather.',
    'The job sheet scrolls for two seconds at the end.')
add(B, '3:30', 'Everybody hears it',
    g + person(ridge[0] + 20, ridge[1] + 14, 44, 'radio', hat=True, harness=True) + person(30, 160, 56, 'work')
    + radio(44, 128, 0.45, 'yel', False) + sound(60, 140, 2, 1, 0.6) + sound(ridge[0] + 34, ridge[1] - 16, 2, 1, 0.6)
    + arrow(40, 150, 14, 150) + bubble(200, 20, 112, 30, 'Kelley. Close at four,|noon Saturday.', 7, 'bl'),
    'Helper on the ground with their own radio. Sam asks from the roof. Both radios answer. Helper is already walking to the truck.',
    'RADIO Sam: Who is the supplier and when do they close? / VO: It is a channel, not a call. Ask once, everyone hears.', 'none')
add(B, '4:10', 'Gags: say again, the Empire, Maeve',
    minis([
        ('say again', person(40, 76, 50, 'down') + radio(70, 30, 0.5, 'red', False) + '<path d="M50 44 l14 -6" class="thin"/>' + bubble(90, 8, 56, 18, 'say again', 6, 'bl')),
        ('the Roman Empire', person(30, 76, 50, 'down') + bubble(50, 6, 100, 30, 'Economic trouble,|military overreach,|political...', 5, 'bl') + txt(100, 66, 'zzz', 8, 'middle')),
        ('dead-man cuts it', radio(60, 14, 0.9, None) + '<circle cx="76" cy="20" r="3" class="thin"/>' + txt(110, 50, 'red light out.', 7) + txt(110, 62, 'silence.', 7)),
        ('talk to Maeve', radio(30, 14, 0.8, 'yel', False) + bubble(70, 10, 80, 18, 'Handing you to Maeve', 5, 'bl') + bubble(70, 42, 80, 18, 'Hi, this is Maeve.', 5, 'bl')),
    ]),
    "Say again at arm's length, then properly. The Empire lecture until the transmitter drops. Voice handoff.",
    'VO: Thirty seconds and the transmitter cuts, no matter what. Nobody hogs the channel. Not even the model.',
    'The dead-man timer is not optional.')
add(B, '5:00', 'How it works, fast',
    g + laptop(200, 158, 40) + pipeline(60, small=True) + txt(160, 100, 'diagram over the ridge shot', 7, 'middle'),
    'From the ridge, laptop visible on the tailgate below. The diagram overlays for thirty seconds.',
    "VO: One Python file gates the audio, sends it to Deepgram's Voice Agent API, keys the transmitter when the answer comes back.",
    'Claude Haiku . 36 Flux voices . 8 kHz . link below')
add(B, '5:35', 'Button',
    kitchen(phone_lit=True, hip=True, dusk=True) + txt(60, 40, 'dusk. filthy. phone lit up.', 7)
    + bubble(200, 130, 108, 28, 'Noon. It is Saturday.', 7, 'br'),
    'Kitchen, dusk. Phone lights up with notifications. He looks at it, reaches for his hip instead. Turns the phone over, walks out.',
    'RADIO Sam: What time does Kelley close tomorrow? / agent: Noon. It is Saturday.', 'End card. Repo link.')

# ------------------------------------------------------------- cut C: the build log

C = []
add(C, '0:00', 'Cold open: the light',
    radio(130, 40, 2.0, 'yel') + '<path d="M40 150 q10 -4 20 0 t20 0 t20 0" class="thin"/>' + txt(60, 165, 'faint buzz', 7)
    + caption('Five days of dead air'),
    'Bench. Tight on the handheld LED. Yellow, steady, silent. Hold four seconds before any VO.',
    'VO: That light means the radio is receiving a signal. It stayed on like that, with nothing in it, for five days.',
    'Title after the hold.')
add(C, '0:20', 'Where we were: Aug 27',
    desk(None) + terminal(220, 30, 90, 60, ['make test', '40 checks: OK', 'make talk ... ok'], 6)
    + '<rect x="20" y="118" width="40" height="30" class="body"/><line x1="20" y1="128" x2="60" y2="128"/>' + txt(40, 160, 'cable arrives', 7, 'middle')
    + tag('Aug 27', 6, 176),
    'Sam to camera. Green tests on the laptop. A small box on the desk: the AIOC arriving.',
    'HOST: The software already worked. Forty checks green, no hardware. The only thing left was to plug in a radio.',
    'Date stamp bottom left, held for the scene.')
add(C, '0:45', 'Day one: the cable',
    terminal(8, 20, 190, 130, ['$ ls /dev/tty.usbmodem*', 'zsh: no matches found', '', '$ ioreg -p IOUSB | grep Product',
                               '  EarPods, Cam Link, Studio', '  Display, Wave:1, Stream Deck', '  (no STM32)'], 6)
    + usb_plug(230, 60, 1.2) + cable([(222, 71), (240, 110), (270, 130), (300, 150), (305, 120)]) + xmark(262, 112, 9)
    + tag('RE-ENACTMENT') + tag('Aug 28', 6, 176),
    'AIOC plugged in. Terminal returns nothing. The ioreg list has every device on the bus except the one we want.',
    'VO: Plugged in, and nothing. The cable was charge only. Absence from the bus is cable or port, every time.',
    'RE-ENACTMENT label, top left, whole scene.')
add(C, '1:20', 'Day two: carrier, no voice',
    terminal(8, 14, 304, 100, ['[tx] key / [assistant] Radio bridge online. / [tx] unkey',
                               '[turn] rx=none tx=2.40s keyed=2.87s words=5 wpm=125',
                               '[turn] rx=none tx=2.64s keyed=3.10s words=5 wpm=114',
                               '[turn] rx=none tx=3.84s keyed=4.32s words=5 wpm=78'], 6.5, '2026-08-28-first-overair.txt')
    + '<rect x="150" y="60" width="30" height="12" class="fill"/><rect x="150" y="74" width="30" height="12" class="fill"/><rect x="150" y="88" width="30" height="12" class="fill"/>'
    + arrow(200, 140, 175, 100) + txt(204, 150, 'same five words, slower every run', 7)
    + tag('ORIGINAL CAPTURE') + tag('Aug 28', 6, 176),
    'The actual capture file scrolling. The three tx times get highlighted in turn.',
    'VO: The base keys. The handheld plays dead air. I wrote down that PTT works. Half right, and the wrong half.',
    'ORIGINAL CAPTURE label.')
add(C, '1:50', 'Dead air, three feet apart',
    radio(60, 50, 1.4, 'red') + radio(200, 50, 1.4, 'yel') + rf(74, 12, 214, 12, 3, 10)
    + txt(81, 160, 'DESK keys', 8, 'middle') + txt(221, 160, 'HAND hears buzz', 8, 'middle')
    + '<path d="M255 100 q4 -3 8 0 t8 0 t8 0" class="thin"/>',
    'Both radios on the bench. Red on the base, yellow on the handheld, nothing in it.',
    'VO: Also in that capture: the same greeting took longer each run. Keep that in your pocket.', 'none')
add(C, '2:20', 'The dead ends, rhythm cut',
    minis([
        ('level sweep, 625x', '<line x1="20" y1="40" x2="130" y2="40"/><rect x="30" y="34" width="6" height="12" class="fill"/><rect x="110" y="34" width="6" height="12" class="fill"/>' + arrow(40, 30, 104, 30) + xmark(75, 60, 7)),
        ('gain at unity', '<rect x="20" y="20" width="110" height="40" rx="3" class="body"/><line x1="30" y1="40" x2="120" y2="40"/><rect x="112" y="33" width="8" height="14" class="fill"/>' + txt(75, 54, 'AIOC output  0 dB', 6, 'middle') + xmark(75, 70, 6)),
        ('another sound card', '<rect x="30" y="30" width="60" height="24" rx="3" class="body"/><line x1="90" y1="42" x2="120" y2="42"/>' + xmark(75, 68, 7)),
        ('the mic divider', '<path d="M20 40 h20 l6 -8 l8 16 l8 -16 l8 16 l6 -8 h20 v20 h-8 M20 40 v20"/>' + txt(60, 72, 'R1 / R2 ?', 6) + xmark(110, 40, 7)),
    ]),
    'Four theories, one beat each, no VO between them. Each ends on a scribbled X.',
    'VO (after the fourth): Each one reasonable, testable, wrong. Every one assumed the transmitter was on the air.',
    'Sep 2 date stamp.')
add(C, '3:20', 'The thumb test',
    radio(40, 40, 1.4, None) + '<ellipse cx="34" cy="68" rx="9" ry="14" class="fill"/>' + txt(61, 144, 'thumb on DESK PTT', 7, 'middle')
    + radio(200, 40, 1.4, 'yel') + txt(221, 144, 'HAND: steady', 7, 'middle')
    + '<rect x="20" y="154" width="280" height="8" class="thin"/><rect x="20" y="154" width="280" height="8" class="fill"/>' + txt(160, 172, 'light on for the whole hold', 6, 'middle'),
    "Slow down. Sam holds the base radio's own PTT. Cut to the handheld: yellow, steady, the whole hold. Timeline bar full.",
    'VO: Thumb on the button, the light stays. No audio, because the plug routes the mic away. But the carrier is there.', 'none')
add(C, '3:40', 'make tone',
    terminal(8, 14, 130, 60, ['$ make tone', '[tx] key', '  ... 5.0 s ...', '[tx] unkey'], 7)
    + radio(200, 40, 1.4, None) + '<circle cx="223" cy="48" r="3.5" class="thin"/>' + txt(221, 144, 'HAND: blink, out', 7, 'middle')
    + '<rect x="20" y="154" width="280" height="8" class="thin"/><rect x="20" y="154" width="12" height="8" class="fill"/>' + txt(160, 172, 'light on for 200 ms of 5 s', 6, 'middle'),
    'Software keys it. Handheld light blinks and dies. Timeline bar is a sliver. Terminal still says five seconds.',
    'VO: The terminal says keyed for five seconds. The radio says a fifth of one. That is the whole diagnosis.',
    'The instrument was across the room.')
add(C, '4:20', 'Four states, one keys',
    table(40, 20, ['DTR', 'RTS', 'radio'], [['low', 'low', 'nothing'], ['low', 'high', 'nothing'], ['high', 'high', 'nothing'], ['high', 'low', 'KEYED']],
          [80, 80, 80], 9, highlight=3)
    + tag('tools/ptt_line_test.py', 6, 168),
    'A test script walks both serial lines through four states. Only the last row keys the radio.',
    'VO: The interface keys on DTR. RTS high is an inhibit. The code toggled RTS and never touched DTR.', 'none')
add(C, '4:40', 'One sentence',
    '<rect x="14" y="30" width="292" height="120" rx="3" class="body"/>' + txt(160, 50, 'skuep/AIOC README', 7, 'middle', 'mono')
    + txt(160, 92, 'PTT (Asserted on DTR=1 and RTS=0)', 13, 'middle', 'mono', 'bold')
    + txt(160, 130, 'firmware 1.2.0 and later', 7, 'middle')
    + txt(160, 168, 'every call did the opposite of its name', 8, 'middle'),
    'The README line fills the frame. Only text that does so in the whole cut.',
    'VO: Open raises both lines. Clearing RTS keyed it. Every key un-keyed, every unkey keyed. Transmitting whenever the software thought it was idle.',
    'Then to camera: the dead-man timer was watching the wrong state for five days.')
add(C, '5:10', 'First sound, then a deaf receiver',
    minis([
        ('first tone, 5 full seconds', radio(20, 12, 0.9, 'red', False) + radio(90, 12, 0.9, 'yel', False) + rf(28, -4, 98, -4, 2, 8) + txt(75, 78, 'both steady', 6, 'middle')),
        ('first voice', radio(50, 10, 0.9, 'yel', False) + sound(92, 38, 3, 1, 0.7) + bubble(30, 62, 100, 14, 'Radio bridge online. Go ahead.', 5)),
        ('speech 114, floor 111', '<line x1="16" y1="60" x2="140" y2="60"/><polyline points="16,58 30,56 44,59 58,55 72,58 86,57 100,56 114,58 128,57" class="thin"/>' + txt(78, 20, 'monitor: peak 114  floor 111', 6, 'middle', 'mono') + txt(78, 74, 'no squelch separates these', 6, 'middle')),
        ('hold it closer', person(40, 78, 56, 'radio') + arrow(90, 40, 60, 34) + txt(110, 46, 'mic technique', 6) + txt(110, 58, 'peak 9165', 6, 'start', 'mono')),
    ]),
    'Tone on the air, both LEDs steady. The greeting comes out of the handheld. Then the meter says speech is level with the floor.',
    'VO: First sound, six days after the cable. First voice. Then I asked a question and the bridge printed nothing. The fix: talk into it.',
    'Sep 2 date stamp. ORIGINAL where it exists.')
add(C, '5:40', 'First turn, and the moral',
    hand_radio(40, 40, 1.2, 'yel', thumb=False) + sound(32, 80, 3, -1, 1.0) + person(220, 170, 130, 'down')
    + '<path d="M212 62 q8 8 16 0" class="thin"/>' + txt(236, 40, 'laughing', 7)
    + tag('Sep 2 . first complete turn', 6, 176) + caption('Check the light.', 30, 10),
    'The real footage. Key, ask, release, the reply comes out of the speaker. Sam laughs. Then one line to camera.',
    "HOST: The software's view of a line and the hardware's view are two different things. Only one puts RF on the air.",
    'End card. Repo. Ledger post link when it exists.')

CUTS = [
    ('A', 'The technical demo', '"I put a $17 walkie talkie on a voice agent"  .  6:30  .  YouTube 16:9', A),
    ('B', 'The fun one', '"I left my phone inside. I have a walkie talkie."  .  6:00  .  YouTube 16:9, gags cut to Shorts', B),
    ('C', 'The build log', '"Five days of dead air"  .  6:00  .  YouTube 16:9', C),
]
