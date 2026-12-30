# Add or improve a skill

Ideas, fixes and new skills are welcome. For an idea, [open an issue](https://github.com/matthummel-pa/skills/issues/new) and describe the job you want Claude to do.

## Add a skill

1. **Copy the template.** Use your skill's name for the folder: lowercase words joined by hyphens.

   ```bash
   cp -R template skills/my-skill-name
   ```

2. **Write `skills/my-skill-name/SKILL.md`.** Set `name` to the folder name. In `description`, say what the skill does and when to use it, because that's how Claude decides to load it.
3. **Add it to [`catalog.json`](catalog.json).** Put it in the category that fits, or add a new category. Pick an `icon` from `assets/ui`, without the `icon-` prefix or `.svg`.
4. **Build the README cards.** This also checks every skill. It needs Python 3 and nothing else.

   ```bash
   python3 .github/scripts/build-hub.py
   ```

5. **Try it.** Install your skill, then ask Claude for the task in your own words, without naming the skill.

   ```bash
   bash install.sh my-skill-name
   ```

6. **Open a pull request.** The same checks run there.

Don't edit the cards in the README by hand. The build replaces everything between the `START_SECTION:skills` and `END_SECTION:skills` comments.

## What makes a good skill

- It does one job, and works for people other than its author.
- It has no personal names, client details, private paths or secrets.
- It asks before anything that's hard to undo, such as publishing, deleting or sending.
- It links to official docs for facts that change.
- It's under 500 lines.

## Change the art

The hero, buttons and icons are drawn by [`.github/scripts/build-art.py`](.github/scripts/build-art.py). The setup steps are at the top of that file. You only need it to add an icon or change the design.
