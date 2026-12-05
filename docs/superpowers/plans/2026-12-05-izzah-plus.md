# Izzah Plus: implementation plan

Design: `docs/superpowers/specs/2026-12-05-izzah-plus-design.md`. Executor: Sonnet. Package `com.iqbalansyori.izzah` (paths below are relative to `app/src/main/java/com/iqbalansyori/izzah/`).
Rules: copy pipeline for every string (`docs/copy/seed_copy_deck.py` → `python3 docs/copy/seed_copy_deck.py docs/copy/izzah-copy-id-en.xlsx` → `python3 tools/copy/xlsx_to_strings.py`); no comments unless the "why" is non-obvious; one light emulator check per phase, not test matrices; commit per task; do not push or install until asked.
Env: `JAVA_HOME=$(/usr/libexec/java_home -v 17)`; emulator `emulator-5554` (see CLAUDE memory notes for tap/PIN quirks).

Reference implementation to port from (same author, same patterns): `~/Documents/project/noor-app/app/src/main/java/com/iqbalansyori/noor/`
`domain/model/Billing.kt`, `domain/repository/BillingRepository.kt`, `data/billing/PlayBillingRepository.kt`, `data/billing/FakeBillingRepository.kt`, `domain/usecase/SyncEntitlementUseCase.kt`, `domain/usecase/PlusEntitlementUseCase.kt`, `domain/util/BillingConfig.kt`, `presentation/paywall/*`, `presentation/components/PlanRow.kt`.

## Phase 1: Billing, entitlement, paywall, disguise gate (DONE 2026-12-05, unpushed)
Built as planned. Differences: no Progress soft card yet (moves to Phase 2 with insights); paywall lists only the disguise perk plus a "more coming" line until the other features ship; `SyncEntitlementUseCase` also resets a restored disguise when the install is not Plus. Verified on emulator with the debug fake (Settings row, locked tiles, paywall, fake purchase unlocks tiles) and 155 unit tests. Real Play flow unverified (needs internal test track).

**T1. Dependency + domain types.**
- Add `billing = "8.0.0"` and `billing-ktx` to `gradle/libs.versions.toml`; `implementation(libs.billing.ktx)` in `app/build.gradle.kts`.
- `domain/model/Billing.kt`: `PlanId {MONTHLY, LIFETIME}`, `PlusProduct`, `Entitlement` (Unknown/Active(plans)/NotActive/Pending), `PurchaseResult` (port as is). Add a `DataError.Billing` enum if Izzah has no equivalent (UNAVAILABLE, NETWORK, SERVICE_DISCONNECTED, UNKNOWN).
- `domain/repository/BillingRepository.kt` (port as is). `domain/BillingConfig.kt` with `PLUS_ENABLED = true`.

**T2. Settings cache.** Add `isPlus: Boolean = false` to `domain/model/Settings.kt` (constructor, equals, hashCode), `SettingsKeys.isPlus`, `SettingsMapper` read AND write (update() rewrites all keys), `SettingsRepository.setIsPlus`. Add to `FakeSettingsRepository` in tests. Do NOT include isPlus in `BackupPayload` (entitlement must not travel in a backup).

**T3. Play + Fake repositories.** Port `PlayBillingRepository` (ids `izzah_plus_monthly`, `izzah_plus_lifetime`) and `FakeBillingRepository` (debug) to `data/billing/`. Koin: `single<BillingRepository> { if (BuildConfig.DEBUG) FakeBillingRepository() else PlayBillingRepository(androidContext()) }` in `di/DataModule.kt`.

