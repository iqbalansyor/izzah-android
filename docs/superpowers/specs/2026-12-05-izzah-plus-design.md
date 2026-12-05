# Izzah Plus: design

Status: implemented 2026-12-05 (all five features, debug fake billing), unpushed. Not verified: a real Play purchase (needs internal test track + licensed tester), the weekly auto-backup firing and restoring from an auto file, Indonesian UI visually, a real-phone run. Program, dua Arabic and topic texts still need a verifier. Program progress is not in the backup. Library route is gated in the UI only.

## Intent
Izzah is free and anonymous. Plus is an optional paid layer that gives deeper self-understanding and more safety for the data, without touching the core recovery tools. The paid value must come from things a person feels after a few weeks of use (insights, a guided program) and from peace of mind (automatic backups).

## Goals
- A Plus subscription sold through Google Play Billing, fully client-side. No backend, no account, no server (decision: "without BE first").
- Plus features in v1: disguise (headline feature), trigger insights, guided program, full dua/dhikr library, automatic encrypted local backups.
- A single entitlement gate so every feature can be locked or unlocked in one place.

## Non-goals
- Accountability partner and counselor chat (need a backend; separate project later).
- Cloud sync and Google Drive backup (needs sign-in; revisit with the backend).
- iOS billing (Android only for now).
- Ads, trials that auto-charge, or any urgency pressure.

## Anti-goals
- Locking anything that a person in an urge needs: streak, Jeda, journal, morning/evening dhikr, reminders, PIN lock, manual backup/restore. These stay free forever.
- Any copy that shames, scares or upsells during a Jeda session or right after a slip.
- Plus screens or notifications that reveal what the app is (neutral wording, same rule as the rest of the app).

## Constraints
- Offline, local-only data (Room/SQLCipher, DataStore). Insights are computed on device from existing `DayLog` (prayers, slip, triggers) and `JournalEntry` (mood, time) data.
- Existing code: backup export/restore with PIN (`BackupRepository`, `BackupCrypto`), four launcher aliases, MVI + Koin, copy pipeline via `docs/copy/seed_copy_deck.py`.
- Religious content (program texts, dua library) ships Arabic from Quran/hadith plus our own short wording, flagged NEW until a verifier checks it. Do not copy translations or commentary from third-party sites.
- No billing dependency exists yet in `gradle/libs.versions.toml`.

## Approaches considered
- A. "Understanding": insights, guided program, full dua library. Local only, easiest, value grows with use.
- B. "Protection and comfort": more disguises, auto-backup, themes and widgets. Instant but cosmetic.
- C. "Companion": accountability partner and counselor. Highest impact, needs a backend and moderation.

Chosen (by the owner): A for v1 plus auto-backup from B. C is postponed until a backend exists. Owner decision (2026-12-05): disguise becomes the headline Plus feature (the four launcher aliases move behind Plus). Themes and widgets are out of v1.

## Product design

### Free vs Plus
| Free forever | Plus |
|---|---|
| Streak, hero, analytics bars, Jeda, journal, prayers, morning/evening dhikr, reminders, PIN, manual backup, default launcher icon | Disguise (Steps, Focus, Notes launchers), trigger insights, guided program, full dua/dhikr library, automatic backup |

### 1. Trigger insights
A screen under Progress. Computed locally once there is enough data (suggested minimum: 14 logged days; below that show a calm "keep logging" state, never an empty chart).
- When: which weekday and which time-of-day band slips and Jeda sessions cluster in.
- What: which selected triggers and moods most often precede a slip day.
- Protective patterns: days with all prayers logged or a completed dhikr session vs slip rate.
- Output is 3 to 5 plain-language cards ("Most slips happen on weekend nights") with a small bar, plus one suggested action (set a reminder at that hour, plan a Jeda). Wording is descriptive, not predictive, and never alarming.
- Free users see a locked preview of one card with blurred values.

### 2. Guided program
A 30-day program (one short task per day), offered after onboarding or from Progress.
- Each day: a 2-minute reflection prompt (own wording), one small action (e.g. delete an app, sleep earlier), and a suggested dhikr or dua from the library.
- Day state: locked / today / done. Missing a day does not reset the program; it just waits. A slip never ends or restarts it.
- Progress stored in DataStore (start date, completed days).
- Content ships in string resources (ID + EN), so it needs the copy deck and a verifier pass.

### 3. Full dua/dhikr library
- Extends the current Dhikr hub: after-prayer dhikr and a categorised dua list (sleep, waking, anxiety, seeking forgiveness, protection, etc.), Arabic with a reference and our one-line topic, same reader component as morning/evening.
- Favourites and a "read today" state per item.
- Morning/evening dhikr stays free.

