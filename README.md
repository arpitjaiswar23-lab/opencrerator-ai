# OpenCreator AI

A lightweight, local-first workspace for independent video creators. Organize video projects, draft narration scripts, maintain SRT subtitle text, and export both formats.

## Features

- Create and manage video projects
- Edit and save narration scripts
- Draft subtitles in SRT format
- Export scripts as `.txt`
- Export subtitles as `.srt`
- Store project data locally in `data/projects.json`
- Responsive browser interface

## Requirements

- Python 3.10 or newer
- pip

## Run on Windows

1. Install Python from https://www.python.org/downloads/ and enable **Add Python to PATH**.
2. Open Command Prompt in this project folder.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

5. Start the application:

   ```powershell
   py app.py
   ```

6. Open http://127.0.0.1:5000 in your browser.

## Data and privacy

Projects are stored in `data/projects.json` on the computer running the application. This starter version does not include user accounts, cloud sync, or remote hosting. Do not expose the development server to the public internet.

## Current limitations

This is an early starter release. It does not generate AI scripts, synthesize speech, generate images, or render video yet. Those features require separate integrations and will be added only when implemented and tested.

## Contributing

Bug reports, documentation improvements, tests, and focused feature pull requests are welcome. Please describe the problem, steps to reproduce it, and the expected behavior.

## License

MIT. See [LICENSE](LICENSE).
