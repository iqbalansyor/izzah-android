# Dzikir Pagi & Petang: plan

Goal: a real morning/evening dhikr reader. Today the Dhikr screen is only the 33x tasbih counter (`presentation/dzikir/`), and the Home card says "Dhikr after prayer · 99×".

## Decisions to confirm before building
1. **Content source.** Arabic text must be a vetted, authentic set (Hisnul Muslim / hadith-sourced), not typed from memory. Plan: I draft the structure and a seed of well-known items, the user/ustadz verifies every Arabic line, transliteration, translation and source before release. Items stay flagged `NEW` in the copy deck until verified.
2. **Scope v1:** ~10-15 core items per session (Ayat Kursi, 3 Quls, morning/evening du'a, sayyidul istighfar, etc.), not the full collection.
3. **Naming:** "Dzikir Pagi & Petang" (ID) / "Morning & Evening Dhikr" (EN). Never "Al-Ma'thurat".

## Flow
- Home card becomes time-aware: before ~Asr shows Morning, after shows Evening (Home already knows prayer times; fall back to clock hour 05-15 / 15-05 when no location). Second entry: the existing Dhikr shortcut opens a small chooser: Pagi / Petang / Tasbih after prayer.
- Reader screen: one item per page (horizontal pager), progress "3 / 14" at top. Each page: Arabic (large, RTL), transliteration, meaning, source line, repeat count ("Read 3×") with a tap counter that fills a ring; at count done, haptic and auto-advance (or "Next" button). Skip is always allowed.
- Last page: "Done. May Allah accept it" plus a checkmark for today's session (morning or evening), returns to Home.
- Home shows a small done state on the card once today's session is completed.

## Data
- `domain/model/DhikrItem(id, arabicRes, translitRes, meaningRes, source, repeat)` and `DhikrSession { MORNING, EVENING }`.
- Static content in `domain/content/DhikrCatalog.kt` referencing string resources (Arabic as `translatable="false"`, same pattern as `dzikir_1..3`). No network, no DB table for content.
- Completion: new Room table or settings keys `dhikr_morning_done_date` / `dhikr_evening_done_date` (store local date; compare with today). Prefer the settings store, no migration. Included in backup/wipe if settings already are (check `DataWiper`, `backup`).

## UI/State (MVI, as existing screens)
- `DzikirSessionState(session, index, counts, finished)`, actions: Tap, Next, Prev, Finish.
- Reuse `IzzahColors`/`IzzahType`, the 33-count ring component and haptic code from `DzikirScreen.kt`; volume keys via `VolumeKeyBus` should also count.
- Arabic font: system Arabic is OK for v1; check diacritics render on the Xiaomi phone. If not, bundle Amiri/Noto Naskh.
- Route `DzikirSessionRoute(session)` in `Routes.kt` and `IzzahNavHost.kt`.

## Notifications
- Existing `notif_dzikir_morning/evening` should deep-link to the matching session (`"dzikir"` deep link at `IzzahNavHost.kt:89` gets a session arg). Keep notification text neutral.

## Copy (via the copy deck only)
New keys: chooser titles, session titles, "Read N×", progress, done title/body, card tag per session, "done today" state. Run `seed_copy_deck.py` then `xlsx_to_strings.py`; mark NEW.

## Tasks (for Sonnet)
1. Model + catalog with 3-4 placeholder items to wire the flow (verified content comes after).
2. Session ViewModel + unit tests (counting, advance, finish, date-based done state).
3. Reader screen UI + pager + counter ring.
4. Chooser + time-aware Home card + done state.
5. Notification deep link.
6. Copy deck rows + regenerate strings (ID + EN).
7. Fill the full verified catalog once Arabic text is reviewed.
8. Emulator check of the reader flow (one pass, light).

## Open questions
- Who verifies the Arabic (user or ustadz)? Source book to follow (Hisnul Muslim numbering)?
- Include audio? Assumed no for v1.
- Should completing a session count toward anything (streak bar), or stay purely personal? Assumed no.
