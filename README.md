# piiscrub

Zero-dependency Python CLI to anonymize emails, IPv4 addresses, phone numbers, and API keys/Bearer tokens into reversible surrogate tokens (`[EMAIL_1]`, `[IP_1]`, `[KEY_1]`) 100% offline.

## Quick Start
```bash
python piiscrub.py app.log > safe_app.log
cat prompt.txt | python piiscrub.py
```

## Run Tests
```bash
python -m unittest test_piiscrub.py
```

## Need the Visual Offline App + AI Reply Restorer + Audit Export?
Get the single-file HTML **Offline AI Prompt & Log Anonymizer** (EN/KR UI, Luhn card/KR ID detection, custom terms, local file loader, and 1-click AI reply token restoration):
- Gumroad ($6): https://jjht77user.gumroad.com/l/jejelo
- Itch.io ($6): https://leeyullsstudio.itch.io/offline-ai-prompt-anonymizer

## License
MIT

