---
name: pebble-design
description: Design or change any app UI the user builds (desktop apps in Tauri, Svelte or React, web pages, HTML mockups) in their house style, the soft dark look of nametag and the Claude desktop app: neutral grays, surfaces told apart by fill, rounded floating panes, compact filled controls. Use this whenever you build a screen, page, component, dialog, settings page or mockup, pick colours, fonts, spacing or corner radii, review or polish a screen, or the user says "make it look like nametag", "redesign", "make it nicer", "more Apple-like", "softer" or "rounder", even if they don't say "design".
---

# Pebble design

The user has one look for everything they build: soft, dark, quiet and rounded, like the Claude desktop app. Every rule in this skill came from a correction they made. Follow it the first time and you save them a round trip.

Their taste is settled, so don't ask for a vibe, a palette, inspiration or references. Read the files below and build.

## Before you build

1. Read `references/look.md`. It holds the rules: surfaces, colour, corners, type, controls, layout, motion and feedback.
2. If the project already has tokens (a `:root` block, an `app.css`, a theme file), use those. Otherwise start from `references/tokens.css`. It's a drop-in set of tokens and shared classes (`.btn`, `.btn-group`, `.text-field`, `.count-pill`, `.card`, `.switch` and checkboxes).
3. Reuse what's there before styling a control by hand. A project's shared classes and components (a `Select`, a `Switch`, a `Segmented`) win over new CSS.

## While you build

- Match the references first, then simplify:
  - **The Claude desktop app** for chat, message boxes, menus and settings.
  - **emdash** for sidebars and lists of projects or agents.
  - **IntelliJ** for git, diffs and status bars.
  - **macOS System Settings** for settings pages: a side list with icon tiles, and one rounded card per section.
- Lay the window out as rounded panes floating 8px apart on a darker base, with no lines between panes and no gradient behind them (`look.md`, Layout).
- Keep text at the sizes the app already uses. Make something bigger only when the user asks, and then only a step.

## Check it

Look at what you built before you call it done. Open it in a browser and take a screenshot at a narrow width and a wide one. Then go through `references/review.md`, which merges the Apple guidelines checks the user accepted with the house rules that override the others. Fix what it finds before showing anything.

## Showing options

When the user asks to see designs or options, make 3 to 5 that really differ in layout, not just in colour. Mock them up as static HTML with the same content, screenshot each one alone at the same width, and name each in a line or two. Then recommend one in a sentence and say what the runner-up is good for. Don't build one into the app until the user picks.

## Changing a live app

- Restyle through tokens and shared classes, not per component.
- Never `translate(-50%)` a popup to centre it: half pixels blur text on macOS.
- Keep the app's behaviour as it is. A redesign changes how things look, not where they are, unless the user asked for that.
