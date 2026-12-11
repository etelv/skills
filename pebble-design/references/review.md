# Review checklist

Go through this before showing a screen. It merges the Apple guideline checks the user accepted (from a review with dickwu/apple-design-skill) with the house rules that override the rest. Fix what fails; don't just report it.

## Contrast and type

- [ ] Body text is at least 4.5:1 against its surface, including on `--selected` fills such as a selected row or a field's placeholder. Secondary text is `#a0a0a0` or lighter.
- [ ] Nothing is smaller than 10px. Most text is 13px, secondary 12px.
- [ ] Code, paths, branch names and hashes are in JetBrains Mono; everything else is in the system sans.
- [ ] Every label is sentence case.

## Surfaces and colour

- [ ] Surfaces are told apart by fill. No card, button or field has an outline.
- [ ] Hairlines appear only between pane areas and between rows in a list or card.
- [ ] Neutral grays only, with no orange. Every colour on screen means something: added, removed, warning, link or changed.
- [ ] Counts are gray pills, not coloured badges.
- [ ] No glass, blur or gradient behind the panes.

## Layout

- [ ] The panes are rounded and float on the base, 8px apart, all in the same fill.
- [ ] Related controls are grouped in a card or joined button group, not scattered.
- [ ] Nested rows line their text up under the parent's.
- [ ] Nothing overflows or clips at a narrow width or full screen. Toolbars wrap.
- [ ] Popups are centred without `translate(-50%)`.
- [ ] Key actions aren't hidden. Sidebar search sits at the bottom, by house rule.

## Controls

- [ ] Buttons are 24 to 28px, filled, sized to their content, with at most one primary per view.
- [ ] Icon-only buttons are real `<button>`s with an `aria-label` and a tooltip, and they show a focus ring.
- [ ] Fields, dropdowns, checkboxes and switches are the house ones, not native.
- [ ] Close is an × with a "Close (Esc)" tooltip. Key hints are plain text, never boxed.

## Motion

- [ ] Menus pop from their trigger, dialogs rise, and buttons give to 97% on press.
- [ ] Nothing bounces, and nothing moves under reduced motion.

## Don't apply these Apple guidelines

The house rules win over these:
- light mode;
- title case;
- the system accent colour on selection;
- a 1px border on glass;
- moving the status bar's "N working" into the toolbar;
- search at the top of a sidebar.
