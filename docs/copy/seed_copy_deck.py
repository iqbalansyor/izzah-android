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
s("dhikr_next", "Dzikir", "Lanjut", "Next", "Shown instead of the tap counter for dhikr read once.", "NEW")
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
    ("dhikr_ayat_kursi", "Dzikir", "ٱللَّهُ لَآ إِلَٰهَ إِلَّا هُوَ ٱلْحَىُّ ٱلْقَيُّومُ ۚ لَا تَأْخُذُهُۥ سِنَةٌ وَلَا نَوْمٌ ۚ لَّهُۥ مَا فِى ٱلسَّمَٰوَٰتِ وَمَا فِى ٱلْأَرْضِ ۗ مَن ذَا ٱلَّذِى يَشْفَعُ عِندَهُۥٓ إِلَّا بِإِذْنِهِۦ ۚ يَعْلَمُ مَا بَيْنَ أَيْدِيهِمْ وَمَا خَلْفَهُمْ ۖ وَلَا يُحِيطُونَ بِشَىْءٍ مِّنْ عِلْمِهِۦٓ إِلَّا بِمَا شَآءَ ۚ وَسِعَ كُرْسِيُّهُ ٱلسَّمَٰوَٰتِ وَٱلْأَرْضَ ۖ وَلَا يَـُٔودُهُۥ حِفْظُهُمَا ۚ وَهُوَ ٱلْعَلِىُّ ٱلْعَظِيمُ", "—", "Allah, tidak ada ilah (yang berhak disembah) melainkan Dia, yang hidup kekal lagi terus menerus mengurus (makhluk-Nya). Dia tidak mengantuk dan tidak tidur. Kepunyaan-Nya apa yang di langit dan di bumi. Tiada yang dapat memberi syafa’at di sisi-Nya tanpa seizin-Nya. Dia mengetahui apa-apa yang di hadapan mereka dan di belakang mereka. Mereka tidak mengetahui apa-apa dari ilmu Allah melainkan apa yang dikehendaki-Nya. Kursi Allah meliputi langit dan bumi. Dia tidak merasa berat memelihara keduanya. Dan Dia Maha Tinggi lagi Maha besar.", "Allah: there is no deity except Him, the Ever-Living, the Sustainer of all. Neither drowsiness nor sleep overtakes Him. To Him belongs whatever is in the heavens and on the earth. Who can intercede with Him except by His permission? He knows what is before them and what is behind them, and they encompass nothing of His knowledge except what He wills. His Kursi extends over the heavens and the earth, and preserving them does not tire Him. He is the Most High, the Most Great.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_ikhlas", "Dzikir", "بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ قُلْ هُوَ اللَّهُ أَحَدٌ اللَّهُ الصَّمَدُ لَمْ يَلِدْ وَلَمْ يُولَدْ وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ", "—", "Dengan menyebut nama Allah Yang Maha Pengasih lagi Maha Penyayang. Katakanlah: Dialah Allah, Yang Maha Esa. Allah adalah ilah yang bergantung kepada-Nya segala urusan. Dia tidak beranak dan tiada pula diperanakkan, dan tidak ada seorang pun yang setara dengan Dia.", "In the name of Allah, the Most Merciful, the Most Compassionate. Say: He is Allah, the One. Allah, the Eternal Refuge. He neither begets nor is born, and there is none comparable to Him.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_falaq", "Dzikir", "بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ مِن شَرِّ مَا خَلَقَ وَمِن شَرِّ غَاسِقٍ إِذَا وَقَبَ وَمِن شَرِّ النَّفَّاثَاتِ فِي الْعُقَدِ  وَمِن شَرِّ حَاسِدٍ إِذَا حَسَدَ", "—", "Dengan menyebut nama Allah Yang Maha Pengasih lagi Maha Penyayang. Katakanlah: Aku berlindung kepada Rabb yang menguasai Shubuh, dari kejahatan makhluk-Nya, dan dari kejahatan malam apabila telah gelap gulita, dan dari kejahatan-kejahatan wanita tukang sihir yang menghembus pada buhul-buhul, dan dari kejahatan orang yang dengki apabila ia dengki”.", "In the name of Allah, the Most Merciful, the Most Compassionate. Say: I seek refuge in the Lord of the daybreak, from the evil of what He created, from the evil of the darkness when it settles, from the evil of those who blow on knots, and from the evil of the envious when they envy.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_nas", "Dzikir", "بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ قُلْ أَعُوذُ بِرَبِّ النَّاسِ مَلِكِ النَّاسِ إِلَهِ النَّاسِ مِن شَرِّ الْوَسْوَاسِ الْخَنَّاسِ الَّذِي يُوَسْوِسُ فِي صُدُورِ النَّاسِ مِنَ الْجِنَّةِ وَ النَّاسِ", "—", "Dengan menyebut nama Allah Yang Maha Pengasih lagi Maha Penyayang. Katakanlah: Aku berlindung kepada Rabb manusia. Raja manusia. Sembahan manusia, dari kejahatan (bisikan) syaitan yang biasa bersembunyi, yang membisikkan (kejahatan) ke dalam dada manusia, dari jin dan manusia.", "In the name of Allah, the Most Merciful, the Most Compassionate. Say: I seek refuge in the Lord of mankind, the King of mankind, the God of mankind, from the evil of the sneaking whisperer, who whispers into the hearts of mankind, from among jinn and mankind.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_mulku_m", "Dzikir", "أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ، وَالْحَمْدُ لِلَّهِ، لاَ إِلَـهَ إِلاَّ اللهُ وَحْدَهُ لاَ شَرِيْكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيْرُ. رَبِّ أَسْأَلُكَ خَيْرَ مَا فِيْ هَذَا الْيَوْمِ وَخَيْرَ مَا بَعْدَهُ، وَأَعُوْذُ بِكَ مِنْ شَرِّ مَا فِيْ هَذَا الْيَوْمِ وَشَرِّ مَا بَعْدَهُ، رَبِّ أَعُوْذُ بِكَ مِنَ الْكَسَلِ وَسُوْءِ الْكِبَرِ، رَبِّ أَعُوْذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ", "Ash-bahnaa wa ash-bahal mulku lillah walhamdulillah, laa ilaha illallah wahdahu laa syarika lah, lahul mulku walahul hamdu wa huwa ‘ala kulli syai-in qodir. Robbi as-aluka khoiro maa fii hadzal yaum wa khoiro maa ba’dahu, wa a’udzu bika min syarri maa fii hadzal yaum wa syarri maa ba’dahu. Robbi a’udzu bika minal kasali wa su-il kibar. Robbi a’udzu bika min ‘adzabin fin naari wa ‘adzabin fil qobri", "Kami telah memasuki waktu pagi dan kerajaan hanya milik Allah, segala puji bagi Allah. Tidak ada ilah (yang berhak disembah) kecuali Allah semata, tiada sekutu bagi-Nya. Milik Allah kerajaan dan bagi-Nya pujian. Dia-lah Yang Mahakuasa atas segala sesuatu. Wahai Rabbku, aku mohon kepada-Mu kebaikan di hari ini dan kebaikan sesudahnya. Aku berlindung kepada-Mu dari kejahatan hari ini dan kejahatan sesudahnya. Wahai Rabbku, aku berlindung kepada-Mu dari kemalasan dan kejelekan di hari tua. Wahai Rabbku, aku berlindung kepada-Mu dari siksaan di neraka dan siksaan di alam kubur.", "We have entered the morning and the dominion belongs to Allah, and all praise is for Allah. There is no deity except Allah alone, with no partner. His is the dominion and His is the praise, and He has power over all things. My Lord, I ask You for the good of this day and the good after it, and I seek refuge in You from the evil of this day and the evil after it. My Lord, I seek refuge in You from laziness and the misery of old age. My Lord, I seek refuge in You from punishment in the Fire and punishment in the grave.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_mulku_e", "Dzikir", "أَمْسَيْنَا وَأَمْسَى الْمُلْكُ للهِ، وَالْحَمْدُ للهِ، لَا إِلَهَ إِلاَّ اللهُ وَحْدَهُ لاَ شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلَى كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَذِهِ اللَّيْلَةِ وَخَيْرَ مَا بَعْدَهَا، وَأَعُوذُبِكَ مِنْ شَرِّ مَا فِي هَذِهِ اللَّيْلَةِ وَشَرِّ مَا بَعْدَهَا، رَبِّ أَعُوذُبِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُبِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ", "Amsaynaa wa amsal mulku lillah walhamdulillah, laa ilaha illallah wahdahu laa syarika lah, lahul mulku walahul hamdu wa huwa ‘ala kulli syai-in qodir. Robbi as-aluka khoiro maa fii hadzihil lailah wa khoiro maa ba’dahaa, wa a’udzu bika min syarri maa fii hadzihil lailah wa syarri maa ba’dahaa. Robbi a’udzu bika minal kasali wa suu-il kibar. Robbi a’udzu bika min ‘adzabin fin naari wa ‘adzabin fil qobri", "Kami telah memasuki waktu petang dan kerajaan hanya milik Allah, segala puji bagi Allah. Tidak ada ilah (yang berhak disembah) kecuali Allah semata, tiada sekutu bagi-Nya. Milik Allah kerajaan dan bagi-Nya pujian. Dia-lah Yang Mahakuasa atas segala sesuatu.Wahai Rabbku, aku mohon kepada-Mu kebaikan di malam ini dan kebaikan sesudahnya. Aku berlindung kepadaMu dari kejahatan malam ini dan kejahatan sesudahnya. Wahai Rabbku, aku berlindung kepadaMu dari kemalasan dan kejelekan di hari tua. Wahai Rabbku, aku berlindung kepada-Mu dari siksaan di neraka dan siksaan di kubur.", "We have entered the evening and the dominion belongs to Allah, and all praise is for Allah. There is no deity except Allah alone, with no partner. His is the dominion and His is the praise, and He has power over all things. My Lord, I ask You for the good of this night and the good after it, and I seek refuge in You from the evil of this night and the evil after it. My Lord, I seek refuge in You from laziness and the misery of old age. My Lord, I seek refuge in You from punishment in the Fire and punishment in the grave.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_bika_m", "Dzikir", "اَللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوْتُ وَإِلَيْكَ النُّشُوْرُ", "Allahumma bika ash-bahnaa wa bika amsaynaa wa bika nahyaa wa bika namuutu wa ilaikan nusyuur", "Ya Allah, dengan rahmat dan pertolongan-Mu kami memasuki waktu pagi, dan dengan rahmat dan pertolongan-Mu kami memasuki waktu petang. Dengan rahmat dan pertolongan-Mu kami hidup dan dengan kehendak-Mu kami mati. Dan kepada-Mu kebangkitan (bagi semua makhluk).", "O Allah, by You we enter the morning, and by You we enter the evening. By You we live and by You we die, and to You is the resurrection.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_bika_e", "Dzikir", "اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا،وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ الْمَصِيْرُ", "Allahumma bika amsaynaa wa bika ash-bahnaa wa bika nahyaa wa bika namuutu wa ilaikal mashiir", "Ya Allah, dengan rahmat dan pertolongan-Mu kami memasuki waktu petang, dan dengan rahmat dan pertolongan-Mu kami memasuki waktu pagi. Dengan rahmat dan pertolonganMu kami hidup dan dengan kehendakMu kami mati. Dan kepada-Mu tempat kembali (bagi semua makhluk).", "O Allah, by You we enter the evening, and by You we enter the morning. By You we live and by You we die, and to You is the final return.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_istighfar", "Dzikir", "اَللَّهُمَّ أَنْتَ رَبِّيْ لاَ إِلَـهَ إِلاَّ أَنْتَ، خَلَقْتَنِيْ وَأَنَا عَبْدُكَ، وَأَنَا عَلَى عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ، أَعُوْذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ، أَبُوْءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوْءُ بِذَنْبِيْ فَاغْفِرْ لِيْ فَإِنَّهُ لاَ يَغْفِرُ الذُّنُوْبَ إِلاَّ أَنْتَ.", "Allahumma anta robbii laa ilaha illa anta, kholaqtanii wa anaa ‘abduka wa anaa ‘ala ‘ahdika wa wa’dika mas-tatho’tu. A’udzu bika min syarri maa shona’tu. Abu-u laka bi ni’matika ‘alayya wa abu-u bi dzambii. Fagh-firlii fainnahu laa yagh-firudz dzunuuba illa anta", "Ya Allah, Engkau adalah Rabbku, tidak ada ilah yang berhak disembah kecuali Engkau, Engkaulah yang menciptakanku. Aku adalah hamba-Mu. Aku akan setia pada perjanjianku pada-Mu (yaitu aku akan mentauhidkan-Mu) semampuku dan aku yakin akan janji-Mu (berupa surga untukku). Aku berlindung kepada-Mu dari kejelekan yang kuperbuat. Aku mengakui nikmat-Mu kepadaku dan aku mengakui dosaku. Oleh karena itu, ampunilah aku. Sesungguhnya tiada yang mengampuni dosa kecuali Engkau.", "O Allah, You are my Lord. There is no deity except You. You created me and I am Your servant, and I hold to Your covenant and promise as best I can. I seek refuge in You from the evil of what I have done. I acknowledge Your favor upon me and I acknowledge my sin, so forgive me, for none forgives sins except You.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_saksi_m", "Dzikir", "اَللَّهُمَّ إِنِّيْ أَصْبَحْتُ أُشْهِدُكَ وَأُشْهِدُ حَمَلَةَ عَرْشِكَ، وَمَلاَئِكَتَكَ وَجَمِيْعَ خَلْقِكَ، أَنَّكَ أَنْتَ اللهُ لاَ إِلَـهَ إِلاَّ أَنْتَ وَحْدَكَ لاَ شَرِيْكَ لَكَ، وَأَنَّ مُحَمَّدًا عَبْدُكَ وَرَسُوْلُكَ", "Allahumma inni ash-bahtu usy-hiduka wa usy-hidu hamalata ‘arsyika wa malaa-ikatak wa jami’a kholqik, annaka antallahu laa ilaha illa anta wahdaka laa syariika lak, wa anna Muhammadan ‘abduka wa rosuuluk", "Ya Allah, sesungguhnya aku di waktu pagi ini mempersaksikan Engkau, malaikat yang memikul ‘Arys-Mu, malaikat-malaikat dan seluruh makhluk-Mu, bahwa sesungguhnya Engkau adalah Allah, tiada ilah yang berhak disembah kecuali Engkau semata, tiada sekutu bagi-Mu dan sesungguhnya Muhammad adalah hamba dan utusan-Mu.", "O Allah, this morning I call You to witness, and I call the bearers of Your Throne, Your angels and all Your creation to witness, that You are Allah, there is no deity except You alone, with no partner, and that Muhammad is Your servant and Messenger.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_saksi_e", "Dzikir", "اَللَّهُمَّ إِنِّيْ أَمْسَيْتُ أُشْهِدُكَ وَأُشْهِدُ حَمَلَةَ عَرْشِكَ، وَمَلاَئِكَتَكَ وَجَمِيْعَ خَلْقِكَ، أَنَّكَ أَنْتَ اللهُ لاَ إِلَـهَ إِلاَّ أَنْتَ وَحْدَكَ لاَ شَرِيْكَ لَكَ، وَأَنَّ مُحَمَّدًا عَبْدُكَ وَرَسُوْلُكَ", "Allahumma inni amsaytu usy-hiduka wa usy-hidu hamalata ‘arsyika wa malaa-ikatak wa jami’a kholqik, annaka antallahu laa ilaha illa anta wahdaka laa syariika lak, wa anna Muhammadan ‘abduka wa rosuuluk", "Ya Allah, sesungguhnya aku di waktu petang ini mempersaksikan Engkau, malaikat yang memikul ‘Arys-Mu, malaikat-malaikat dan seluruh makhluk-Mu, bahwa sesungguhnya Engkau adalah Allah, tiada ilah yang berhak disembah kecuali Engkau semata, tiada sekutu bagi-Mu dan sesungguhnya Muhammad adalah hamba dan utusan-Mu.", "O Allah, this evening I call You to witness, and I call the bearers of Your Throne, Your angels and all Your creation to witness, that You are Allah, there is no deity except You alone, with no partner, and that Muhammad is Your servant and Messenger.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_bismillah", "Dzikir", "بِسْمِ اللَّهِ الَّذِى لاَ يَضُرُّ مَعَ اسْمِهِ شَىْءٌ فِى الأَرْضِ وَلاَ فِى السَّمَاءِ وَهُوَ السَّمِيعُ الْعَلِيمُ", "Bismillahilladzi laa yadhurru ma’asmihi syai-un fil ardhi wa laa fis samaa’ wa huwas samii’ul ‘aliim", "Dengan nama Allah yang bila disebut, segala sesuatu di bumi dan langit tidak akan berbahaya, Dia-lah Yang Maha Mendengar lagi Maha Mengetahui.", "In the name of Allah, with whose name nothing on earth or in the heavens can cause harm, and He is the All-Hearing, the All-Knowing.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_radhitu", "Dzikir", "رَضِيْتُ بِاللهِ رَبًّا، وَبِاْلإِسْلاَمِ دِيْنًا، وَبِمُحَمَّدٍ صَلَّى اللهُ عَلَيْهِ وَسَلَّمَ نَبِيًّا", "Rodhiitu billaahi robbaa wa bil-islaami diinaa, wa bi-muhammadin shallallaahu ‘alaihi wa sallama nabiyya", "Aku ridha Allah sebagai Rabb, Islam sebagai agama dan Muhammad shallallahu ‘alaihi wa sallam sebagai nabi.", "I am pleased with Allah as my Lord, with Islam as my religion, and with Muhammad (peace be upon him) as my Prophet.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_yahayyu", "Dzikir", "يَا حَيُّ يَا قَيُّوْمُ بِرَحْمَتِكَ أَسْتَغِيْثُ، وَأَصْلِحْ لِيْ شَأْنِيْ كُلَّهُ وَلاَ تَكِلْنِيْ إِلَى نَفْسِيْ طَرْفَةَ عَيْنٍ أَبَدًا", "Yaa Hayyu Yaa Qoyyum, bi-rohmatika as-taghiits, wa ash-lih lii sya’nii kullahu wa laa takilnii ilaa nafsii thorfata ‘ainin Abadan", "Wahai Rabb Yang Maha Hidup, wahai Rabb Yang Berdiri Sendiri (tidak butuh segala sesuatu), dengan rahmat-Mu aku minta pertolongan, perbaikilah segala urusanku dan jangan diserahkan kepadaku sekali pun sekejap mata (tanpa mendapat pertolongan dariMu).", "O Ever-Living, O Sustainer, by Your mercy I seek help. Set right all my affairs, and do not leave me to myself even for the blink of an eye.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_tasbih100", "Dzikir", "سُبْحَانَ اللهِ وَبِحَمْدِهِ", "Subhanallah wa bi-hamdih", "Maha suci Allah, aku memuji-Nya.", "Glory be to Allah, and I praise Him.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
    ("dhikr_kalimat", "Dzikir", "أَعُوْذُ بِكَلِمَاتِ اللهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ", "A’udzu bikalimaatillahit-taammaati min syarri maa kholaq", "Aku berlindung dengan kalimat-kalimat Allah yang sempurna dari kejahatan makhluk yang diciptakanNya.", "I seek refuge in the perfect words of Allah from the evil of what He has created.", "Source text: rumaysho.com (dzikir pagi/petang). Needs ustadz verification; EN is a draft."),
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
