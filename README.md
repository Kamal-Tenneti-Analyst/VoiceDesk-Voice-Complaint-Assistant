# VoiceDesk: Voice Complaint Assistant

> Say it once, reach the right team.
![image alt](https://github.com/Kamal-Tenneti-Analyst/VoiceDesk-Voice-Complaint-Assistant/blob/bf7f6a0ed6912dd0c8d8823c8a86a1ffc87575ae/Screenshot%202026-12-26%20111825.png)
## Problem
Customers often repeat their complaint to support staff.

## Solution
A spoken complaint is turned into text, then an agent gives its type, urgency, team and a short summary.

## How it works
1. Record a complaint.
2. `voicedesk.py` converts it to text using `faster-whisper` on the local computer.
3. Paste the transcript into a watsonx Orchestrate agent.
4. The agent returns the type, urgency, team and summary.

## Tools
- Python
- `faster-whisper`
- IBM watsonx Orchestrate (trial)

## Run
```bash
pip install faster-whisper "av<19"
python voicedesk.py complaint1.wav
```

## Testing
- **Voice to text:** Tested with 1 recording, transcribed correctly.
- **Agent:** Tested with 10 made-up complaints. 9 had the expected urgency on the first run.
- A missing refund was marked High instead of Medium. I added an instruction and retested that case and a payment case; both were as expected.

## Challenges
- Watson Speech to Text asked for payment, so I used `faster-whisper`.
- PyAV 19 did not work with `faster-whisper`, so I installed an earlier version.

## Limitations
- The transcript is copied into the agent by hand.
- Only one voice recording has been tested.
- There is no live handover to a support agent.