**T4. Use cases.** `PlusEntitlementUseCase(settings, disguiseManager, autoBackupScheduler?)`: `subscribe()` sets isPlus true; `downgrade()` sets isPlus false, calls `DisguiseManager.apply(Disguise.IZZAH)`, writes `disguise = IZZAH` to settings, sets `plusDowngradeNotice = true` (new Settings flag shown once), and (Phase 5) cancels the backup worker. `SyncEntitlementUseCase` ported with the same Unknown/Pending rules and 10 s timeout. Call sync on app start/resume (find where `MainActivity`/`IzzahApp` handles lifecycle; Noor's `MainActivity.kt` shows the call site).
- Tests (JUnit5, existing fakes): sync grants on Active, downgrades on NotActive when cached, inert on Pending/Unknown, timeout leaves cache untouched, downgrade resets disguise to IZZAH.

**T5. Gate helper.** `domain/logic/PlusGate` is not needed: expose `isPlus` through `SettingsUi` (SettingsViewModel already maps Settings). In `SettingsViewModel`, reject `SetDisguise(d)` when `d != IZZAH && !isPlus` and emit an event that opens the paywall.

**T6. Paywall screen.** `presentation/paywall/` (State/Action/ViewModel/Root/Screen) ported from Noor, restyled with Izzah tokens (`IzzahColors`, `IzzahType`, existing `PrimaryButton`). Content: feature list (disguise, insights, program, dua library, auto backup), two plan rows (monthly, lifetime; price strings verbatim from Play), buy button, restore, and a line "Core features stay free". Route `PaywallRoute` in `Routes.kt` + `IzzahNavHost.kt`. If lifetime is bought while monthly is active, show the "cancel monthly in Play" notice (port `StillSubscribedToMonthly`).
- Entry points: Settings "Izzah Plus" row (shows "Active" for Plus), locked disguise tiles, one soft card on Progress.
- Never show the paywall from Jeda, unlock/PIN screens, or within 24 h of a logged slip (check `DayLog.slip` for today/yesterday in the Progress card's visibility only; explicit user taps on locked items always work).
- Copy keys via deck: `plus_*`, `paywall_*`.

**T7. Disguise screen.** Free users see Steps/Focus/Notes tiles with a "Plus" badge; tapping opens the paywall. IZZAH tile always selectable. After a downgrade, show `plusDowngradeNotice` once (Home or Settings banner: icon reset to default) then clear the flag.

**T8. Verify (light).** Debug fake: toggle Plus via Paywall buy → disguise tiles unlock → downgrade path (fake "expire") resets the icon. Unit tests green. Note in README that real Play flow needs a Play Console internal track + licensed tester.

## Phase 2: Trigger insights (DONE 2026-12-05, unpushed)
Built: `InsightEngine` (slip weekday, top trigger, mood before slips, prayers vs slips; min 14 days, min samples and margins per rule, max 5 cards), Insights screen, Progress entry card (Plus badge for free users, hidden for free users within a day of a slip), paywall perk. Differences from plan: no blurred locked preview (the Progress card opens the paywall instead); the existing free "busiest Jeda window" card is untouched. Emulator-checked with real 45-day data; 164 unit tests.
- T9. `domain/logic/InsightEngine.kt`: input `List<DayLog>`, `List<JournalEntry>`, `List<JedaEvent>`; output `List<Insight>` (type, title key, args, 0..1 strength, optional suggested action). Rules: need ≥14 logged days else `InsufficientData(daysLogged)`. Insights: slip weekday cluster, time-of-day band (journal/Jeda timestamps), trigger/mood preceding slip days, protective pattern (all prayers logged or dhikr done vs slip rate). Wording descriptive only. Table-driven unit tests with fixed dates.
- T10. `presentation/insights/` screen under Progress; 3-5 cards, one suggested action each (opens reminder settings / Jeda). Free users: one blurred locked card + paywall. Strings via deck, ID+EN.

## Phase 3: Full dua/dhikr library (DONE 2026-12-05, unpushed)
Built: 4 Plus categories (Sleep & waking 6, Worry 8, Repentance 4 incl. sayyidul istighfar, Whispers & protection 4) on the existing reader via `DhikrReading`; Arabic from hisnmuslim.com (Hisn al-Muslim, source line = chapter number) and the Uthmani Quran text; topics are our own wording; hub shows them under "More" with a Plus badge (free taps open the paywall). Not built: favourites and per-item read-today; the gate is UI-level only (route itself is not guarded). All Arabic still needs ustadz verification and hadith grading is not shown.
- T11. Extend `DhikrCatalog`: categories (after-prayer, sleep, waking, anxiety, forgiveness, protection) reusing `DhikrItem` (Arabic + one-line topic + source). Arabic only plus own topic lines (no Rumaysho/third-party translations); mark NEW in deck; list items needing a verifier in `docs/plans/dua-library-sources.md`.
- T12. Hub gets sections; non-morning/evening categories gated by Plus (locked rows open paywall). Favourites + "read today" in Settings/DataStore (mapper read+write). Reuse `DhikrSessionScreen` (session becomes a catalog id instead of the 2-value enum; keep `DhikrSession` for morning/evening and add a `DhikrList(categoryId)` route).

## Phase 4: Guided program (DONE 2026-12-05, unpushed)
Built: 30 days in 4 weeks (own wording, ID+EN, flagged for verifier), `ProgramLogic` (unlocked day clamp 1..30; slips never affect it; missed days wait), start date + done days in Settings, Program screen (free users read day 1 only, others open the paywall), Progress card. Emulator-checked: start, expand, mark done. Not built: dhikr suggestion per day; progress is not part of the backup.
- T13. `domain/content/ProgramCatalog.kt`: 30 days, each (reflection prompt key, action key, optional dhikr/dua item). Own wording, neutral, religion in content not decoration. Draft with ID+EN, flag NEW for verifier.
- T14. `ProgramRepository` over Settings (`programStartDate`, `programDoneDays` as a bitmask or comma string; mapper read+write). Day logic: today's unlocked day = min(30, days since start + 1); missing days wait; a slip never resets. Unit tests.
- T15. `presentation/program/` screen (list of days: locked/today/done) + day detail; entry from Progress and the Home card suggestion. Plus-gated start (free users see day 1 preview only).

## Phase 5: Automatic backup (DONE 2026-12-05, unpushed)
Built: weekly WorkManager job, SAF folder picked in Data settings, files `izzah-backup-YYYYMMDD.bin` (last 5 kept, same-day overwrite), last-backup time, turn off, Plus-gated (free users open the paywall), downgrade and wipe both stop it and clear the stored PIN. Difference from plan: the key is NOT a new Keystore key. The existing PIN-encrypted format is reused so a backup restores on a new phone with the PIN as today; the PIN is kept wrapped by an Android Keystore key (`KeystorePinVault`) only to let the worker run unattended. There is no change-PIN flow today; if one is added the vault must be re-saved. Emulator-checked: turn on, PIN, folder picker, file written, timestamp shown. Not verified: the weekly worker actually firing, the failed state (folder removed) and a restore from an auto file.
- T16. Add WorkManager dependency. `data/backup/AutoBackupWorker` (weekly) calls `BackupRepository.export` with a Keystore-held key (new `AutoBackupKey` wrapper; PIN not needed at runtime; restore still asks PIN as today: confirm how `BackupCrypto` derives keys and make export accept either PIN or the Keystore key without weakening manual backups).
- T17. SAF folder picker in Data settings, persist tree URI (take persistable permission), keep last 5 files (`izzah-backup-YYYYMMDD.bin`), show last backup time, toggle. Plus-gated; downgrade cancels the worker (wired in T4). Wipe flow (`DataWiper`) also cancels the worker and forgets the URI.
- T18. Unit tests for retention and scheduling decisions; one emulator check that a file is written.

## Final
- T19. Update `docs/screenshots`? No. Update the design doc status to "implemented" and list unverified items (real Play purchase, Keystore backup on real phone, program/dua texts verification). Push only when the user asks.

## Owner tasks (not code)
- Play Console: create app entry, upload a build to an internal testing track, create `izzah_plus_monthly` (subscription) and `izzah_plus_lifetime` (one-time) with prices, add licensed testers.
- Decide prices; verifier for program texts and dua Arabic/topics.