### 4. Automatic backup
- Weekly (and after significant changes) encrypted backup to a folder the user picks via the Storage Access Framework. No account, no network.
- Reuses `BackupRepository.export`; needs the PIN available without prompting, so the backup key is derived from a key held in Keystore rather than asking for the PIN each time. Restore still requires the PIN (as today).
- Keeps the last 5 files; shows last-backup time in Data settings.

### Paywall and purchase
- One "Izzah Plus" screen: feature list, price options, restore purchases, and a clear "core stays free" line.
- Plans, identical to Noor: one monthly subscription and one one-time lifetime purchase (non-consumable). No yearly plan, no auto-charging free trial. Product IDs `izzah_plus_monthly` and `izzah_plus_lifetime`. Prices are shown verbatim from Play (`formattedPrice`).
- Entry points: locked cards, Settings row, and a single soft card on Progress. Never shown during Jeda, on the unlock screen, or within 24 hours after a logged slip.

## Technical design
- Billing mirrors Noor (`~/Documents/project/noor-app`): `BillingRepository` interface (`observeProducts`, `observeEntitlement`, `launchPurchase(activity, productId)`, `restorePurchases`, `refresh`), `PlayBillingRepository` (billing-ktx 8.0.0; always acknowledge, never consume lifetime; failed query never revokes), `FakeBillingRepository` in debug builds, `BillingConfig.PLUS_ENABLED` kill switch.
- Entitlement model: `Entitlement` = Unknown | Active(plans) | NotActive | Pending. `Settings.isPlus` is a CACHE only; Play is authoritative. `SyncEntitlementUseCase` waits for Play's first real answer (10 s timeout) and reconciles. Pending is inert in both directions.
- Downgrade (`PlusEntitlementUseCase.downgrade`): sets isPlus=false, resets the launcher to the default Izzah icon via `DisguiseManager.apply(Disguise.IZZAH)`, and turns off the auto-backup worker. A lapsed subscriber must not keep Plus-only state (same rule as Noor). Because disguise change hides the app's real name, the downgrade also shows a one-time notice on next open explaining the icon was reset.
- Gate: one `PlusGate` composable/helper that takes the feature and either shows content or the locked preview that opens the paywall.
- Billing wrapper in `data/billing/` (Koin-provided), products declared as constants. Product IDs and prices set up in Play Console (owner task).
- Insights engine: pure functions in `domain/logic/` (`InsightEngine`) over `DayLog` + `JournalEntry` lists, unit-tested with fixed data. UI in `presentation/insights/`.
- Program: `domain/content/ProgramCatalog` (static, string resources) plus a small `ProgramRepository` over Settings; UI in `presentation/program/`.
- Library: extend `DhikrCatalog` with categories and a `DuaItem` reuse of `DhikrItem`; hub gets sections.
- Disguise gate: `DisguiseScreen` shows the three non-default tiles with a Plus badge for free users, tapping opens the paywall; `SetDisguise` for a non-IZZAH value is refused in the ViewModel when not Plus (not only in the UI).
- Auto backup: WorkManager periodic worker, SAF tree URI persisted in Settings, new Keystore-wrapped backup key.
- Copy: all new strings via the copy deck, then regenerate `strings.xml`.

## Order of work (builder may refine)
1. Entitlement + billing wrapper (ported from Noor) + paywall screen + debug fake + gate + disguise gating and downgrade reset.
2. Insights engine and screen.
3. Dua/dhikr library expansion.
4. Guided program.
5. Automatic backup.
Each step ships behind the gate with `isPlus` forced on in debug builds.

## Verification
- Unit tests for entitlement caching/grace, InsightEngine, program day logic, backup retention.
- One light emulator pass per feature. Real billing needs a Play Console internal-test track and a licensed tester account; this cannot be verified on the emulator alone.

## Open items (owner)
- Prices and plan names; whether lifetime is offered at launch.
- Play Console setup: app must be uploaded to a testing track before products can be created.
- Verifier for program texts and dua Arabic/topics.
- Minimum data threshold for insights (14 days proposed).
- Whether Keystore-held backup key is acceptable (backup then restorable only with PIN, but the key lives on the device; a new phone restore still uses the PIN as today).

## Calls made by the author (please check)
- Disguise moves to Plus per owner. Risk noted: a lapsed subscriber gets the icon reset automatically (they could otherwise be stuck with a hidden app they cannot pay to change back).
- No trial and no time-based soft-sell windows around slips.
- Cloud backup and partner features explicitly deferred with the backend.
