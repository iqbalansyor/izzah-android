import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1]

# (key, screen, origin, id, en, note)
# origin: DESIGN = verbatim from prototype, ANDROID = adapted from an iOS-only string, NEW = not in design
C = []
def s(key, screen, idt, en, note="", origin="DESIGN"):
    C.append((key, screen, origin, idt, en, note))

# 01 Pembuka
s("app_name", "Splash", "Izzah", "Izzah", "Brand name, same in both languages.")
s("splash_tagline", "Splash", "Berhenti dari pornografi, satu hari setiap kali", "Quit porn, one day at a time", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("welcome_title", "Welcome", "Berhenti dari pornografi dan kembalikan izzahmu, satu hari setiap kali.", "Quit porn and regain your izzah, one day at a time.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("welcome_quote", "Welcome", "“Barang siapa menghendaki izzah, maka milik Allah-lah izzah itu.” (QS 35:10)", "“Whoever desires honor, to Allah belongs all honor.” (QS 35:10)", "Qur'an translation. EN is based on Sahih International. Needs ustadz review.")
s("welcome_body", "Welcome", "Teman pribadi untuk berhenti dari pornografi. Ada saat dorongan datang, ada saat kamu terpeleset dan ingin kembali kepada Allah lalu memulai lagi.", "A private companion for quitting porn. Here when an urge hits, and when you slip and want to return to Allah and begin again.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("welcome_cta_start", "Welcome", "Mulai", "Get started", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("welcome_cta_pin", "Welcome", "Sudah pernah pakai? Masuk dengan PIN", "Used Izzah before? Sign in with PIN")
s("welcome_footnote", "Welcome", "Anonim. Tanpa email, tanpa nomor HP.", "Anonymous. No email, no phone number.")

# 02 Onboarding
s("common_continue", "Onboarding (all)", "Lanjut", "Continue")
s("common_back_cd", "All pushed screens", "Kembali", "Back", "Content description for the ← button (accessibility).", "NEW")
s("onboarding_progress", "Onboarding (all)", "{step}/6", "{step}/6", "Placeholder only.")
s("niat_title", "1 · Niat", "Kenapa kamu ingin berhenti? Mantapkan niatmu.", "Why do you want to quit? Set your niyyah.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("niat_subtitle", "1 · Niat", "Pilih yang paling berarti. Ini akan kami ingatkan saat dorongannya kuat.", "Pick what matters most. We'll remind you of it when the urge is strong.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("niat_opt_allah", "1 · Niat", "Dekat dengan Allah", "Closer to Allah")
s("niat_opt_family", "1 · Niat", "Untuk keluarga", "For my family")
s("niat_opt_spouse", "1 · Niat", "Pasangan / calon", "My spouse / future spouse")
s("niat_opt_focus", "1 · Niat", "Fokus & produktif", "Focus & productivity")
s("niat_opt_peace", "1 · Niat", "Ketenangan pikiran", "Peace of mind")
s("niat_opt_selfrespect", "1 · Niat", "Harga diri", "Self-respect")
s("niat_note", "1 · Niat", "Tersimpan hanya di HP-mu.", "Saved only on your phone.")
s("target_title", "2 · Target", "Pilih target pertamamu", "Choose your first goal")
s("target_subtitle", "2 · Target", "Streak menghitung hari berturut-turut. Terpeleset mengulang streak, tapi total hari bersihmu tidak pernah terhapus.", "Your streak counts days in a row. A slip restarts it, but your total clean days are never erased.", "Streak model: hero is the current streak; total clean days and longest streak sit below it.", "NEW")
s("target_7_title", "2 · Target", "Satu minggu", "One week")
s("target_7_desc", "2 · Target", "Langkah pertama", "A first step")
s("target_30_title", "2 · Target", "Satu bulan", "One month")
s("target_30_desc", "2 · Target", "Membangun kebiasaan", "Building a habit")
s("target_40_title", "2 · Target", "Empat puluh hari", "Forty days")
s("target_40_desc", "2 · Target", "Rentetan hari yang kokoh", "A solid streak", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("target_90_title", "2 · Target", "Tiga bulan", "Three months")
s("target_90_desc", "2 · Target", "Disarankan · cukup lama untuk membangun kebiasaan baru", "Recommended · long enough to build a new habit", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("rawan_title", "3 · Jam rawan", "Kapan biasanya paling berat?", "When is it usually hardest?")
s("rawan_subtitle", "3 · Jam rawan", "Di waktu-waktu itu kami akan mengingatkan dan memblokir aplikasi yang kamu pilih.", "We'll remind you and block the apps you chose at those times.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("rawan_opt_late", "3 · Jam rawan", "Larut malam", "Late at night")
s("rawan_opt_dawn", "3 · Jam rawan", "Dini hari", "Before dawn")
s("rawan_opt_afternoon", "3 · Jam rawan", "Siang, sendirian", "Afternoons, alone")
s("rawan_opt_social", "3 · Jam rawan", "Setelah buka medsos", "After social media")
s("rawan_opt_stress", "3 · Jam rawan", "Saat stres", "When stressed")
s("rawan_opt_weekend", "3 · Jam rawan", "Akhir pekan", "Weekends")
s("izin_title", "4 · Izin", "Izinkan Izzah memblokir aplikasi berisiko di jam rawan", "Let Izzah block risky apps at risky hours", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("izin_subtitle", "4 · Izin", "Dengan izin akses penggunaan, Izzah bisa menampilkan peringatan saat kamu membuka aplikasi yang kamu pilih.", "With usage access, Izzah can show a warning when you open an app you chose.", "ANDROID Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("izin_promise_1", "4 · Izin", "Riwayat browsing tidak pernah kami lihat atau simpan.", "We never see or store your browsing history.")
s("izin_promise_2", "4 · Izin", "Kamu sendiri yang memilih aplikasi dan jamnya.", "You choose the apps and the hours yourself.")
s("izin_promise_3", "4 · Izin", "Bisa dimatikan kapan saja dari Pengaturan.", "You can turn it off anytime in Settings.")
s("izin_cta", "4 · Izin", "Berikan izin", "Grant access", "Original: 'Izinkan Screen Time'. On Android it opens 2 system settings in turn.", "ANDROID")
s("izin_skip", "4 · Izin", "Nanti saja", "Maybe later")
s("izin_perm_usage_title", "4 · Izin", "Akses penggunaan", "Usage access", "Replaces the iOS system alert. Status row #1.", "NEW")
s("izin_perm_usage_desc", "4 · Izin", "Supaya Izzah tahu kapan aplikasi pilihanmu dibuka.", "So Izzah knows when an app you chose is opened.", "", "NEW")
s("izin_perm_overlay_title", "4 · Izin", "Tampil di atas aplikasi lain", "Display over other apps", "Status row #2.", "NEW")
s("izin_perm_overlay_desc", "4 · Izin", "Supaya layar jeda bisa muncul.", "So the pause screen can appear.", "", "NEW")
s("izin_perm_on", "4 · Izin", "Aktif", "On", "", "NEW")
s("izin_perm_off", "4 · Izin", "Belum", "Not yet", "", "NEW")
s("pin_create_title", "5 · PIN", "Buat PIN 4 angka", "Create a 4-digit PIN")
s("pin_create_subtitle", "5 · PIN", "Supaya hanya kamu yang bisa membuka Izzah.", "So only you can open Izzah.")
s("pin_confirm_title", "5 · PIN", "Ketik ulang PIN-mu", "Enter your PIN again", "Proposed confirmation step (not in design), so a typo doesn't lock the user out.", "NEW")
s("pin_mismatch", "5 · PIN", "PIN tidak sama. Coba lagi.", "PINs don't match. Try again.", "", "NEW")
s("pin_biometric_toggle", "5 · PIN", "Buka juga dengan sidik jari atau wajah", "Also unlock with fingerprint or face", "Original: 'Buka juga dengan Face ID'.", "ANDROID")
s("keypad_delete_cd", "5 · PIN / Unlock", "Hapus angka", "Delete digit", "Content description for ⌫.", "NEW")
s("notif_title", "6 · Notifikasi", "Pengingat yang tidak membuka rahasiamu", "Reminders that keep your secret")
s("notif_subtitle", "6 · Notifikasi", "Isi notifikasi selalu netral. Orang di sebelahmu tidak akan tahu.", "Notifications are always neutral. The person next to you won't know.")
s("notif_preview_time", "6 · Notifikasi", "sekarang", "now")
s("notif_preview_body", "6 · Notifikasi", "Waktunya Ashar. Sejenak untuk dirimu.", "Time for Asr. A moment for yourself.")
s("notif_opt_prayer", "6 · Notifikasi", "Pengingat sholat", "Prayer reminders")
s("notif_opt_prayer_desc", "6 · Notifikasi", "Lima waktu, isi netral", "All five prayers, neutral wording")
s("notif_opt_dzikir", "6 · Notifikasi", "Pengingat dzikir", "Dhikr reminders")
s("notif_opt_dzikir_desc", "6 · Notifikasi", "Setelah Subuh dan Ashar", "After Fajr and Asr")
s("notif_opt_checkin", "6 · Notifikasi", "Check-in malam", "Evening check-in")
s("notif_opt_checkin_desc", "6 · Notifikasi", "Pukul {time}, sebelum jam rawan", "At {time}, before the hard hours", "{time} = 21.30 (ID) / 9:30 PM (EN). Format with the locale, never hardcode it.")
s("notif_cta", "6 · Notifikasi", "Izinkan notifikasi", "Allow notifications")
s("done_day_label", "Selesai", "Hari pertama · {hijri}", "Day one · {hijri}")
s("done_journey", "Selesai", "Bismillah. Hari ke-1 dari target {target} harimu dimulai hari ini.", "Bismillah. Day 1 of your {target}-day goal starts today.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("done_hint", "Selesai", "Kalau dorongan datang, tekan tombol Tergoda di tengah bawah.", "If an urge comes, tap Urge at the bottom center.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("done_cta", "Selesai", "Masuk ke Beranda", "Go to Home")

# Tab bar
s("tab_home", "Tab bar", "Beranda", "Home")
s("tab_progress", "Tab bar", "Progres", "Progress")
s("tab_jeda", "Tab bar", "Tergoda", "Urge", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("tab_protect", "Tab bar", "Blokir app", "Block apps", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("tab_settings", "Tab bar", "Pengaturan", "Settings")

# 03 Inti — Beranda
s("home_greeting", "Beranda", "Assalamu’alaikum", "Assalamu’alaikum", "Kept as-is in EN.")
s("home_date_line", "Beranda", "{weekday} · {hijri}", "{weekday} · {hijri}", "Example: 'Selasa · 13 Rabiul Akhir 1448 H' / 'Tuesday · 13 Rabi' al-Thani 1448 AH'.")
s("home_hero_label", "Beranda", "Porn-free selama", "Porn-free for", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("home_stat_longest", "Beranda", "Streak terpanjang", "Longest streak", "Tile under the hero; value is a number of days.", "NEW")
s("home_stat_total", "Beranda", "Total hari bersih", "Total clean days", "Tile under the hero; never resets.", "NEW")
s("home_slip_today_note", "Beranda", "Mulai lagi besok. {kept} hari bersihmu tetap tersimpan.", "Starts again tomorrow. Your {kept} clean days are still saved.", "Shown under the hero on a day with a slip.", "NEW")
s("home_hero_unit", "Beranda", "hari", "days", "PLURAL in EN (1 day, 2 days). ID has no plural.")
s("home_today_clock", "Beranda", "hari ini · {time}", "today · {time}")
s("home_shortcut_dzikir", "Beranda", "Dzikir", "Dhikr")
s("home_shortcut_sholat", "Beranda", "Sholat", "Prayer")
s("home_shortcut_jurnal", "Beranda", "Jurnal", "Journal")
s("home_shortcut_doa", "Beranda", "Doa", "Dua")
s("home_bars_caption", "Beranda", "{kept} dari {target} hari porn-free menuju target pertamamu", "{kept} of {target} porn-free days toward your first goal", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("home_bars_hint", "Beranda", "Ketuk batang untuk detail · lihat semua →", "Tap a bar for details · see all →")
s("home_prayer_card", "Beranda", "Sholat hari ini · {done}/5", "Today's prayers · {done}/5", "Rendered UPPERCASE.")
s("home_next_prayer", "Beranda", "{prayer} · {time}", "{prayer} · {time}")
s("home_prayers_complete", "Beranda", "Alhamdulillah, lengkap", "Alhamdulillah, all done")
s("home_prayer_set_location", "Beranda", "Ketuk untuk atur lokasi", "Tap to set your location", "Shown on the prayer card while no location is set.", "NEW")
s("home_slip_prompt", "Beranda", "Terpeleset? Itu bisa terjadi. Bertaubatlah dan mulai lagi hari ini. Allah Maha Pengampun.", "Slipped? Make tawbah and start again today. Allah is Most Forgiving.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("home_slip_cta", "Beranda", "Mulai lagi →", "Begin again →")
s("avatar_cd", "Beranda", "Buka pengaturan", "Open settings", "Content description for the avatar.", "NEW")

# Day sheet
s("day_title", "Detail hari", "Hari ke-{n}", "Day {n}", "Rendered UPPERCASE in the sheet.")
s("day_status_kept", "Detail hari / Progres", "Bersih", "Clean", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("day_status_slip", "Detail hari / Progres", "Terpeleset", "Slipped", "Never use red or 'reset' language for this state.")
s("day_status_today", "Detail hari / Progres", "Hari ini", "Today")
s("day_checkin_yes", "Detail hari", "Check-in · tercatat", "Check-in · logged")
s("day_checkin_no", "Detail hari", "Tidak ada check-in", "No check-in")
s("day_note_slip", "Detail hari", "Terpeleset malam itu, lalu kamu menekan “Mulai lagi” keesokan paginya.", "You slipped that night, then tapped “Begin again” the next morning.", "Auto note for a slip day with no journal entry.")
s("day_note_today", "Detail hari", "Hari ini masih berjalan.", "Today is still in progress.")
s("day_note_empty", "Detail hari", "Tidak ada catatan.", "No note.", "Kept day with no journal entry.", "NEW")
s("common_close", "Detail hari", "Tutup", "Close")

# Jeda
s("jeda_header", "Jeda", "Jeda · {seconds} detik", "Pause · {seconds} seconds", "Rendered UPPERCASE, countdown 60→0. PLURAL in EN.")
s("jeda_reminder", "Jeda", "Total {kept} hari porn-free. Dorongan ini akan lewat. Allah bersama orang-orang yang sabar.", "{kept} porn-free days in total. This urge will pass. Allah is with the patient.", "{kept} is the total clean days, so it never reads 0 right after a slip.", "NEW")
s("jeda_inhale", "Jeda", "Tarik napas…", "Breathe in…")
s("jeda_exhale", "Jeda", "Hembuskan…", "Breathe out…")
s("jeda_translit", "Jeda", "Astaghfirullāh al-‘aẓīm · napas ke-{n}", "Astaghfirullāh al-‘aẓīm · breath {n}")
s("jeda_calmer", "Jeda", "Aku sudah lebih tenang", "I feel calmer now")
s("jeda_read_doa", "Jeda", "Baca doa perlindungan", "Read a dua for protection")
s("jeda_done_header", "Jeda", "Jeda selesai", "Pause complete", "Replaces the countdown header once it reaches 0. Rendered UPPERCASE.", "NEW")
s("jeda_done_title", "Jeda", "Alhamdulillah. Kamu berhasil melewati dorongan ini.", "Alhamdulillah. You got through this urge.", "Replaces the reminder once the countdown reaches 0.", "NEW")
s("jeda_done_cta", "Jeda", "Selesai", "Done", "Primary button label once the countdown reaches 0.", "NEW")

# Progres
s("progress_title", "Progres", "Progres", "Progress")
s("progress_of_target", "Progres", "/ {target} hari", "/ {target} days")
s("progress_summary", "Progres", "Hari ke-{day} sejak mulai · {slips} hari terpeleset, semuanya kamu lanjutkan.", "Day {day} since you started · {slips} slips, and you kept going after every one.", "PLURAL in EN for {slips}. When slips = 0, use the next row.")
s("progress_summary_noslip", "Progres", "Hari ke-{day} sejak mulai.", "Day {day} since you started.", "", "NEW")
s("progress_legend_future", "Progres", "Belum dijalani", "Not yet")
s("progress_bar_caption", "Progres", "Makin tinggi batang, makin banyak sholat dan check-in di hari itu.", "The taller the bar, the more prayers and check-ins that day.")
s("progress_sel_title", "Progres", "Hari ke-{n} · {date}", "Day {n} · {date}")
s("progress_sel_sub", "Progres", "{hijri} · sholat {done}/5", "{hijri} · prayers {done}/5")
s("progress_stat_prayer", "Progres", "sholat terjaga", "prayers kept")
s("progress_stat_checkin", "Progres", "hari check-in", "check-in days")
s("progress_stat_jeda", "Progres", "jeda berhasil", "pauses completed")
s('progress_plus_card_title', 'Progres', 'Pola lengkap', 'Your full patterns', '', "NEW")
s('progress_plus_card_sub', 'Progres', 'Hari, pemicu, dan suasana hati di balik terpeleset.', 'The days, triggers and moods behind slips.', '', "NEW")
s('insights_title', 'Pola lengkap', 'Pola lengkap', 'Your patterns', '', "NEW")
s('insights_sub', 'Pola lengkap', 'Dihitung di HP-mu dari catatan harianmu. Ini gambaran, bukan ramalan.', 'Worked out on your phone from your own logs. A picture, not a prediction.', 'Descriptive only, never predictive.', "NEW")
s('insights_not_enough', 'Pola lengkap', 'Butuh {n} hari catatan sebelum pola bisa terlihat. Sekarang baru {done} hari. Teruskan, pelan-pelan.', "We need {n} days of logs before patterns show. You're at {done} so far. Keep going, gently.", '', "NEW")
s('insights_none', 'Pola lengkap', 'Belum ada pola yang jelas. Itu tidak apa-apa; polanya akan dicari lagi seiring catatanmu bertambah.', "No clear pattern yet, and that's fine. We'll look again as your log grows.", '', "NEW")
s('insights_locked', 'Pola lengkap', 'Pola lengkap adalah fitur Plus.', 'Your full patterns are a Plus feature.', '', "NEW")
s('insights_locked_cta', 'Pola lengkap', 'Lihat Plus', 'See Plus', '', "NEW")
s('insight_weekday', 'Pola lengkap', 'Terpeleset paling sering terjadi pada hari {weekday} ({n}% dari semuanya).', 'Slips happen most often on {weekday}s ({n}% of them).', '{weekday} is the localized day name.', "NEW")
s('insight_trigger', 'Pola lengkap', 'Pemicu yang paling sering menyertai terpeleset: {trigger} ({count} dari {n} kali dicatat).', 'The trigger that most often came with a slip: {trigger} ({count} of {n} times logged).', '{trigger} is the existing trigger label.', "NEW")
s('insight_mood', 'Pola lengkap', 'Sehari sebelum {count} dari {n} terpeleset, kamu mencatat perasaan: {mood}.', "The day before {count} of {n} slips, you'd noted feeling: {mood}.", '{mood} is the existing mood label.', "NEW")
s('insight_prayer', 'Pola lengkap', 'Di hari ketika kelima salat tercatat, terpeleset lebih jarang ({n}% dibanding {count}%).', 'On days you logged all five prayers, slips were rarer ({n}% vs {count}%).', 'n = rate on full-prayer days, count = rate on other days.', "NEW")
s('insight_action_jeda', 'Pola lengkap', 'Siapkan Jeda', 'Plan a Jeda', '', "NEW")
s('insight_action_sholat', 'Pola lengkap', 'Buka catatan salat', 'Open the prayer log', '', "NEW")
s('insight_action_jurnal', 'Pola lengkap', 'Tulis jurnal', 'Write in your journal', '', "NEW")
s("program_d1_prompt", "Program", 'Kapan biasanya dorongan itu datang? Ingat satu waktu saja.', 'When does the urge usually come? Think of one time.', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d1_action", "Program", 'Buka Progress dan lihat batang harianmu tanpa menghakimi diri.', 'Open Progress and look at your daily bars without judging yourself.', "Own wording, one small action.", "NEW")
s("program_d2_prompt", "Program", 'Apa yang kamu rasakan sebelum dorongan muncul: bosan, lelah, atau sepi?', 'What do you feel just before an urge: boredom, tiredness or loneliness?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d2_action", "Program", 'Tulis satu perasaan itu di jurnal.', 'Write that feeling in your journal.', "Own wording, one small action.", "NEW")
s("program_d3_prompt", "Program", 'Apa yang ingin kamu lindungi dengan berhenti? Sebut satu hal.', 'What do you want to protect by quitting? Name one thing.', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d3_action", "Program", 'Baca ulang niatmu, lalu ucapkan alhamdulillah untuk satu hal baik hari ini.', 'Re-read your intention, then say alhamdulillah for one good thing today.', "Own wording, one small action.", "NEW")
s("program_d4_prompt", "Program", 'Tempat mana yang paling rawan bagimu?', 'Which place is hardest for you?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d4_action", "Program", 'Pilih satu tempat dan tinggalkan HP di luar saat kamu berada di sana.', "Pick one place and leave your phone outside when you're there.", "Own wording, one small action.", "NEW")
s("program_d5_prompt", "Program", 'Jam berapa HP paling sering menjadi satu-satunya temanmu?', 'At what hour is your phone most often your only company?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d5_action", "Program", 'Atur satu pengingat atau jadwal blokir pada jam itu.', 'Set a reminder or a blocking schedule for that hour.', "Own wording, one small action.", "NEW")
s("program_d6_prompt", "Program", 'Apa yang kamu lakukan setelah dorongan lewat, dan bagaimana rasanya?', 'What do you do after an urge passes, and how does it feel?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d6_action", "Program", 'Coba satu sesi Jeda dan perhatikan dorongan naik, lalu turun.', 'Try one Jeda session and watch the urge rise, then fall.', "Own wording, one small action.", "NEW")
s("program_d7_prompt", "Program", 'Apa satu hal yang berjalan baik minggu ini, sekecil apa pun?', 'What is one thing that went well this week, however small?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d7_action", "Program", 'Ucapkan syukur kepada Allah untuk hal itu.', 'Thank Allah for it.', "Own wording, one small action.", "NEW")
s("program_d8_prompt", "Program", 'Aplikasi apa yang paling sering menyeretmu ke arah yang tidak kamu inginkan?', "Which app most often pulls you somewhere you don't want to go?", "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d8_action", "Program", 'Tambahkan satu aplikasi itu ke daftar blokir.', 'Add that app to your block list.', "Own wording, one small action.", "NEW")
s("program_d9_prompt", "Program", 'Kapan terakhir kamu tidur cukup, dan bagaimana pengaruhnya pada dorongan?', 'When did you last sleep enough, and how did it affect the urges?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d9_action", "Program", 'Tentukan jam tidur malam ini dan taruh HP jauh dari kasur.', "Pick tonight's bedtime and keep your phone away from the bed.", "Own wording, one small action.", "NEW")
s("program_d10_prompt", "Program", 'Siapa yang bisa kamu hubungi saat berat, tanpa harus menceritakan semuanya?', "Who could you reach out to when it's heavy, without telling everything?", "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d10_action", "Program", 'Kirim satu pesan ringan kepada orang yang baik untukmu.', 'Send one light message to someone who is good for you.', "Own wording, one small action.", "NEW")
s("program_d11_prompt", "Program", 'Apa yang bisa kamu lakukan dalam lima menit pertama saat bosan?', 'What could you do in the first five minutes of boredom?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d11_action", "Program", 'Tulis tiga kegiatan pengganti, misalnya jalan, berwudu, atau membaca.', 'List three replacements, like a walk, wudu or reading.', "Own wording, one small action.", "NEW")
s("program_d12_prompt", "Program", 'Bagaimana rasanya menjauh dari layar selama satu jam?', 'How does it feel to step away from screens for an hour?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d12_action", "Program", 'Coba satu jam tanpa layar hari ini.', 'Try one screen-free hour today.', "Own wording, one small action.", "NEW")
s("program_d13_prompt", "Program", 'Kebiasaan apa yang biasanya muncul bersama dorongan: begadang, menggulir tanpa henti?', 'What habit usually travels with the urge: staying up late, endless scrolling?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d13_action", "Program", 'Ubah satu kebiasaan kecil itu hari ini.', 'Change that one small habit today.', "Own wording, one small action.", "NEW")
s("program_d14_prompt", "Program", 'Apa yang kamu pelajari dari dua minggu ini?', 'What have you learned from these two weeks?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d14_action", "Program", 'Baca dzikir pagi atau petang sampai selesai.', 'Read the morning or evening dhikr all the way through.', "Own wording, one small action.", "NEW")
s("program_d15_prompt", "Program", 'Apa arti izzah bagimu, dan seperti apa dirimu saat merasakannya?', 'What does izzah mean to you, and who are you when you feel it?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d15_action", "Program", 'Baca satu bacaan dari kategori Cemas & berat hati.', 'Read one reading from Worry & heaviness.', "Own wording, one small action.", "NEW")
s("program_d16_prompt", "Program", 'Kapan terakhir kamu merasa tenang, dan apa yang kamu lakukan sebelumnya?', 'When did you last feel calm, and what did you do just before?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d16_action", "Program", 'Ulangi satu hal itu hari ini.', 'Repeat that one thing today.', "Own wording, one small action.", "NEW")
s("program_d17_prompt", "Program", 'Bagaimana kamu berbicara pada dirimu saat gagal? Maukah kamu berbicara begitu pada sahabat?', 'How do you talk to yourself when you fail? Would you talk to a friend that way?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d17_action", "Program", 'Tulis satu kalimat yang lebih lembut untuk dirimu.', 'Write one gentler sentence for yourself.', "Own wording, one small action.", "NEW")
s("program_d18_prompt", "Program", 'Adakah beban yang ingin kamu serahkan kepada Allah hari ini?', "Is there a weight you'd like to hand over to Allah today?", "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d18_action", "Program", 'Baca satu bacaan dari kategori Taubat & ampunan.', 'Read one reading from Repentance & forgiveness.', "Own wording, one small action.", "NEW")
s("program_d19_prompt", "Program", 'Salat mana yang paling sulit kamu jaga, dan apa yang membuatnya sulit?', 'Which prayer is hardest to keep, and what makes it hard?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d19_action", "Program", 'Siapkan satu hal kecil sebelum salat itu, misalnya alarm atau tempat yang rapi.', 'Prepare one small thing before that prayer, like an alarm or a tidy spot.', "Own wording, one small action.", "NEW")
s("program_d20_prompt", "Program", 'Apa yang membuat harimu bermakna selain menjauhi yang salah?', "What gives your day meaning besides avoiding what's wrong?", "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d20_action", "Program", 'Lakukan satu kebaikan kecil untuk orang lain.', 'Do one small kindness for someone else.', "Own wording, one small action.", "NEW")
s("program_d21_prompt", "Program", 'Apa yang berubah dari dirimu sejak hari pertama?', 'What has changed in you since day one?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d21_action", "Program", 'Baca ulang jurnalmu dari awal.', 'Re-read your journal from the beginning.', "Own wording, one small action.", "NEW")
s("program_d22_prompt", "Program", 'Apa rencanamu saat dorongan kuat datang malam ini?', "What's your plan if a strong urge comes tonight?", "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d22_action", "Program", 'Tulis rencana tiga langkah, misalnya Jeda, berwudu, pindah tempat.', 'Write a three-step plan, such as Jeda, wudu, change places.', "Own wording, one small action.", "NEW")
s("program_d23_prompt", "Program", 'Apa tanda awal bahwa kamu mulai goyah?', "What is the early sign that you're starting to wobble?", "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d23_action", "Program", 'Pilih satu tanda dan putuskan apa yang kamu lakukan saat itu muncul.', "Pick one sign and decide what you'll do when it appears.", "Own wording, one small action.", "NEW")
s("program_d24_prompt", "Program", 'Jika suatu hari kamu terpeleset, apa yang ingin kamu katakan pada dirimu saat itu?', 'If you slip one day, what would you want to say to yourself then?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d24_action", "Program", 'Tulis surat singkat untuk dirimu di hari yang berat. Terpeleset bukan akhir.', 'Write a short letter to yourself for a heavy day. A slip is not the end.', "Own wording, one small action.", "NEW")
s("program_d25_prompt", "Program", 'Siapa atau apa yang membuatmu ingin terus melangkah?', 'Who or what makes you want to keep going?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d25_action", "Program", 'Sebut mereka dalam doamu hari ini.', 'Mention them in your dua today.', "Own wording, one small action.", "NEW")
s("program_d26_prompt", "Program", 'Kebiasaan baik mana yang ingin kamu jaga setelah program ini?', 'Which good habit do you want to keep after this program?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d26_action", "Program", 'Pilih satu dan masukkan ke jadwal hariannya.', 'Pick one and put it in your daily schedule.', "Own wording, one small action.", "NEW")
s("program_d27_prompt", "Program", 'Apa yang kamu butuhkan agar bisa jujur pada dirimu saat berat?', "What do you need to be honest with yourself when it's heavy?", "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d27_action", "Program", 'Baca satu bacaan dari kategori Bisikan & perlindungan.', 'Read one reading from Whispers & protection.', "Own wording, one small action.", "NEW")
s("program_d28_prompt", "Program", 'Bagian mana dari perjalanan ini yang paling kamu hargai?', 'Which part of this journey do you value most?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d28_action", "Program", 'Beri dirimu satu penghargaan kecil yang halal.', 'Give yourself one small, halal reward.', "Own wording, one small action.", "NEW")
s("program_d29_prompt", "Program", 'Apa yang akan kamu katakan pada dirimu 30 hari lalu?', 'What would you tell yourself from 30 days ago?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d29_action", "Program", 'Tuliskan di jurnal.', 'Write it in your journal.', "Own wording, one small action.", "NEW")
s("program_d30_prompt", "Program", 'Apa langkahmu berikutnya setelah hari ke-30?', 'What is your next step after day 30?', "Own wording, neutral, no pressure. Needs native-speaker and ustadz review.", "NEW")
s("program_d30_action", "Program", 'Syukuri perjalanan ini dan tetapkan target barumu di Pengaturan.', 'Be grateful for this journey and set a new goal in Settings.', "Own wording, one small action.", "NEW")
s("program_title", "Program", 'Program 30 hari', '30-day program', "", "NEW")
s("program_sub", "Program", 'Satu langkah kecil setiap hari. Hari yang terlewat menunggu, tidak ada yang hilang.', 'One small step a day. A missed day simply waits; nothing is lost.', "", "NEW")
s("program_progress", "Program", '{done} dari 30 hari selesai', '{done} of 30 days done', "", "NEW")
s("program_start", "Program", 'Mulai program', 'Start the program', "", "NEW")
s("program_day", "Program", 'Hari {day}', 'Day {day}', "", "NEW")
s("program_status_done", "Program", 'Selesai', 'Done', "", "NEW")
s("program_status_today", "Program", 'Hari ini', 'Today', "", "NEW")
s("program_status_waiting", "Program", 'Menunggu', 'Waiting', "", "NEW")
s("program_status_locked", "Program", 'Belum dibuka', 'Not yet', "", "NEW")
s("program_mark_done", "Program", 'Tandai selesai', 'Mark as done', "", "NEW")
s("program_reflect", "Program", 'Renungkan', 'Reflect', "", "NEW")
s("program_do", "Program", 'Lakukan', 'Do', "", "NEW")
s("program_read", "Program", 'Buka bacaan', 'Open the reading', "", "NEW")
s("program_locked_plus", "Program", 'Hari 2 sampai 30 adalah fitur Plus.', 'Days 2 to 30 are a Plus feature.', "", "NEW")
s("program_week_1", "Program", 'Minggu 1 · Mengenali', 'Week 1 · Noticing', "", "NEW")
s("program_week_2", "Program", 'Minggu 2 · Menata sekitar', 'Week 2 · Shaping your surroundings', "", "NEW")
s("program_week_3", "Program", 'Minggu 3 · Menguatkan hati', 'Week 3 · Strengthening the heart', "", "NEW")
s("program_week_4", "Program", 'Minggu 4 · Bertahan dan kembali', 'Week 4 · Staying steady and returning', "", "NEW")
s("program_card_title", "Program", 'Program 30 hari', '30-day program', "", "NEW")
s("program_card_sub", "Program", 'Satu langkah kecil setiap hari.', 'One small step every day.', "", "NEW")
s("progress_insight_title", "Progres", "Pola yang terlihat", "A pattern we noticed")
s("progress_insight_body", "Progres", "Dorongan biasanya datang antara pukul {start} dan {end}. Mau diingatkan dzikir sebelum tidur?", "Urges usually hit between {start} and {end}. Want a dhikr reminder before bed?", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("progress_remind_cta", "Progres", "Ingatkan jam {time}", "Remind me at {time}")
s("progress_remind_on", "Progres", "✓ Diingatkan jam {time}", "✓ Reminder set for {time}")

# Sholat
s("sholat_title", "Sholat", "Sholat hari ini", "Today's prayers")
s("sholat_of_five", "Sholat", "/ 5", "/ 5")
s("sholat_location", "Sholat", "{city} · {hijri}", "{city} · {hijri}")
s("sholat_footer", "Sholat", "Check-in setelah sholat ikut membuat batang hari ini lebih tinggi.", "Checking in after each prayer makes today's bar taller.")
s("sholat_location_pick", "Sholat", "Pilih kota", "Choose city", "Fallback when location is off or denied.", "NEW")
s("sholat_use_location", "Sholat", "Pakai lokasi sekarang", "Use current location", "", "NEW")
s("sholat_set_location_title", "Sholat", "Atur lokasimu", "Set your location", "Empty state while no location is set.", "NEW")
s("sholat_set_location_body", "Sholat", "Waktu shalat dihitung di HP-mu dari lokasimu. Tidak ada yang dikirim ke mana pun.", "Prayer times are calculated on your phone from your location. Nothing is sent anywhere.", "", "NEW")
s("sholat_change_location", "Sholat", "Ubah", "Change", "Small action next to the city name.", "NEW")
s("prayer_fajr", "Prayer names", "Subuh", "Fajr")
s("prayer_dhuhr", "Prayer names", "Dzuhur", "Dhuhr")
s("prayer_asr", "Prayer names", "Ashar", "Asr")
s("prayer_maghrib", "Prayer names", "Maghrib", "Maghrib")
s("prayer_isha", "Prayer names", "Isya", "Isha")

# Dzikir
s("dzikir_title", "Dzikir", "Dzikir setelah sholat", "Dhikr after prayer")
s("dzikir_subtitle", "Dzikir", "Ucapkan tiap kalimat 33 kali. Ketuk sekali untuk setiap hitungan.", "Say each phrase 33 times. Tap once for every count.", "One-line instruction under the phrase chips.", "NEW")
s("dzikir_hint", "Dzikir", "dari 33 · ketuk", "of 33 · tap")
s("dzikir_done", "Dzikir", "selesai · 99", "done · 99")
# Dzikir pagi & petang
s("lib_bismika_amut_src", "Dzikir", 'Hisnul Muslim, bab 28', 'Hisn al-Muslim, ch. 28', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_bismika_rabbi_src", "Dzikir", 'Hisnul Muslim, bab 28', 'Hisn al-Muslim, ch. 28', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_qini_src", "Dzikir", 'Hisnul Muslim, bab 28', 'Hisn al-Muslim, ch. 28', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_atamana_src", "Dzikir", 'Hisnul Muslim, bab 28', 'Hisn al-Muslim, ch. 28', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_ahyana_src", "Dzikir", 'Hisnul Muslim, bab 1', 'Hisn al-Muslim, ch. 1', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_afani_src", "Dzikir", 'Hisnul Muslim, bab 1', 'Hisn al-Muslim, ch. 1', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_abduka_src", "Dzikir", 'Hisnul Muslim, bab 34', 'Hisn al-Muslim, ch. 34', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_hamm_src", "Dzikir", 'Hisnul Muslim, bab 34', 'Hisn al-Muslim, ch. 34', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_adzim_halim_src", "Dzikir", 'Hisnul Muslim, bab 35', 'Hisn al-Muslim, ch. 35', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_rahmataka_src", "Dzikir", 'Hisnul Muslim, bab 35', 'Hisn al-Muslim, ch. 35', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_yunus_src", "Dzikir", 'Hisnul Muslim, bab 35', 'Hisn al-Muslim, ch. 35', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_allah_rabbi_src", "Dzikir", 'Hisnul Muslim, bab 35', 'Hisn al-Muslim, ch. 35', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_sahl_src", "Dzikir", 'Hisnul Muslim, bab 43', 'Hisn al-Muslim, ch. 43', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_qadar_src", "Dzikir", 'Hisnul Muslim, bab 46', 'Hisn al-Muslim, ch. 46', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_zalamna_src", "Dzikir", "QS. Al A'raf: 23", 'Quran 7:23', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_astaghfirullah_src", "Dzikir", 'Hisnul Muslim, bab 25', 'Hisn al-Muslim, ch. 25', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_astaghfir_azim_src", "Dzikir", 'Hisnul Muslim, bab 129', 'Hisn al-Muslim, ch. 129', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_audzu_src", "Dzikir", 'Hisnul Muslim, bab 82', 'Hisn al-Muslim, ch. 82', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_amantu_src", "Dzikir", 'Hisnul Muslim, bab 40', 'Hisn al-Muslim, ch. 40', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_awwal_src", "Dzikir", 'QS. Al Hadid: 3', 'Quran 57:3', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("lib_kalimat_ghadab_src", "Dzikir", 'Hisnul Muslim, bab 30', 'Hisn al-Muslim, ch. 30', "Reference line under each dhikr. Hisn chapter numbers follow the book; per-hadith grading not shown.", "NEW")
s("dhikr_cat_sleep_title", "Dzikir", 'Tidur & bangun', 'Sleep & waking', "", "NEW")
s("dhikr_cat_sleep_desc", "Dzikir", 'Sebelum tidur dan saat bangun', 'Before sleep and on waking', "", "NEW")
s("dhikr_cat_worry_title", "Dzikir", 'Cemas & berat hati', 'Worry & heaviness', "", "NEW")
s("dhikr_cat_worry_desc", "Dzikir", 'Saat pikiran terasa sesak', 'When your mind feels tight', "", "NEW")
s("dhikr_cat_forgive_title", "Dzikir", 'Taubat & ampunan', 'Repentance & forgiveness', "", "NEW")
s("dhikr_cat_forgive_desc", "Dzikir", 'Saat ingin kembali kepada Allah', 'When you want to return to Allah', "", "NEW")
s("dhikr_cat_protect_title", "Dzikir", 'Bisikan & perlindungan', 'Whispers & protection', "", "NEW")
s("dhikr_cat_protect_desc", "Dzikir", 'Saat godaan atau keraguan datang', 'When temptation or doubt comes', "", "NEW")
s("dhikr_hub_more", "Dzikir", "Lebih banyak", "More", "Section header for the Plus library categories.", "NEW")
s("dhikr_hub_title", "Dzikir", "Dzikir", "Dhikr", "", "NEW")
s("dhikr_hub_subtitle", "Dzikir", "Pilih dzikir yang ingin kamu baca.", "Pick the dhikr you want to read.", "", "NEW")
s("dhikr_morning_title", "Dzikir", "Dzikir pagi", "Morning dhikr", "", "NEW")
s("dhikr_morning_desc", "Dzikir", "Setelah Subuh sampai matahari naik", "After Fajr until the sun is up", "Time window needs ustadz review.", "NEW")
s("dhikr_evening_title", "Dzikir", "Dzikir petang", "Evening dhikr", "", "NEW")
s("dhikr_evening_desc", "Dzikir", "Setelah Asar sampai Maghrib", "After Asr until Maghrib", "Time window needs ustadz review.", "NEW")
s("dhikr_after_prayer_desc", "Dzikir", "Tasbih 33× setelah sholat", "33× tasbih after prayer", "", "NEW")
s("dhikr_now", "Dzikir", "Sekarang", "Now", "Badge on the session that fits the current time.", "NEW")
s("dhikr_progress", "Dzikir", "{step} / {n}", "{step} / {n}", "Reader progress.")
s("dhikr_repeat", "Dzikir", "Baca {count}×", "Read {count}×", "", "NEW")
s("dhikr_count_hint", "Dzikir", "dari {n} · ketuk", "of {n} · tap", "", "NEW")
s("dhikr_done_today", "Dzikir", "Sudah dibaca", "Read today", "Badge on a session finished today.", "NEW")
s("dhikr_next", "Dzikir", "Lanjut", "Next", "Shown instead of the tap counter for dhikr read once.", "NEW")
s("dhikr_src_ayat_kursi", "Dzikir", "QS. Al Baqarah: 255", "Quran 2:255", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_ikhlas", "Dzikir", "QS. Al Ikhlas: 1-4", "Quran 112:1-4", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_falaq", "Dzikir", "QS. Al Falaq: 1-5", "Quran 113:1-5", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_nas", "Dzikir", "QS. An Naas: 1-6", "Quran 114:1-6", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_mulku", "Dzikir", "HR. Muslim no. 2723", "Hadith: Muslim 2723", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_bika", "Dzikir", "HR. Tirmidzi no. 3391, Abu Daud no. 5068", "Hadith: Tirmidhi 3391, Abu Dawud 5068", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_istighfar", "Dzikir", "HR. Bukhari no. 6306", "Hadith: Bukhari 6306", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_saksi", "Dzikir", "HR. Abu Daud no. 5069", "Hadith: Abu Dawud 5069", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_bismillah", "Dzikir", "HR. Abu Daud no. 5088, Tirmidzi no. 3388", "Hadith: Abu Dawud 5088, Tirmidhi 3388", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_radhitu", "Dzikir", "HR. Abu Daud no. 5072, Tirmidzi no. 3389", "Hadith: Abu Dawud 5072, Tirmidhi 3389", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_yahayyu", "Dzikir", "HR. An Nasai (Al Kubro), Al Hakim 1: 545", "Hadith: an-Nasa'i (al-Kubra), al-Hakim 1:545", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_tasbih100", "Dzikir", "HR. Muslim no. 2692", "Hadith: Muslim 2692", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_src_kalimat", "Dzikir", "HR. Ahmad 2: 290", "Hadith: Ahmad 2:290", "Hadith/Quran reference line under each dhikr.", "NEW")
s("dhikr_skip", "Dzikir", "Lewati", "Skip", "", "NEW")
s("dhikr_done_title", "Dzikir", "Selesai. Semoga Allah menerimanya.", "Done. May Allah accept it.", "Needs native/ustadz review.", "NEW")
s("dhikr_done_cta", "Dzikir", "Kembali", "Back", "", "NEW")
s("dzikir_footer", "Dzikir", "Getar halus setiap 33. Bisa juga pakai tombol volume.", "A gentle vibration every 33. You can also use the volume buttons.")
s("dzikir_reset_cd", "Dzikir", "Ulangi dari awal", "Start over", "Content description for ↺.", "NEW")

# Doa
s("doa_title", "Doa", "Doa saat goyah", "Duas for shaky moments")
s("doa_subtitle", "Doa", "Baca pelan-pelan. Tidak perlu hafal, cukup hadirkan hati.", "Read slowly. No need to memorize. Just bring your heart.")

# Jurnal
s("jurnal_title", "Jurnal", "Jurnal", "Journal")
s("jurnal_question", "Jurnal", "Bagaimana hatimu hari ini?", "How is your heart today?")
s("mood_strong", "Jurnal", "Kuat", "Strong")
s("mood_okay", "Jurnal", "Biasa", "Okay")
s("mood_shaky", "Jurnal", "Goyah", "Shaky")
s("mood_heavy", "Jurnal", "Berat", "Heavy")
s("jurnal_placeholder", "Jurnal", "Tulis sedikit. Apa yang membantu, apa yang berat…", "Write a little. What helped, what felt heavy…")
s("jurnal_locked_note", "Jurnal", "Terkunci dengan PIN. Hanya kamu yang bisa membaca.", "Locked with your PIN. Only you can read it.")
s("common_save", "Jurnal", "Simpan", "Save")
s("jurnal_saved_toast", "Jurnal", "Tersimpan. Terima kasih sudah jujur pada dirimu.", "Saved. Thank you for being honest with yourself.")
s("jurnal_earlier", "Jurnal", "Sebelumnya", "Earlier")
s("jurnal_entry_meta", "Jurnal", "{weekday} · {mood}", "{weekday} · {mood}")
s("jurnal_empty", "Jurnal", "Belum ada catatan. Tulisan pertamamu akan muncul di sini.", "No entries yet. Your first one will show up here.", "Empty state (design shows sample entries only).", "NEW")

# Mulai lagi
s("mulai_title", "Mulai lagi", "Terpeleset bukan akhir. Bertaubatlah dan mulai lagi.", "A slip isn't the end. Make tawbah and begin again.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("mulai_body", "Mulai lagi", "{kept} hari porn-free kamu tetap tersimpan. Streak mulai lagi dari hari ini, dan itu tidak apa-apa.", "Your {kept} porn-free days are still saved. Your streak starts again today, and that is okay.", "{kept} is the total clean days, not the streak.", "NEW")
s("mulai_step_1", "Mulai lagi", "Istighfar", "Istighfar")
s("mulai_step_1_desc", "Mulai lagi", "Astaghfirullāh, 3×", "Astaghfirullāh, 3×")
s("mulai_step_2", "Mulai lagi", "Wudhu & sholat taubat", "Wudu & the prayer of repentance")
s("mulai_step_2_desc", "Mulai lagi", "2 rakaat, kapan pun kamu siap", "2 rak‘ahs, whenever you're ready")
s("mulai_step_3", "Mulai lagi", "Satu langkah kecil", "One small step")
s("mulai_step_3_desc", "Mulai lagi", "Hapus satu pemicu, misalnya satu aplikasi", "Remove one trigger, like a single app")
s("mulai_triggers_title", "Mulai lagi", "Apa pemicunya? (hanya untukmu)", "What triggered it? (just for you)")
s("trigger_alone_night", "Mulai lagi", "Sendirian malam", "Alone at night")
s("trigger_bored", "Mulai lagi", "Bosan", "Bored")
s("trigger_work_stress", "Mulai lagi", "Stres kerja", "Work stress")
s("trigger_social", "Mulai lagi", "Media sosial", "Social media")
s("trigger_tired", "Mulai lagi", "Lelah", "Tired")
s("trigger_no_sleep", "Mulai lagi", "Sulit tidur", "Couldn't sleep")
s("mulai_cta", "Mulai lagi", "Mulai lagi hari ini", "Begin again today")
s("mulai_close_cd", "Mulai lagi", "Tutup", "Close", "Content description for ✕.", "NEW")

# 04 Lindungi
s("protect_title", "Lindungi", "Lindungi", "Protect")
s("protect_desc", "Lindungi", "Aplikasi yang kamu pilih diblokir di jam-jam rawan. Ini ikhtiarmu, bersama doamu.", "Apps you choose are blocked during risky hours. It's your ikhtiar, alongside your dua.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("protect_schedule", "Lindungi", "Jadwal", "Schedule")
s("slot_tag_risky", "Lindungi", "Rawan", "High-risk")
s("slot_tag_optional", "Lindungi", "Opsional", "Optional")
s("slot_tag_auto", "Lindungi", "Otomatis", "Automatic")
s("slot_1_desc", "Lindungi", "Setiap hari · dari pola jedamu", "Every day · based on your pauses")
s("slot_2_desc", "Lindungi", "Senin–Jumat · jam sepi di kantor", "Mon–Fri · quiet hours at work")
s("slot_3_title", "Lindungi", "Saat sendirian di rumah", "When alone at home", "Needs location permission + geofencing. Proposal: leave out of v1.")
s("slot_3_desc", "Lindungi", "Saat lokasi Rumah & tidak ada jadwal", "When you're at Home & nothing is scheduled")
s("protect_locked_apps", "Lindungi", "Yang dikunci · {n} aplikasi", "Locked · {n} apps", "PLURAL in EN (1 app).")
s("protect_add_app", "Lindungi", "+ Tambah aplikasi", "+ Add app", "Opens the installed-app picker (replaces iOS FamilyActivityPicker).", "NEW")
s("protect_when_opened", "Lindungi", "Saat dibuka", "When opened")
s("mode_gentle", "Lindungi", "Pengingat lembut", "Gentle reminder")
s("mode_gentle_desc", "Lindungi", "Muncul pesan, tetap bisa lanjut", "A message appears, you can still continue")
s("mode_pause", "Lindungi", "Jeda 60 detik dulu", "60-second pause first")
s("mode_pause_desc", "Lindungi", "Napas dulu, lalu boleh buka 5 menit", "Breathe first, then it opens for 5 minutes")
s("mode_full", "Lindungi", "Kunci penuh", "Full lock")
s("mode_full_desc", "Lindungi", "Tidak bisa dibuka sampai jadwal selesai", "Can't be opened until the schedule ends")
s("protect_preview_shield", "Lindungi", "Lihat tampilan saat terkunci", "Preview the locked screen")
s("keeprun_title", "Lindungi", "Biarkan Izzah tetap berjalan", "Keep Izzah running", "Xiaomi/Redmi/POCO only. Written for the Android build, needs review.", "NEW")
s("keeprun_desc", "Lindungi", "HP-mu bisa menghentikan Izzah di latar belakang. Izinkan Autostart dan lepas batas baterai supaya pemblokiran aplikasi tetap berfungsi.", "Your phone may stop Izzah in the background. Allow Autostart and remove the battery limit so app blocking keeps working.", "NEW Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("keeprun_autostart", "Lindungi", "Izinkan Autostart", "Allow Autostart", "Opens the vendor Autostart screen.", "NEW")
s("keeprun_battery", "Lindungi", "Lepas batas baterai", "Remove battery limit", "Opens the vendor battery screen.", "NEW")
s("keeprun_done", "Lindungi", "Sudah kuatur", "All set", "Hides the card for good.", "NEW")
s("apppicker_title", "Pilih aplikasi", "Pilih aplikasi", "Choose apps", "Title of the app picker opened from Protect. Needs review.", "NEW")
s("apppicker_suggested", "Pilih aplikasi", "Disarankan untuk diblokir", "Recommended to block", "Header over the installed apps people most often block (social, video, browsers).", "NEW")
s("apppicker_all", "Pilih aplikasi", "Aplikasi lain ({count})", "Other apps ({count})", "Collapsible header over the rest of the installed apps; {count} is how many.", "NEW")
s("apppicker_search", "Pilih aplikasi", "Cari aplikasi", "Search apps", "Search field placeholder.", "NEW")
s("apppicker_subtitle", "Pilih aplikasi", "Aplikasi yang paling sering diblokir ada di atas.", "The apps people block most often are at the top.", "", "NEW")
s("apppicker_select_all", "Pilih aplikasi", "Pilih semua yang disarankan", "Select all recommended", "", "NEW")
s("apppicker_clear_all", "Pilih aplikasi", "Batalkan yang disarankan", "Clear recommended", "Shown instead of the select-all button once every recommended app is selected.", "NEW")
s("apppicker_save_count", "Pilih aplikasi", "Simpan ({count})", "Save ({count})", "", "NEW")
s("slot_edit_from", "Lindungi", "Dari", "From", "Label above the start time picker in the schedule editor. Needs review.", "NEW")
s("slot_edit_to", "Lindungi", "Sampai", "To", "Label above the end time picker in the schedule editor. Needs review.", "NEW")

# Terkunci
s("shield_label", "Layar terkunci", "Jam blokir · sampai {time}", "Blocked hours · until {time}", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("shield_title", "Layar terkunci", "Sudah larut. Istirahat dulu, yuk.", "It's late. Time to rest, okay?", "Fits a late-night slot only. A daytime variant is proposed below.")
s("shield_title_day", "Layar terkunci", "Bismillah. Tarik napas dulu, yuk.", "Bismillah. Take a breath first.", "NEW Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("shield_body", "Layar terkunci", "Kamu sendiri yang memasang blokir ini, saat pikiranmu sedang jernih.", "You set this block yourself, when you were thinking clearly.", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("shield_take_jeda", "Layar terkunci", "Ambil jeda 60 detik", "Take a 60-second pause")
s("shield_close_app", "Layar terkunci", "Tutup aplikasi", "Close the app")
s("shield_continue", "Layar terkunci", "Tetap lanjutkan", "Continue anyway", "Needed for 'Pengingat lembut' mode, where the design has no continue button.", "NEW")
s("shield_note_gentle", "Layar terkunci", "Kamu tetap bisa melanjutkan jika memang perlu", "You can still continue if you really need to")
s("shield_note_pause", "Layar terkunci", "Setelah jeda, aplikasi terbuka 5 menit", "After the pause, the app opens for 5 minutes")
s("shield_note_full", "Layar terkunci", "Terbuka lagi pukul {time}", "Opens again at {time}")

# Pengaturan
s("settings_title", "Pengaturan", "Pengaturan", "Settings")
s("settings_profile_title", "Pengaturan", "Akun anonim", "Anonymous account")
s("settings_profile_sub", "Pengaturan", "Tanpa email · data hanya di HP ini", "No email · data stays on this phone")
s("settings_group_privacy", "Pengaturan", "Privasi", "Privacy")
s("settings_pin_lock", "Pengaturan", "Kunci PIN", "PIN lock", "PIN is always on; only the fingerprint is optional.", "NEW")
s("settings_pin_always_on", "Pengaturan", "Selalu aktif", "Always on", "", "NEW")
s("settings_fingerprint", "Pengaturan", "Buka dengan sidik jari", "Unlock with fingerprint", "Row is hidden when the phone has no biometrics.", "NEW")
s("settings_disguise", "Pengaturan", "Ikon & nama samaran", "Disguised icon & name")
s('settings_plus_title', 'Pengaturan', 'Izzah Plus', 'Izzah Plus', 'Brand-style name, same in both languages.', "NEW")
s('settings_plus_active', 'Pengaturan', 'Aktif', 'Active', '', "NEW")
s('plus_badge', 'Plus', 'Plus', 'Plus', 'Small badge on locked items. Same in both languages.', "NEW")
s('paywall_title', 'Plus', 'Izzah Plus', 'Izzah Plus', '', "NEW")
s('paywall_subtitle', 'Plus', 'Inti pemulihan tetap gratis. Plus menambah perlindungan dan kedalaman.', 'Core recovery stays free. Plus adds protection and depth.', '', "NEW")
s('paywall_perk_disguise', 'Plus', 'Ikon & nama samaran', 'Disguised icon & name', '', "NEW")
s('paywall_perk_disguise_sub', 'Plus', 'Tampil sebagai Steps, Focus, atau Notes di layar HP-mu.', 'Show up as Steps, Focus or Notes on your home screen.', '', "NEW")
s('paywall_perk_insights', 'Plus', 'Pola lengkap', 'Your full patterns', '', "NEW")
s('paywall_perk_insights_sub', 'Plus', 'Hari, pemicu, dan suasana hati di balik terpeleset, dihitung di HP-mu.', 'The days, triggers and moods behind slips, worked out on your phone.', '', "NEW")
s('paywall_perk_program', 'Plus', 'Program 30 hari', '30-day program', '', "NEW")
s('paywall_perk_program_sub', 'Plus', 'Satu langkah kecil setiap hari. Hari yang terlewat menunggu.', 'One small step a day. A missed day simply waits.', '', "NEW")
s('paywall_perk_library', 'Plus', 'Perpustakaan doa & dzikir', 'Dua & dhikr library', '', "NEW")
s('paywall_perk_library_sub', 'Plus', 'Bacaan untuk tidur, cemas, taubat, dan bisikan.', 'Readings for sleep, worry, repentance and whispers.', '', "NEW")
s('paywall_perk_backup', 'Plus', 'Cadangan otomatis', 'Automatic backups', '', "NEW")
s('paywall_perk_backup_sub', 'Plus', 'Salinan terenkripsi tiap minggu ke folder pilihanmu.', 'An encrypted copy every week in a folder you choose.', '', "NEW")
s('paywall_plan_monthly', 'Plus', 'Bulanan', 'Monthly', '', "NEW")
s('paywall_plan_monthly_sub', 'Plus', 'Berhenti kapan saja', 'Cancel anytime', '', "NEW")
s('paywall_plan_lifetime', 'Plus', 'Sekali bayar', 'Lifetime', '', "NEW")
s('paywall_plan_lifetime_sub', 'Plus', 'Bayar sekali, selamanya', 'Pay once, yours for good', '', "NEW")
s('paywall_price_month', 'Plus', '{price} / bulan', '{price} / month', "Placeholder is Play's own formatted price, shown verbatim.", "NEW")
s('paywall_cta', 'Plus', 'Dapatkan Plus', 'Get Plus', '', "NEW")
s('paywall_restore', 'Plus', 'Pulihkan pembelian', 'Restore purchase', '', "NEW")
s('paywall_core_free', 'Plus', 'Streak, Jeda, jurnal, dzikir pagi dan petang, dan PIN tetap gratis selamanya.', 'Streak, Jeda, journal, morning and evening dhikr and PIN stay free forever.', '', "NEW")
s('paywall_loading_prices', 'Plus', 'Memuat harga…', 'Loading prices…', '', "NEW")
s('paywall_prices_unavailable', 'Plus', 'Harga belum bisa dimuat. Periksa koneksi lalu coba lagi.', "Prices couldn't be loaded. Check your connection and try again.", '', "NEW")
s('paywall_active', 'Plus', 'Plus aktif. Terima kasih.', 'Plus is active. Thank you.', '', "NEW")
s('paywall_pending', 'Plus', 'Pembayaranmu masih diproses. Plus aktif setelah selesai.', 'Your payment is still processing. Plus turns on once it clears.', '', "NEW")
s('paywall_nothing_to_restore', 'Plus', 'Tidak ada pembelian untuk dipulihkan di akun Google ini.', "There's no purchase to restore on this Google account.", '', "NEW")
s('paywall_failed', 'Plus', 'Pembelian gagal. Coba lagi sebentar lagi.', "The purchase didn't go through. Try again in a moment.", '', "NEW")
s('paywall_unavailable', 'Plus', 'Pembelian tidak tersedia di perangkat ini.', "Purchases aren't available on this device.", '', "NEW")
s('paywall_monthly_still', 'Plus', 'Pembelian sekali bayar berhasil. Batalkan langganan bulanan di Google Play agar tidak ditagih lagi.', "Lifetime purchase complete. Cancel the monthly subscription in Google Play so you aren't charged again.", '', "NEW")
s('paywall_close_cd', 'Plus', 'Tutup', 'Close', 'Content description for the close button.', "NEW")
s('disguise_locked_note', 'Ikon samaran', 'Ikon samaran adalah fitur Plus.', 'Disguised icons are a Plus feature.', '', "NEW")
s('plus_downgrade_notice', 'Plus', 'Plus berakhir, jadi ikon dikembalikan ke Izzah.', 'Plus ended, so the icon was reset to Izzah.', '', "NEW")
s('plus_downgrade_dismiss', 'Plus', 'Mengerti', 'Got it', '', "NEW")
s("settings_hide_search", "Pengaturan", "Sembunyikan dari pencarian HP", "Hide from phone search", "Android has no reliable API for this. Proposal: remove it, or replace it with 'Sembunyikan isi di layar Recent' / 'Hide content in Recents' (FLAG_SECURE).")
s("settings_hide_recents", "Pengaturan", "Sembunyikan isi di layar Recent", "Hide content in Recents", "Android replacement for the row above (FLAG_SECURE also blocks screenshots).", "NEW")
s("settings_group_journey", "Pengaturan", "Perjalanan", "Journey")
s("settings_target", "Pengaturan", "Target", "Goal")
s("settings_target_value", "Pengaturan", "{n} hari", "{n} days", "PLURAL in EN.")
s("settings_reminders", "Pengaturan", "Pengingat sholat & dzikir", "Prayer & dhikr reminders")
s("settings_schedule", "Pengaturan", "Jadwal pemblokiran", "Blocking schedule", "Plain-language pass: states the purpose directly. Needs native-speaker and ustadz review.", "NEW")
s("settings_group_data", "Pengaturan", "Data & bantuan", "Data & help")
s("settings_export_delete", "Pengaturan", "Ekspor & hapus data", "Export & delete data")
s("settings_counselor", "Pengaturan", "Bicara dengan konselor", "Talk to a counselor", "Where does it go? Needs a real contact or link before release.")
s("counselor_placeholder", "Pengaturan", "Segera hadir. Kami sedang menyiapkan kontak konselor yang tepercaya.", "Coming soon. We're preparing a trusted counselor contact.", "Shown in the counselor sheet until a real contact or link exists.", "NEW")
s("settings_about", "Pengaturan", "Tentang Izzah", "About Izzah")
s("settings_language", "Pengaturan", "Bahasa", "Language", "Language picker row, under Privasi or a new 'Umum' group.", "NEW")
s("language_system", "Pengaturan", "Ikuti sistem", "System default", "", "NEW")
s("language_id", "Pengaturan", "Bahasa Indonesia", "Bahasa Indonesia", "Always shown in its own language.", "NEW")
s("language_en", "Pengaturan", "English", "English", "Always shown in its own language.", "NEW")

# Ikon samaran
s("disguise_title", "Ikon samaran", "Ikon samaran", "Disguised icon")
s("disguise_desc", "Ikon samaran", "Ganti ikon dan nama di layar HP supaya tidak menarik perhatian.", "Change the icon and name on your home screen so it doesn't draw attention.")
s("disguise_izzah", "Ikon samaran", "Izzah", "Izzah")
s("disguise_steps", "Ikon samaran", "Langkah", "Steps", "This becomes the launcher label, so it's localized too.")
s("disguise_focus", "Ikon samaran", "Fokus", "Focus")
s("disguise_notes", "Ikon samaran", "Catatan", "Notes")
s("disguise_footer", "Ikon samaran", "Nama di notifikasi tetap “Izzah”, tapi isinya selalu netral.", "Notifications still show “Izzah”, but their content is always neutral.", "Original: 'Notifikasi akan memakai nama yang sama.' Android always shows the application label in notifications; an activity-alias can't change it.", "ANDROID")

# Data
s("data_title", "Datamu", "Datamu", "Your data")
s("data_desc", "Datamu", "Semua tersimpan di HP ini. Tidak ada di server kami.", "Everything is stored on this phone. Nothing is on our servers.")
s("data_export_title", "Datamu", "Ekspor cadangan", "Export a backup")
s("data_export_desc", "Datamu", "File terenkripsi dengan PIN-mu. Pakai saat pindah HP.", "A file encrypted with your PIN. Use it when you switch phones.")
s("data_export_cta", "Datamu", "Buat file cadangan", "Create backup file")
s("data_import_wrong_pin", "Datamu", "PIN cadangan tidak cocok.", "The backup PIN doesn't match.", "", "NEW")
s("data_export_done", "Datamu", "Cadangan tersimpan.", "Backup saved.", "Toast after the system save dialog.", "NEW")
s("data_import_cta", "Datamu", "Pulihkan dari cadangan", "Restore from backup", "Without this, the export is useless on a new phone. Proposed for v1.", "NEW")
s("data_auto_title", "Datamu", "Cadangan otomatis", "Automatic backup", "Plus feature.", "NEW")
s("data_auto_desc", "Datamu", "Seminggu sekali, salinan terenkripsi PIN disimpan ke folder yang kamu pilih. Lima terakhir disimpan.", "Once a week an encrypted copy is saved to a folder you pick. The last five are kept.", "", "NEW")
s("data_auto_cta", "Datamu", "Pilih folder dan aktifkan", "Choose a folder and turn on", "", "NEW")
s("data_auto_off_cta", "Datamu", "Matikan", "Turn off", "", "NEW")
s("data_auto_last", "Datamu", "Cadangan terakhir: {when}", "Last backup: {when}", "", "NEW")
s("data_auto_never", "Datamu", "Belum ada cadangan.", "No backup yet.", "", "NEW")
s("data_auto_failed", "Datamu", "Tidak bisa menulis ke folder itu. Pilih folder lain.", "Couldn\'t write to that folder. Pick another one.", "", "NEW")
s("data_delete_title", "Datamu", "Hapus semua data", "Delete all data")
s("data_delete_desc", "Datamu", "Progres, jurnal, dan pengaturan akan hilang permanen.", "Your progress, journal and settings will be permanently erased.")
s("data_delete_cta", "Datamu", "Hapus data", "Delete data")
s("delete_sheet_title", "Hapus (sheet)", "Yakin hapus semua?", "Delete everything?")
s("delete_sheet_body", "Hapus (sheet)", "Ini tidak bisa dibatalkan. Kalau hanya ingin istirahat, kamu bisa menjeda pengingat saja.", "This can't be undone. If you just need a break, you can pause the reminders instead.")
s("delete_sheet_confirm", "Hapus (sheet)", "Ya, hapus semuanya", "Yes, delete everything")
s("common_cancel", "Hapus (sheet)", "Batal", "Cancel")

# Unlock
s("unlock_title", "Buka dengan PIN", "Masukkan PIN", "Enter your PIN")
s("unlock_subtitle", "Buka dengan PIN", "Assalamu’alaikum. Selamat datang kembali.", "Assalamu’alaikum. Welcome back.")
s("unlock_wrong", "Buka dengan PIN", "PIN salah. Coba lagi.", "Wrong PIN. Try again.", "", "NEW")
s("unlock_cooldown", "Buka dengan PIN", "Terlalu banyak percobaan. Coba lagi dalam {seconds} detik.", "Too many tries. Try again in {seconds} seconds.", "After 5 wrong PINs: 30 s cooldown. PLURAL in EN.", "NEW")
s("unlock_forgot", "Buka dengan PIN", "Lupa PIN?", "Forgot your PIN?", "", "NEW")
s("unlock_forgot_body", "Buka dengan PIN", "Karena akunmu anonim, PIN tidak bisa dipulihkan. Kamu bisa menghapus data dan mulai dari awal, atau memulihkan dari file cadangan.", "Your account is anonymous, so the PIN can't be recovered. You can delete your data and start fresh, or restore from a backup file.", "Bottom sheet. Buttons reuse delete_sheet_confirm + data_import_cta + common_cancel.", "NEW")
s("biometric_title", "Buka dengan PIN", "Buka Izzah", "Unlock Izzah", "Title of the system BiometricPrompt. Shows the disguise name if a disguise is active.", "NEW")
s("biometric_use_pin", "Buka dengan PIN", "Pakai PIN", "Use PIN", "", "NEW")

# Notifications (neutral)
s("notif_prayer_body", "Notifikasi (sistem)", "Waktunya {prayer}. Sejenak untuk dirimu.", "Time for {prayer}. A moment for yourself.", "RULE: no notification may mention porn, relapse or addiction.")
s("notif_dzikir_morning", "Notifikasi (sistem)", "Pagi yang baru. Ada waktu sebentar untuk dirimu?", "A fresh morning. Got a minute for yourself?", "", "NEW")
s("notif_dzikir_evening", "Notifikasi (sistem)", "Sore menjelang. Sejenak untuk menenangkan hati.", "Evening is here. A moment to settle your heart.", "", "NEW")
s("notif_checkin", "Notifikasi (sistem)", "Bagaimana harimu? Catat sebentar sebelum istirahat.", "How was your day? A quick note before you rest.", "", "NEW")
s("notif_channel_reminders", "Notifikasi (sistem)", "Pengingat", "Reminders", "Android notification channel name (visible in system settings).", "NEW")
s("notif_channel_protect", "Notifikasi (sistem)", "Penjagaan aktif", "Protection running", "Foreground service channel for the blocker.", "NEW")
s("notif_protect_ongoing", "Notifikasi (sistem)", "Berjalan di latar belakang.", "Running in the background.", "Persistent foreground-service notification. Must stay neutral.", "NEW")

# Hijri
hijri = [("Muharram","Muharram"),("Safar","Safar"),("Rabiul Awal","Rabi‘ al-Awwal"),("Rabiul Akhir","Rabi‘ al-Thani"),
         ("Jumadil Awal","Jumada al-Ula"),("Jumadil Akhir","Jumada al-Akhirah"),("Rajab","Rajab"),("Sya’ban","Sha‘ban"),
         ("Ramadhan","Ramadan"),("Syawal","Shawwal"),("Dzulqa’dah","Dhu al-Qa‘dah"),("Dzulhijjah","Dhu al-Hijjah")]
for i,(a,b) in enumerate(hijri,1):
    s(f"hijri_month_{i}", "Hijri calendar", a, b, "Used by {hijri}." if i==1 else "")
s("hijri_suffix", "Hijri calendar", "{day} {month} {year} H", "{day} {month} {year} AH")

RELIGIOUS = [
    ("lib_bismika_amut", "Dzikir", 'بِاسْمِكَ اللَّهُمَّ أَمُوتُ وَأَحْيَا', "—", 'Menyerahkan diri kepada Allah saat tidur', 'Entrusting yourself to Allah as you sleep', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_bismika_rabbi", "Dzikir", 'بِاسْمِكَ رَبِّي وَضَعْتُ جَنْبِي، وَبِكَ أَرْفَعُهُ، فَإِن أَمْسَكْتَ نَفْسِي فارْحَمْهَا، وَإِنْ أَرْسَلْتَهَا فَاحْفَظْهَا، بِمَا تَحْفَظُ بِهِ عِبَادَكَ الصَّالِحِينَ', "—", 'Memohon penjagaan Allah selama tidur', 'Asking Allah to keep you through the night', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_qini", "Dzikir", 'اللَّهُمَّ قِنِي عَذَابَكَ يَوْمَ تَبْعَثُ عِبَادَكَ', "—", 'Memohon dijauhkan dari azab', 'Asking to be spared the punishment', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_atamana", "Dzikir", 'الْحَمْدُ لِلَّهِ الَّذِي أَطْعَمَنَا وَسَقَانَا، وَكَفَانَا، وَآوَانَا، فَكَمْ مِمَّنْ لاَ كَافِيَ لَهُ وَلاَ مُؤْوِيَ', "—", 'Bersyukur atas makan, minum, dan tempat berlindung', 'Thanking Allah for food, drink and shelter', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_ahyana", "Dzikir", 'الْحَمْدُ للَّهِ الَّذِي أَحْيَانَا بَعْدَ مَا أَمَاتَنَا، وَإِلَيْهِ النُّشُورُ', "—", 'Bersyukur atas hari yang baru', 'Thanking Allah for a new day', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_afani", "Dzikir", 'الْحَمْدُ لِلَّهِ الَّذِي عَافَانِي فِي جَسَدِي، وَرَدَّ عَلَيَّ رُوحِي، وَأَذِنَ لي بِذِكْرِهِ', "—", 'Bersyukur atas kesehatan saat bangun', 'Thanking Allah for health on waking', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_abduka", "Dzikir", 'اللَّهُمَّ إِنِّي عَبْدُكَ، ابْنُ عَبْدِكَ، ابْنُ أَمَتِكَ، نَاصِيَتِي بِيَدِكَ، مَاضٍ فِيَّ حُكْمُكَ، عَدْلٌ فِيَّ قَضَاؤُكَ، أَسْأَلُكَ بِكُلِّ اسْمٍ هُوَ لَكَ، سَمَّيْتَ بِهِ نَفْسَكَ، أَوْ أَنْزَلْتَهُ فِي كِتَابِكَ، أَوْ عَلَّمْتَهُ أَحَداً مِنْ خَلْقِكَ، أَوِ اسْتَأْثَرْتَ بِهِ فِي عِلْمِ الغَيْبِ عِنْدَكَ، أَنْ تَجْعَلَ القُرْآنَ رَبِيعَ قَلْبِي، وَنُورَ صَدْرِي، وَجَلاَءَ حُزْنِي، وَذَهَابَ هَمِّي', "—", "Memohon agar Al-Qur'an menjadi penawar hati", "Asking that the Qur'an be the relief of your heart", 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_hamm", "Dzikir", 'اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَزَنِ، وَالْعَجْزِ وَالْكَسَلِ، وَالْبُخْلِ وَالْجُبْنِ، وَضَلَعِ الدَّيْنِ وَغَلَبَةِ الرِّجَالِ', "—", 'Berlindung dari cemas, malas, dan beban hidup', 'Seeking refuge from worry, laziness and burdens', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_adzim_halim", "Dzikir", 'لاَ إِلَهَ إِلاَّ اللَّهُ الْعَظِيمُ الْحَلِيمُ، لاَ إِلَهَ إِلاَّ اللَّهُ رَبُّ الْعَرْشِ الْعَظِيمِ، لاَ إِلَهَ إِلاَّ اللَّهُ رَبُّ السَّمَوَاتِ وَرَبُّ الْأَرْضِ وَرَبُّ الْعَرْشِ الْكَرِيمِ', "—", 'Mengagungkan Allah saat susah', 'Glorifying Allah in hardship', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_rahmataka", "Dzikir", 'اللَّهُمَّ رَحْمَتَكَ أَرْجُو، فَلاَ تَكِلْنِي إِلَى نَفْسِي طَرْفَةَ عَيْنٍ، وَأَصْلِحْ لِي شَأْنِي كُلَّهُ، لاَ إِلَهَ إِلاَّ أَنْتَ', "—", 'Berharap rahmat Allah, tidak bersandar pada diri sendiri', "Hoping for Allah's mercy, not relying on yourself", 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_yunus", "Dzikir", 'لاَ إِلَهَ إِلاَّ أَنْتَ سُبْحَانَكَ إِنِّي كُنْتُ مِنَ الظّالِمِينَ', "—", 'Doa Nabi Yunus saat kesulitan', 'The supplication of Prophet Yunus in distress', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_allah_rabbi", "Dzikir", 'اللَّهُ اللَّهُ رَبِّي لاَ أُشْرِكُ بِهِ شَيْئاً', "—", 'Mengesakan Allah saat tertekan', "Affirming Allah's oneness under pressure", 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_sahl", "Dzikir", 'اللَّهُمَّ لاَ سَهْلَ إِلاَّ مَا جَعَلْتَهُ سَهْلاً، وَأَنْتَ تَجْعَلُ الْحَزْنَ إِذَا شِئْتَ سَهْلاً', "—", 'Memohon kemudahan untuk hal yang terasa sulit', 'Asking for ease in what feels hard', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_qadar", "Dzikir", 'قَدَرُ اللَّهُ وَمَا شَاءَ فَعَلَ', "—", 'Menerima ketetapan Allah', 'Accepting what Allah has decreed', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_zalamna", "Dzikir", 'رَبَّنَا ظَلَمْنَآ أَنفُسَنَا وَإِن لَّمْ تَغْفِرْ لَنَا وَتَرْحَمْنَا لَنَكُونَنَّ مِنَ ٱلْخَٰسِرِينَ', "—", 'Doa Adam dan Hawa memohon ampun', 'The plea of Adam and Hawa for forgiveness', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_astaghfirullah", "Dzikir", 'أَسْتَغْفِرُ اللَّهَ', "—", 'Memohon ampun kepada Allah', 'Asking Allah for forgiveness', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_astaghfir_azim", "Dzikir", 'أَسْتَغْفِرُ اللَّهَ الْعَظيمَ الَّذِي لاَ إِلَهَ إِلاَّ هُوَ الْحَيُّ القَيّوُمُ وَأَتُوبُ إِلَيهِ', "—", 'Memohon ampun dan kembali kepada Allah', 'Asking forgiveness and returning to Allah', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_audzu", "Dzikir", 'أَعُوذُ بِاللَّهِ مِنَ الشَّيْطَانِ الرَّجِيمِ', "—", 'Berlindung dari setan saat marah atau terganggu', 'Seeking refuge from Shaytan when angry or unsettled', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_amantu", "Dzikir", 'آمَنْتُ بِاللَّهِ وَرُسُلِهِ', "—", 'Meneguhkan iman saat datang keraguan', 'Affirming faith when doubts come', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_awwal", "Dzikir", 'هُوَ ٱلْأَوَّلُ وَٱلْءَاخِرُ وَٱلظَّٰهِرُ وَٱلْبَاطِنُ ۖ وَهُوَ بِكُلِّ شَىْءٍ عَلِيمٌ', "—", 'Tentang Allah, Yang Awal dan Yang Akhir', 'About Allah, the First and the Last', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("lib_kalimat_ghadab", "Dzikir", 'أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ غَضَبِهِ وَعِقَابِهِ، وَشَرِّ عِبَادِهِ، وَمِنْ هَمَزَاتِ الشَّياطِينِ وَأَنْ يَحْضُرُونِ', "—", 'Berlindung saat gelisah atau takut', 'Seeking refuge when uneasy or afraid', 'Arabic from hisnmuslim.com (Hisn al-Muslim) or the Uthmani Quran text (api.alquran.cloud); parentheses and instructions stripped. The meaning column is our own one-line topic, not a translation. Needs ustadz verification.'),
    ("app_name_arabic", "Splash", "عِزَّة", "—", "—", "—", "Logo subtitle"),
    ("done_bismillah", "Selesai", "بِسْمِ ٱللَّٰهِ", "Bismillāh", "Dengan nama Allah", "In the name of Allah", ""),
    ("home_dzikir_arabic", "Beranda", "حَسْبُنَا ٱللَّٰهُ", "Ḥasbunallāh", "Cukuplah Allah bagi kami", "Allah is sufficient for us", "Translation not shown in UI (Arabic only)."),
    ("jeda_istighfar", "Jeda", "أَسْتَغْفِرُ ٱللَّٰهَ ٱلْعَظِيمَ", "Astaghfirullāh al-‘aẓīm", "Aku memohon ampun kepada Allah Yang Maha Agung", "I seek forgiveness from Allah, the Magnificent", "Translation not shown in UI."),
    ("dzikir_1", "Dzikir", "سُبْحَانَ ٱللَّٰهِ", "Subḥānallāh", "Maha Suci Allah", "Glory be to Allah", ""),
    ("dzikir_2", "Dzikir", "ٱلْحَمْدُ لِلَّٰهِ", "Alḥamdulillāh", "Segala puji bagi Allah", "All praise is for Allah", ""),
    ("dzikir_3", "Dzikir", "ٱللَّٰهُ أَكْبَرُ", "Allāhu akbar", "Allah Maha Besar", "Allah is the Greatest", ""),
    ("doa_1", "Doa", "أَعُوذُ بِٱللَّٰهِ مِنَ ٱلشَّيْطَانِ ٱلرَّجِيمِ", "A‘ūdzu billāhi minasy-syaiṭānir-rajīm",
     "“Aku berlindung kepada Allah dari setan yang terkutuk.”", "“I seek refuge in Allah from Satan, the accursed.”", "EN transliteration could use 'A‘ūdhu billāhi mina-sh-shayṭāni-r-rajīm'."),
    ("doa_2", "Doa", "ٱللَّٰهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ شَرِّ سَمْعِي، وَمِنْ شَرِّ بَصَرِي، وَمِنْ شَرِّ لِسَانِي، وَمِنْ شَرِّ قَلْبِي، وَمِنْ شَرِّ مَنِيِّي",
     "Allāhumma innī a‘ūdzu bika min syarri sam‘ī, wa min syarri baṣarī, wa min syarri lisānī, wa min syarri qalbī, wa min syarri maniyyī",
     "“Ya Allah, aku berlindung kepada-Mu dari keburukan pendengaranku, penglihatanku, lisanku, hatiku, dan syahwatku.” (HR Abu Dawud, Tirmidzi)",
     "“O Allah, I seek refuge in You from the evil of my hearing, my sight, my tongue, my heart, and my desire.” (Abu Dawud, Tirmidhi)",
     "Transliteration uses the Indonesian convention (sy, dz). For EN, consider 'sh', 'dh'."),
    ("doa_3", "Doa", "يَا مُقَلِّبَ ٱلْقُلُوبِ ثَبِّتْ قَلْبِي عَلَىٰ دِينِكَ", "Yā muqallibal-qulūb, tsabbit qalbī ‘alā dīnik",
     "“Wahai Yang membolak-balikkan hati, teguhkan hatiku di atas agama-Mu.” (HR Tirmidzi)",
     "“O Turner of hearts, keep my heart firm upon Your religion.” (Tirmidhi)", "For EN, 'thabbit' is the more common transliteration."),
    ("dhikr_ayat_kursi", "Dzikir", "ٱللَّهُ لَآ إِلَٰهَ إِلَّا هُوَ ٱلْحَىُّ ٱلْقَيُّومُ ۚ لَا تَأْخُذُهُۥ سِنَةٌ وَلَا نَوْمٌ ۚ لَّهُۥ مَا فِى ٱلسَّمَٰوَٰتِ وَمَا فِى ٱلْأَرْضِ ۗ مَن ذَا ٱلَّذِى يَشْفَعُ عِندَهُۥٓ إِلَّا بِإِذْنِهِۦ ۚ يَعْلَمُ مَا بَيْنَ أَيْدِيهِمْ وَمَا خَلْفَهُمْ ۖ وَلَا يُحِيطُونَ بِشَىْءٍ مِّنْ عِلْمِهِۦٓ إِلَّا بِمَا شَآءَ ۚ وَسِعَ كُرْسِيُّهُ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ ۖ وَلَا يَـُٔودُهُۥ حِفْظُهُمَا ۚ وَهُوَ ٱلْعَلِىُّ ٱلْعَظِيمُ", "—", "Tentang keesaan dan kekuasaan Allah", "On Allah's oneness and sovereignty", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_ikhlas", "Dzikir", "بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ قُلْ هُوَ اللَّهُ أَحَدٌ اللَّهُ الصَّمَدُ لَمْ يَلِدْ وَلَمْ يُولَدْ وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ", "—", "Tentang keesaan Allah", "On the oneness of Allah", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_falaq", "Dzikir", "بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ مِن شَرِّ مَا خَلَقَ وَمِن شَرِّ غَاسِقٍ إِذَا وَقَبَ وَمِن شَرِّ النَّفَّاثَاتِ فِي الْعُقَدِ  وَمِن شَرِّ حَاسِدٍ إِذَا حَسَدَ", "—", "Berlindung kepada Allah dari berbagai keburukan", "Seeking refuge in Allah from harm", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_nas", "Dzikir", "بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ قُلْ أَعُوذُ بِرَبِّ النَّاسِ مَلِكِ النَّاسِ إِلَهِ النَّاسِ مِن شَرِّ الْوَسْوَاسِ الْخَنَّاسِ الَّذِي يُوَسْوِسُ فِي صُدُورِ النَّاسِ مِنَ الْجِنَّةِ وَ النَّاسِ", "—", "Berlindung kepada Allah dari bisikan yang buruk", "Seeking refuge in Allah from evil whispers", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_mulku_m", "Dzikir", "أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ، وَالْحَمْدُ لِلَّهِ، لاَ إِلَـهَ إِلاَّ اللهُ وَحْدَهُ لاَ شَرِيْكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيْرُ. رَبِّ أَسْأَلُكَ خَيْرَ مَا فِيْ هَذَا الْيَوْمِ وَخَيْرَ مَا بَعْدَهُ، وَأَعُوْذُ بِكَ مِنْ شَرِّ مَا فِيْ هَذَا الْيَوْمِ وَشَرِّ مَا بَعْدَهُ، رَبِّ أَعُوْذُ بِكَ مِنَ الْكَسَلِ وَسُوْءِ الْكِبَرِ، رَبِّ أَعُوْذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ", "—", "Memuji Allah di awal pagi dan memohon kebaikan hari ini", "Praising Allah at the start of the morning and asking for the good of the day", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_mulku_e", "Dzikir", "أَمْسَيْنَا وَأَمْسَى الْمُلْكُ للهِ، وَالْحَمْدُ للهِ، لَا إِلَهَ إِلاَّ اللهُ وَحْدَهُ لاَ شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَذِهِ اللَّيْلَةِ وَخَيْرَ مَا بَعْدَهَا، وَأَعُوذُبِكَ مِنْ شَرِّ مَا فِي هَذِهِ اللَّيْلَةِ وَشَرِّ مَا بَعْدَهَا، رَبِّ أَعُوذُبِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُبِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ", "—", "Memuji Allah di awal petang dan memohon kebaikan malam ini", "Praising Allah at the start of the evening and asking for the good of the night", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_bika_m", "Dzikir", "اَللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوْتُ وَإِلَيْكَ النُّشُوْرُ", "—", "Mengakui bahwa hidup dan mati ada dalam kuasa Allah", "Acknowledging that life and death are in Allah's hands", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_bika_e", "Dzikir", "اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا،وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ الْمَصِيْرُ", "—", "Mengakui bahwa hidup dan mati ada dalam kuasa Allah", "Acknowledging that life and death are in Allah's hands", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_istighfar", "Dzikir", "اَللَّهُمَّ أَنْتَ رَبِّيْ لاَ إِلَـهَ إِلاَّ أَنْتَ، خَلَقْتَنِيْ وَأَنَا عَبْدُكَ، وَأَنَا عَلَى عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ، أَعُوْذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ، أَبُوْءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوْءُ بِذَنْبِيْ فَاغْفِرْ لِيْ فَإِنَّهُ لاَ يَغْفِرُ الذُّنُوْبَ إِلاَّ أَنْتَ.", "—", "Memohon ampun dan mengakui dosa", "Asking forgiveness and admitting one's sins", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_saksi_m", "Dzikir", "اَللَّهُمَّ إِنِّيْ أَصْبَحْتُ أُشْهِدُكَ وَأُشْهِدُ حَمَلَةَ عَرْشِكَ، وَمَلاَئِكَتَكَ وَجَمِيْعَ خَلْقِكَ، أَنَّكَ أَنْتَ اللهُ لاَ إِلَـهَ إِلاَّ أَنْتَ وَحْدَكَ لاَ شَرِيْكَ لَكَ، وَأَنَّ مُحَمَّدًا عَبْدُكَ وَرَسُوْلُكَ", "—", "Bersaksi atas keesaan Allah dan kerasulan Nabi Muhammad", "Bearing witness to Allah's oneness and Muhammad's prophethood", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_saksi_e", "Dzikir", "اَللَّهُمَّ إِنِّيْ أَمْسَيْتُ أُشْهِدُكَ وَأُشْهِدُ حَمَلَةَ عَرْشِكَ، وَمَلاَئِكَتَكَ وَجَمِيْعَ خَلْقِكَ، أَنَّكَ أَنْتَ اللهُ لاَ إِلَـهَ إِلاَّ أَنْتَ وَحْدَكَ لاَ شَرِيْكَ لَكَ، وَأَنَّ مُحَمَّدًا عَبْدُكَ وَرَسُوْلُكَ", "—", "Bersaksi atas keesaan Allah dan kerasulan Nabi Muhammad", "Bearing witness to Allah's oneness and Muhammad's prophethood", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_bismillah", "Dzikir", "بِسْمِ اللَّهِ الَّذِى لاَ يَضُرُّ مَعَ اسْمِهِ شَىْءٌ فِى الأَرْضِ وَلاَ فِى السَّمَاءِ وَهُوَ السَّمِيعُ الْعَلِيمُ", "—", "Berlindung dengan nama Allah dari segala bahaya", "Seeking protection from harm by the name of Allah", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_radhitu", "Dzikir", "رَضِيْتُ بِاللهِ رَبًّا، وَبِاْلإِسْلاَمِ دِيْنًا، وَبِمُحَمَّدٍ صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ نَبِيًّا", "—", "Menyatakan ridha kepada Allah, Islam, dan Nabi Muhammad", "Declaring contentment with Allah, Islam and the Prophet Muhammad", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_yahayyu", "Dzikir", "يَا حَيُّ يَا قَيُّوْمُ بِرَحْمَتِكَ أَسْتَغِيْثُ، وَأَصْلِحْ لِيْ شَأْنِيْ كُلَّهُ وَلاَ تَكِلْنِيْ إِلَى نَفْسِيْ طَرْفَةَ عَيْنٍ أَبَدًا", "—", "Memohon pertolongan Allah dan perbaikan segala urusan", "Asking Allah for help and for all one's affairs to be set right", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_tasbih100", "Dzikir", "سُبْحَانَ اللهِ وَبِحَمْدِهِ", "—", "Menyucikan Allah dan memuji-Nya", "Glorifying and praising Allah", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("dhikr_kalimat", "Dzikir", "أَعُوْذُ بِكَلِمَاتِ اللهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ", "—", "Berlindung dengan kalimat-kalimat Allah dari keburukan makhluk", "Seeking refuge in Allah's perfect words from the evil of creation", "Arabic compiled from rumaysho.com (Quran/hadith text). The meaning column is our own one-line topic, not a translation. No third-party translation or transliteration. Needs ustadz verification."),
    ("welcome_quote", "Welcome", "—", "—", "“Barang siapa menghendaki izzah, maka milik Allah-lah izzah itu.” (QS 35:10)",
     "“Whoever desires honor, to Allah belongs all honor.” (QS 35:10)", "Also in the Copy sheet. Qur'an translation."),
]

GLOSSARY = [
    ("Terjaga (hari terjaga)", "Kept (days kept)", "The core idea: we count days KEPT, never a 'streak'. Avoid 'clean', 'sober' and 'streak' in EN."),
    ("Terpeleset", "Slip / Slipped", "Never 'relapse', 'fail' or 'reset'. No red color."),
    ("Jeda", "Pause", "Alternative: keep 'Jeda' as a brand word in EN too."),
    ("Mulai lagi", "Begin again", "Not 'restart' or 'reset', which imply losing progress."),
    ("Lindungi", "Protect", ""),
    ("Waktu terjaga / jam rawan", "Guarded hours / hard hours", "'Rawan' as a tag = 'High-risk'."),
    ("Pagar", "Fence", "Metaphor for app locking. Kept literal on purpose."),
    ("Goyah", "Shaky", ""),
    ("Sholat / Dzikir / Doa", "Prayer / Dhikr / Dua", "Prayer names in EN: Fajr, Dhuhr, Asr, Maghrib, Isha."),
    ("Taubat", "Repentance", ""),
    ("Kamu (informal)", "You (warm, plain)", "Tone: warm, short, a friend who doesn't judge. Use contractions in EN."),
    ("HP", "Phone", ""),
]

wb = Workbook()
F = "Arial"
hdr_font = Font(name=F, bold=True, color="FFFFFF", size=10)
hdr_fill = PatternFill("solid", fgColor="2A2A30")
review_fill = PatternFill("solid", fgColor="FFF2CC")
origin_fill = {"DESIGN": None, "ANDROID": PatternFill("solid", fgColor="DDEBF7"), "NEW": PatternFill("solid", fgColor="E2EFDA")}
body = Font(name=F, size=10)
wrap = Alignment(wrap_text=True, vertical="top")
thin = Side(style="thin", color="D9D9D9")
border = Border(bottom=thin)

def table(ws, headers, rows, widths, review_cols=(), status_col=None):
    ws.append(headers)
    for c in ws[1]:
        c.font, c.fill, c.alignment = hdr_font, hdr_fill, Alignment(vertical="center", wrap_text=True)
    for r in rows:
        ws.append(list(r))
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.font, c.alignment, c.border = body, wrap, border
            if c.column in review_cols:
                c.fill = review_fill
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    ws.row_dimensions[1].height = 22
    if status_col:
        dv = DataValidation(type="list", formula1='"OK,Revisi,Hapus"', allow_blank=True)
        ws.add_data_validation(dv)
        L = ws.cell(1, status_col).column_letter
        dv.add(f"{L}2:{L}{ws.max_row}")

ws = wb.active
ws.title = "README"
readme = [
    ("Izzah · Copy deck (ID + EN)", True),
    ("Source: design_handoff_izzah_app/Izzah App.dc.html (prototype). Target: Android Jetpack Compose.", False),
    ("", False),
    ("How to review", True),
    ("1. Open the 'Copy' sheet. Read the Bahasa Indonesia and English columns.", False),
    ("2. Set the Status column (yellow): OK / Revisi / Hapus. Write your fix in 'Komentar / revisi'.", False),
    ("3. The 'Religious' sheet holds Arabic, transliterations and Qur'an/hadith meanings. It must be checked by an ustadz before release.", False),
    ("4. The 'Glossary' sheet sets the key terms. Settle it first so the whole deck stays consistent.", False),
    ("", False),
    ("Origin column", True),
    ("DESIGN = verbatim from the prototype (only translated to EN).", False),
    ("ANDROID (blue) = changed from an iOS-only string (Screen Time, Face ID). Check the wording.", False),
    ("NEW (green) = not in the design. Needed for Android, accessibility, or a missing state. Approve or delete.", False),
    ("", False),
    ("Placeholders", True),
    ("{kept}, {target}, {time}, {hijri} and similar are filled by the app. Don't rename them. Times and dates are formatted per locale (21.30 vs 9:30 PM).", False),
    ("Rows marked PLURAL need singular/plural forms in EN (1 day / 2 days).", False),
    ("", False),
    ("Example of a filled review row", True),
    ("Key: tab_jeda · EN: Pause · Status: Revisi · Komentar: keep 'Jeda' as a brand word", False),
]
for text, bold in readme:
    ws.append([text])
    ws.cell(ws.max_row, 1).font = Font(name=F, size=13 if bold and ws.max_row == 1 else 10, bold=bold)
ws.column_dimensions["A"].width = 120

ws = wb.create_sheet("Copy")
rows = [(i + 1, k, sc, o, idt, en, n, "", "") for i, (k, sc, o, idt, en, n) in enumerate(C)]
table(ws, ["#", "Android key", "Screen", "Origin", "Bahasa Indonesia", "English", "Catatan", "Status", "Komentar / revisi"],
      rows, [5, 26, 18, 10, 48, 48, 44, 10, 36], review_cols=(8, 9), status_col=8)
for row in ws.iter_rows(min_row=2):
    f = origin_fill[row[3].value]
    if f:
        for c in row[:7]:
            c.fill = f

ws = wb.create_sheet("Religious")
table(ws, ["Key", "Screen", "Arabic", "Transliteration", "Arti (ID)", "Meaning (EN)", "Catatan", "Status", "Komentar ustadz"],
      RELIGIOUS, [18, 12, 40, 38, 44, 44, 34, 10, 34], review_cols=(8, 9), status_col=8)
for row in ws.iter_rows(min_row=2):
    row[2].font = Font(name="Arial", size=14)
    row[2].alignment = Alignment(wrap_text=True, vertical="top", horizontal="right")

ws = wb.create_sheet("Glossary")
table(ws, ["Bahasa Indonesia", "English", "Aturan / alasan", "Status", "Komentar"],
      GLOSSARY, [30, 30, 70, 10, 36], review_cols=(4, 5), status_col=4)

wb.save(OUT)
from collections import Counter
print(len(C), "copy rows", Counter(o for _, _, o, *_ in C), len(RELIGIOUS), "religious", len(GLOSSARY), "glossary")
