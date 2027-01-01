# CHANGELOG — kiro-pkgbuild

> PKGBUILDs for building custom Calamares packages (`calamares` and `calamares-next`).
> Each build directory is versioned after the upstream Calamares git snapshot.

---

## 2027.01.01

### What Changed
- **calamares-next: Manual partitioning works next to a hibernated Windows that you delete.** It was refused as soon as you chose Manual. Now it warns and goes on; it stops you only when that
  partition is still there on leaving the page, kept or resized. Tested in QEMU with an imitation of a hibernated Windows: kept is refused, deleted installs and starts. Built as r38-20.
- **calamares-next: the "no internet" warning goes away after signing in to Wi-Fi** (Erik, on the Yoga). The installer checked once, at its start. It now checks again every 5 seconds while the
  Welcome page is open, and then also looks up the location. Plugging in the charger clears the battery warning the same way. Built as calamares-next r38-19 and, after
  a complete installation with the same patch on KiroTux, as `calamares` r38-19 (Erik: yes).

### Technical Details
- Patch 0024, on top of 0020. Deleted and formatted partitions go to `kiro_ntfscheck` in GlobalStorage `kiroReleasedWindows`; needs kiro-calamares-config-next of the same day.
- Patch 0023. `ModuleManager::checkRequirements()` already repeated itself for a missing mandatory requirement; now also for a recommended one, only while the first page is open.
  `locale` starts its location lookup again when a check finds internet and the first lookup never ran.
- Tested with the compiled installer on a hidden screen, with a local web server as "the internet". Arriving after 9 seconds: warning gone at the next check, location looked up. Never
  arriving: a check every 5 seconds. After Next: no more checks. The same installer without the patch: one check, the warning stays.

### Files Modified
- `calamares-next-3.4.2.r38.g2050c63-18/PKGBUILD`, `0023-welcome-check-again-for-recommended-requirements.patch` (new there); the flow copies them to `-19`
- `calamares-3.4.2.r38.g2050c63-19/PKGBUILD`, `0023-welcome-check-again-for-recommended-requirements.patch`

## 2026.12.31

### What Changed
- **calamares r38-18: "Swap to file" works on F2FS**, the same as calamares-next r38-18 (patch 0022), after complete installations from a Kiro-next ISO in QEMU and on picard. Goes together with
  kiro-calamares-config, which offers F2FS again. First build of `calamares` from our copy on GitHub.

### Files Modified
- `calamares-3.4.2.r38.g2050c63-17/PKGBUILD`, `0022-fstab-pin-swapfile-on-f2fs.patch` (new there); the flow copies them to `-18`

## 2026.12.30

### What Changed
- **calamares-next: the installer says which disk has Windows, and asks before it is erased** (Erik). The list of disks ends with the systems on each disk ("· Windows"): two SSDs of the same
  model had the same name, and the installer opens on the first one. "Erase disk" on a disk with Windows now asks first, with "Go Back" as the default button; so does "Replace a partition" on the `C:` of Windows. In 14 languages. Built as
  calamares-next r38-16; the same patch is in the source of `calamares` now, after two complete installations from a Kiro-next ISO and a test on a real computer.
- **calamares-next: "Swap to file" works on F2FS** (Erik: "so many things have changed that we should investigate it again"). F2FS left the installer on 2026-10-11, because the first start
  could hang 90 seconds on the swap file. The file is now pinned before it gets its space: active in 0.05 seconds, and hibernation comes back. Built as calamares-next r38-18, with kiro-calamares-config-next 26.12-26;
  `calamares` follows after a complete installation from a Kiro-next ISO.
- **The installer is built from GitHub, no longer from Codeberg** (Erik, after a 504 stopped a build): our copy of Calamares is now `kirodubes/calamares`, with every branch and tag. The recipes of
  Kiro, Kiro-next and KiroTux use it from their next build.

### Technical Details
- Patch 0021. The names come from os-prober, which only finds the disk with Windows' boot files. So NTFS partitions with `/Windows/System32` (`ntfsls`, read only) and BitLocker partitions on
  fixed disks count as Windows too.
- **r38-17, the same day:** on a first start "Replace" on `C:` once gave no question (seen on a KiroTux ISO in QEMU). The check asked `lsblk` for the file systems, and a partition can be gone for a
  moment while Linux reads the partition list again; repeated with `blockdev --rereadpt` in a loop: r38-16 missed Windows, r38-17 asks. It now uses the file systems the installer read itself, and every
  answer of `ntfsls` but "no such folder" counts as Windows. Each partition with its result is in the log.
- `isAtEnd()` is false until the user said yes, so Next calls `next()`, which asks. After "Erase Windows" it calls the view manager's `next()` once more. Coming back to the page asks again.
- Tested in QEMU with three disks (Windows, empty, `C:` without boot files): Enter, Escape, Erase Windows, Back, replacing `C:`; and no question for the empty disk, a data partition, alongside and manual.
- Kiro-next ISO v26.12.30: installed next to Windows (Windows disk identical) and over Windows. On picard: two equal SSDs, a real Windows 11 with BitLocker, both questions right.
- Patch 0022 (`fstab`): on f2fs `f2fs_io pinfile set` on the empty file, then `fallocate`, in place of writing zeroes. Unpinned, the kernel moves all 8 GiB at the first `swapon` (20.6 s measured on
  a fast disk with kernel 7.3.11, the next ones 0.01 s); that also makes a `resume_offset=` noted during the installation wrong. The size stays 8 GiB.
- Tested with the changed files in the live session of Kiro-next v26.12.30 (QEMU), four complete installations: UEFI, BIOS, UEFI encrypted (first starts on a disk limited to 60 MB/s) and F2FS picked by
  hand in the window. Each time no failed units, and the same session after hibernate. Not tested: a real computer, "Replace" and "alongside" with F2FS.

### Files Modified
- `calamares-next-3.4.2.r38.g2050c63-15/`: `0021-partition-name-systems-and-ask-before-erasing-windows.patch`, `PKGBUILD`, `calamares_nl.ts`, `lang-fixes.json`
- `calamares-3.4.2.r38.g2050c63-15/`: the same files; `CLAUDE.md`: building while Codeberg is down
- `calamares-next-3.4.2.r38.g2050c63-17/`: `0022-fstab-pin-swapfile-on-f2fs.patch` (new), `PKGBUILD`
- `calamares-next-3.4.2.r38.g2050c63-18/` (new), `CLAUDE.md`
- `calamares-3.4.2.r38.g2050c63-17/PKGBUILD`: new source

## 2026.12.28

### What Changed
- **Missing spaces in the installer texts** repaired in German, Spanish, French, Italian, Polish and Turkish ("Erstelleneue", "Crea nuova2000MiB").
  Seen right on a Kiro-next ISO in German, French, Spanish and Polish; Italian and French got one more each. Now in calamares and kirotux-calamares too.
- **calamares-next r38-14: readable partition names, and an earlier word about a Windows that wasn't shut down.** The names under the bars were painted black, unreadable on our dark theme;
  they now take the text colour of the theme (patch 0019). A hibernated Windows (Fast Startup) stopped the installation only after everything was filled in; now the partition page says so,
  for "Install alongside" and "Manual partitioning", in 14 languages (patch 0020). The check at the start of the installation stays. `calamares` follows after a complete installation.
- **calamares r38-14: the same two patches (0019, 0020) for Kiro**, after a complete Kiro-next installation in QEMU: names readable, Windows in the boot menu before the first start,
  both systems start, message with a sleeping Windows. The missing spaces are not in it yet: that repair came after the package of the tested ISO.
- The test route for installer changes is in `CLAUDE.md`: QEMU, then `-next` with a Kiro-next ISO, then the production packages.

### Technical Details
- Eleven pairs in `replace`; tried with `lang-fixes.py` on the fork's language files: all found, every `.ts` still valid XML.
- Patch 0020 asks `ntfs-3g.probe` while the disks are read (in the loading thread). `isAtEnd()` is false for a sleeping Windows, so Next calls `next()`, which shows the message.
- Tested in a QEMU machine with a hibernated and a clean NTFS partition, in English and German.

### Files Modified
- `lang-fixes.json` and its checksum in `PKGBUILD`, in the next-r38-14 folder
- `calamares-next-3.4.2.r38.g2050c63-14/` (new), `calamares-3.4.2.r38.g2050c63-14/` (new), `CLAUDE.md`

## 2026.12.26

### What Changed
- **kiro-calamares-config(-next) ships `home/`:** the Discover icon on the live desktop.
- **calamares + calamares-next r38-13: the installer is complete in 12 more languages.** 20 newer texts ("Toggle log", ...) stayed English, and some
  translations showed a wrong number or a broken line (Spanish "partición de 2000MiB2", Brazilian "timezone para 1"). Same repair as the KiroTux installer.
- **Same build: no boot-time file system check for xfs in the installed `fstab`** (patch 0017, our own fix, merged upstream as #2565). The line
  "fsck.xfs: execute failed" still shows once per start: it comes from the initramfs, not from `fstab` (Yoga, 2026-12-26). And **a rare crash while
  the system is copied to the disk is repaired** (patch 0018, upstream #2573, not merged yet).

### Files Modified
- `kiro-calamares-config/PKGBUILD`, `kiro-calamares-config-next/PKGBUILD`
- `calamares-3.4.2.r38.g2050c63-13/`, `calamares-next-3.4.2.r38.g2050c63-13/` (new, with `lang-fixes.py` and `lang-fixes.json`)

## 2026.12.24

### What Changed
- **calamares + calamares-next r38-12: a new swap partition loses its old labels** (patch 0016). When an older swap partition had started a few KiB
  further on the disk, its label stayed behind. The computer then no longer started after hibernate: it waited for the swap partition without a limit.
- **calamares + calamares-next r38-11: rebuilt for boost 1.93.** Arch replaced `libboost_python314.so.1.92.0` with `.so.1.93.0`, so r38-10
  cannot run its Python steps on an ISO built with the new boost. ISOs that are already out keep their own boost and are not affected.

### Technical Details
- r38-12: mkswap writes only the first page. After hibernate that header is "swsuspend" while the old one is still "swap"; blkid sees two types and gives no
  UUID. The patch writes zeros from the second page up to 1 MiB after a plain swap partition is made or formatted. The same patch was tested in the KiroTux
  installer (VM with old labels on every 4 KiB, install, hibernate, same session back). Not yet run from a Kiro ISO.
- Rebuild only: `pkgrel` is the one difference with r38-10. Both packages link `libboost_python314.so.1.93.0` and miss no library.
  Not yet run from a new ISO.

### Files Modified
- `calamares-3.4.2.r38.g2050c63-12/`, `calamares-next-3.4.2.r38.g2050c63-12/` (new)
- `calamares-3.4.2.r38.g2050c63-11/`, `calamares-next-3.4.2.r38.g2050c63-11/` (new), `CHANGELOG.md`

## 2026.12.23

### What Changed (r38-10)
- **calamares + calamares-next: "Go Back" reads right in French and Spanish.** The question before the install starts showed
  "Continuer Retour" and "%Regresar"; now "Retour" and "Regresar".

### Technical Details
- Two `sed` lines in `prepare()` on `lang/calamares_fr.ts` and `lang/calamares_es.ts` (mistakes in the upstream translation).
  The same lines in the KiroTux installer show the right buttons; r38-10 itself still needs an install from a new Kiro ISO.

### Files Modified
- `calamares-3.4.2.r38.g2050c63-10/`, `calamares-next-3.4.2.r38.g2050c63-10/` (new), `CHANGELOG.md`

### What Changed
- **calamares + calamares-next r38-9: the installer no longer crashes on the partition page.** After changing the swap or file system choice the page could
  close the whole installer, seen on a computer without UEFI. A worker thread changed the disk, partition and boot loader lists while the page was
  showing them. Now only the disk scan runs there, one choice is handled at a time, and Next waits until it is done.
  "Replace a partition" and "Revert All Changes" got the same repair.
  r38-8 from the same morning had only half of this repair and is replaced.

### Technical Details
- Patch 0015 `partition-models-in-main-thread.patch`, byte-identical to KiroTux 0017 and to Kiro-NixOS. `revertDevice()` keeps the scan in the
  worker and runs the rest through `runInOwnThread()`; the old `Device` is deleted last; `PartitionModel::init()` releases its lock before the
  reset signal; `ChoicePage` keeps a choice made meanwhile and applies the latest one.
- Tested in the Kiro-NixOS installer (Calamares 3.4.2) in virtual machines: switching choices at random speed, 10 fresh starts each with and
  without UEFI, 0 crashes; the half repair crashed 10 out of 10. In Kiro's own installer (ISO v26.12.23, without UEFI): r38-8 crashed in 3 of 3
  rounds after 4 to 10 choices, r38-9 was good in 10 of 10 (1154 choices).

### Files Modified
- `calamares-3.4.2.r38.g2050c63-9/`, `calamares-next-3.4.2.r38.g2050c63-9/`

## 2026.12.16

### What Changed
- **calamares + calamares-next: each install step shows its own name from the first moment (patch 0014).** Before
  every Python step (grubcfg, bootloader, packages, …) the progress line flashed the generic English "Running
  <module> operation…" for a fraction of a second, also in Dutch, before the step's own translated name appeared.
  Caught on screen in the KiroTux UEFI test round ("Running grubcfg operation…", about 0.3 s). The generic text now
  shows only for a module that has no name of its own. Same fix as KiroTux patch 0016; compile- and apply-checked,
  not yet through a test round. Not built yet: the next flow-calamares / flow-calamares-next run makes -7.
- **Dutch installer: grammar on the Erase-disk option.** "op de geselecteerd opslagmedium" now reads "op het
  geselecteerde opslagmedium" (the only occurrence in `calamares_nl.ts`).

### Technical Details
- Root cause: the job queue reports 0% for each job before `exec()` (`JobQueue.cpp` `JobThread::run()`), and a
  Python job learns its `pretty_name()` only inside `exec()`, after loading the module script. Until then pyboost
  `PythonJob::prettyStatusMessage()` returned "Running %1 operation…".
- Fix: `prettyStatusMessage()` returns the description as is (empty before `exec()`); `exec()` stores the generic
  text only when there is neither `pretty_name()` nor a `run()` docstring (same string and context, so existing
  translations still match); `JobThread::emitProgress()` skips its 0% fallback to `prettyDescription()` /
  `prettyName()` for `Calamares::PythonJob` (checked with `QObject::inherits()`), so the screen keeps the previous
  text for that moment instead of the bare module name. C++ jobs keep the fallback. The pybind11 backend has the same
  pattern but is not built (`-DWITH_PYBIND11=OFF`) and is left unchanged.
- Patch 0014 is byte-identical to KiroTux 0016; it applies without fuzz or offset after 0001-0013 on 2050c63.
- The patch and the `.ts` fix went into the -6 dirs, the newest ones, which flow-calamares copies to -7. The -6 dirs
  (built and published 2026.12.15) are committed with them.

### Files Modified
- `calamares-3.4.2.r38.g2050c63-6/` and `calamares-next-3.4.2.r38.g2050c63-6/`: `0014-pyboost-show-python-job-name-from-the-start.patch` (new), `PKGBUILD`, `calamares_nl.ts`
- `CHANGELOG.md`

## 2026.12.15

### What Changed
- **calamares-next: complete Dutch translation.** Upstream's Dutch file left 304 of 882 strings untranslated, so
  parts of the Summary page ("Set timezone to…", the keyboard and partition lines), the "Continue with Installation?"
  dialog and many install-progress lines stayed English. It also lacked 20 strings the code has gained since
  upstream last refreshed its translation files ("Toggle log", the filesystem-restriction warnings, erofs). All 900 are
  now translated.
- Tested in a throwaway QEMU VM on the kiro-v26.12.13 live ISO, Calamares in Nederlands: Welcome to Finish fully
  Dutch, including the Summary, the confirm dialog and the install progress; the install itself completed.
- **Published as `calamares-next 3.4.2.r38.g2050c63-4`** (flow-calamares-next) and tested on a fresh
  `kiro-next-v26.12.15` ISO: Calamares started in English, switched to Nederlands on the Welcome page, the whole
  install ran in Dutch ("Log tonen/verbergen" included) and succeeded; the installed system booted to a Dutch SDDM
  with `nl_BE.UTF-8`, the `be` keyboard and Europe/Brussels, no failed units, and the test user logged in to XFCE.

- **calamares + calamares-next: the installer fits a 768-pixel screen (patch 0005 extended).** On a 1366x768
  laptop the window opened with Back / Next / Install / Cancel below the bottom of the screen, on every page: our
  branding asks for 1200x800, Calamares capped the height at the free screen height but forgot the title bar, and
  never moved the window up. Patch 0005 already fixed that for a window that grows (long Summary); it now also fits
  the starting size. Found while checking 0005 against stock Calamares (stock has the same bug with our branding;
  0005 itself stays Kiro-only: a stock Summary never grows at 1080p). Tested in a throwaway QEMU VM on the
  kiro-next-v26.12.15 ISO: at 1360x768 the window is 705 + title bar, fully on screen, buttons visible on Welcome
  and Summary; at 1920x1080 still 1200x800, centered.

- **Published as `calamares` and `calamares-next 3.4.2.r38.g2050c63-5`** (one batch, kiro_repo): the extended 0005
  plus the complete Dutch `python.po` (83/83) that had been waiting for the next build.

- **calamares + calamares-next: KiroTux installer bug fixes ported** (Erik's rule: a fix that passed a KiroTux test
  round goes to Kiro production and -next at once; tested in the kirotux-awesome v26.12.15 rounds on VMs, riker,
  picard and msi). Not built yet: the next flow-calamares / flow-calamares-next run makes -6.
  - **The services step no longer warns "Cannot enable systemd unit"** for an optional unit whose package is not on
    the ISO (ananicy-cpp, tuned, tuned-ppd, firewalld, cups.socket): it skips it with a debug line (patch 0010).
  - **New encrypted partitions are 4K-aligned** (patch 0011, port of CachyOS 2462d7a): kpmcore 26.12 formats LUKS2
    with 4096-byte sectors and cryptsetup refused a partition whose size was not a 4K multiple ("Device size is not
    aligned").
  - **The EFI-size warning has spaces between its sentences** (patch 0012): it read "…suitable filesystem.The
    minimum recommended size … MiB.You can continue…" in every language.
  - **Install progress texts are no longer garbled** (patch 0013): a progress line such as "Removing 5 packages."
    could show as "Removing 5 pckages." or with random characters. A Calamares engine bug (use-after-free), found
    in the KiroTux test rounds; the fix itself is compile- and apply-checked only, not yet through a test round.
  - **Step names in the sidebar follow a language change** (patch 0009, deferred one event-loop pass so Summary has
    retranslated its own title).
  - **Dutch installer wording:** informal "je" throughout (keyboard test field, computer-name and password hints,
    new-partition-table question, welcome text, four error texts), "Computernaam", "Wisselgeheugen (met
    Sluimerstand)" without the stray space, "&Versleutel systeem", the New Partition Table button in sentence case
    without the stray spaces, and a shorter new-partition-table dialog text that no longer wraps into the line
    above it (title "Partitietabel aanmaken", "GUID-partitietabel (GPT)").

### Technical Details
- `calamares_nl.ts` ships next to the PKGBUILD and `prepare()` copies it over `lang/calamares_nl.ts`; the build
  compiles it as usual. It was regenerated with `lupdate -no-obsolete` over the same source folders upstream's
  `ci/txpush.sh` uses, so it matches the fork's code (fork HEAD 2050c63; the fork's Dutch file equals upstream's).
- Same informal "je" and terms as the existing Dutch strings (Setup = "voorbereiding", mount = "aankoppelen",
  flags = "vlaggen"); placeholders, HTML tags, accelerators and plural forms checked against the English;
  `lrelease`: 900 finished, 0 unfinished.
- After the ISO test passed, production `calamares` got the same file and PKGBUILD change (Erik: "y"), published as
  `calamares 3.4.2.r38.g2050c63-4`. Both -4 folders now hold the same files; the PKGBUILDs differ only in name,
  conflicts and provides.
- **Patch 0008 sent upstream as Calamares/calamares PR #2563** (Erik: "y"), opened with Codeberg's push-to-PR
  (`git push … HEAD:refs/for/calamares/<topic>`, description as `{base64}`). Once it is merged and the fork is
  synced, drop 0008 from both PKGBUILDs.
- **Dutch Python-module messages complete:** upstream's `lang/python/nl/.../python.po` missed 27 of 83 (mostly error
  texts); `python_nl.po` (83/83, `msgfmt --check` clean) ships next to the PKGBUILD in both -4 folders and `prepare()`
  copies it over. Not built yet: rides along with the next calamares / calamares-next build.
- **Both Dutch files are on Transifex** (Erik's nl translator account, `~/.bin/transifex.sh`): main resource 882/882,
  python 83/83, only the missing strings uploaded (304 + 27 created, 0 existing changed).
- Still English: status lines of Kiro's own Python modules in kiro-calamares-config (no gettext there, e.g.
  "Execute NVIDIA package removal…").

- Extended 0005: a private `keepOnScreen()` bounds the height by the free screen height minus the frame and moves
  the window up when its bottom is below the screen; `ensureSize()` calls it after growing. The frame is only known
  after the window manager frames the window (at show time frame = inner geometry), so a `moveEvent()` override runs
  the fit once, on the first move with a real frame (the WM moves the window down to make room for the title bar),
  and then leaves placement to the user. The new 0005 applies on clean 2050c63 with 0001-0004 before it and
  0006-0008 after it.

- KiroTux port (source: `~/KIROTUX-PKG-BUILD/kirotux-calamares` r38-12): KiroTux 0009 → 0009, 0011 → 0010,
  0013 → 0011, 0014 → 0012. Not ported: 0010 (Summary encryption/swap line, a feature, not marked as a Kiro bug fix)
  and 0012 (`kiroEncrypting` for KiroTux's boot-loader page). 0012 was regenerated for Kiro's series (the KiroTux
  hunk sat 72 lines lower because of its 0010/0012); the other three are byte-identical. All 12 apply in order on a
  clean 2050c63 without offset or fuzz; the patched services-systemd `main.py` passes py_compile.
- 0009 was written for KiroTux's QML step bar (`sidebar: qml`); Kiro uses `sidebar: widget`, which reads the same
  model, so here it only makes the view repaint the step names right after the language change.
- 0010 only skips `enable` of a non-mandatory unit with no unit file in the target (`/etc`, `/run`,
  `/usr/local/lib`, `/usr/lib` systemd dirs; template units check `foo@.service`); mandatory units and real failures
  behave as before.
- `calamares_nl.ts` = KiroTux's file: the diff with ours was exactly these 21 strings, nothing KiroTux-specific;
  xmllint clean. `pkgrel` stays 5 in the -5 folders: the flow copies them to -6 and sets pkgrel there.
- 0013 (= KiroTux 0015, byte-identical): upstream `PythonJob::emitProgress()` built `bp::extract<std::string>` from
  the temporary returned by a module's `pretty_status_message()`. `bp::extract` keeps only a raw `PyObject*`, the
  temporary dies at the end of the statement and `result()` reads a freed str (gdb: "Removing 5 p\x00ckages."). Only
  freshly formatted strings are hit; a module global survives. The fix holds the result in a named `bp::object`;
  the same pattern in `pythonStringMethod()`, the `run.__doc__` lookup and the dict-key extractors in
  `PythonHelper.cpp` gets the same treatment. Both changed files compile against a configured Calamares tree
  without warnings; all 13 patches apply in order on a clean 2050c63. Upstream PR: Erik's call.

### Files Modified
- `calamares-next-3.4.2.r38.g2050c63-3/PKGBUILD`
- `calamares-next-3.4.2.r38.g2050c63-3/calamares_nl.ts` (new)
- `calamares-3.4.2.r38.g2050c63-3/PKGBUILD`, `calamares-3.4.2.r38.g2050c63-3/calamares_nl.ts` (new)

- `calamares-3.4.2.r38.g2050c63-4/0005-window-keep-grown-window-on-screen.patch`, `calamares-next-3.4.2.r38.g2050c63-4/0005-window-keep-grown-window-on-screen.patch` (extended), both PKGBUILDs (sha256); the -4 patch files are now committed too

- `calamares-3.4.2.r38.g2050c63-5/`, `calamares-next-3.4.2.r38.g2050c63-5/` (new, built and published)

- `calamares-3.4.2.r38.g2050c63-5/` and `calamares-next-3.4.2.r38.g2050c63-5/`: `PKGBUILD`, `calamares_nl.ts`,
  `0009-viewmanager-retranslate-sidebar-step-names.patch`, `0010-services-systemd-skip-absent-optional-units.patch`,
  `0011-partition-align-new-luks-partitions-to-4k.patch`, `0012-partition-space-between-efi-warning-sentences.patch`
  (new)
- `calamares-3.4.2.r38.g2050c63-5/` and `calamares-next-3.4.2.r38.g2050c63-5/`: `PKGBUILD`,
  `0013-pyboost-keep-python-results-alive-for-extract.patch` (new)

---

## 2026.12.14

### What Changed
- **New builds `calamares-3.4.2.r4.g841b478-24` and `calamares-next-3.4.2.r4.g841b478-23`** (Erik: "Now", "On all"):
  the three Calamares fixes from the KiroTux XFCE test round, the same patches as kirotux-calamares -6.
  - **0004** Summary page wraps long lines instead of running off the page.
  - **0005** a long Summary page no longer grows the window below a 1080p screen's edge (Back / Install hidden).
  - **0006** an encrypted btrfs root (fs `Btrfs` in GlobalStorage) keeps its subvolume lines in fstab and the btrfs
    module in the initramfs (with kiro-calamares-config's `kiro_bootloader` fix: no more emergency mode).

### Technical Details
- Folders copied from -23 / -22 (pkgrel 24 / 23); 0001-0003 are byte-identical to KIROTUX-PKG-BUILD/kirotux-calamares,
  the source is the same fork HEAD (pkgver r20.gd62849a), where 0004-0006 were built and tested (picard, riker, Yoga).

- **Fork synced with upstream (Calamares moved to Codeberg):** `codeberg.org/erikdubois/calamares` fast-forwarded
  18 commits to upstream 2050c6313 (2026-12-12), incl. #2551 "[luksbootkeyfile] Skip the key file when the initramfs
  is on the ESP" (security: with systemd-boot the LUKS key file sat in the initramfs on the unencrypted EFI
  partition), reverse-order umount and the ZFS cmdline fix. New folders `calamares-…-25` / `calamares-next-…-24`
  (pkgrel only; patches 0001-0006 all apply on the new HEAD, checked in a worktree). The configs set
  `luksbootkeyfile.conf` so the fix knows the bootloader.

- **Swap works again with kpmcore 26.12 (patch 0007 = upstream PR #2560, not merged yet; Garuda ships it).** Arch's
  kpmcore 26.12 (2026-12-04) made Calamares store translated filesystem names for every partition ("Btrfs", "XFS",
  "Linux swap"): a swap partition was left out of fstab, no `resume=` (no hibernation), a second passphrase prompt for
  encrypted swap. Found by comparing other distros' Calamares (HQ STUDIES/CALAMARES-OTHER-DISTROS-FIXES-2026-12.md).
  New folders `calamares-3.4.2.r38.g2050c63-2` / `calamares-next-3.4.2.r38.g2050c63-2`: `pkgver=` now matches the
  fork HEAD, else makepkg resets pkgrel to 1 and the -25/-24 builds came out as r38-1 (a rebuild would repeat it).

- **Partition page crash fixed (patch 0008, our own; not upstream yet).** Picking a swap option on Erase disk
  (and other changes there) sometimes killed the installer: segfaults in `ColorUtils::colorForPartition`,
  `PartitionModel::data` or Qt's painting. Cause: `BootLoaderModel::updateInternal()` called
  `QStandardItemModel::clear()`, which starts a model reset of its own inside the one `update()`/`init()` already
  hold; Qt 6 warns "beginResetModel called ... without calling endResetModel first", rejects the outer
  `endResetModel()`, and the views keep pointers to removed rows. Now `removeRows(0, rowCount())`. Measured on a BIOS
  VM: before 1 crash in 5 runs and ~11 warnings per run; after 0 crashes in 10 runs, 0 warnings; a full BIOS install
  still lists "Master Boot Record of vda" and installs GRUB there.

### Files Modified
- `calamares-3.4.2.r38.g2050c63-3/`, `calamares-next-3.4.2.r38.g2050c63-3/` (new, patch 0008)
- `calamares-3.4.2.r38.g2050c63-2/`, `calamares-next-3.4.2.r38.g2050c63-2/` (new, patch 0007)
- `calamares-3.4.2.r4.g841b478-25/`, `calamares-next-3.4.2.r4.g841b478-24/` (new, fork sync)
- `calamares-3.4.2.r4.g841b478-24/` and `calamares-next-3.4.2.r4.g841b478-23/` (new)

## 2026.11.28 — calamares + calamares-next: the module skip list works again

### What Changed

- `-DSKIP_MODULES` is meant to leave out 37 upstream modules Kiro doesn't use, but it skipped only `bootloader`.
  The other 36 (`contextualprocess`, `displaymanager`, `dummypython`, `netinstall`, `packages`, `packagechooser`,
  `shellprocess`, `tracking`, `zfs`, …) were built and shipped in every calamares and calamares-next package.
  calamares-next now really skips all 37. Smaller package, shorter build.
- Safe for Kiro: none of the 37 is in `settings.conf`. Kiro uses its own `kiro_packages`, `kiro_bootloader`,
  `kiro_displaymanager` and `chwd` from kiro-calamares-config.
- -next only. Production `calamares` follows after a kiro-iso-next install. **`kirotux-calamares` has the same bug
  but must not get this fix as is:** KIROTUX's `settings.conf` uses `packagechooserq@bootloader`, which is on its skip
  list and only works because of the bug. Take `packagechooserq` off that list in the same edit.

### Technical Details

- Cause: the list was a double-quoted string over 37 lines, indented with tabs. Bash's backslash-newline removes
  the newlines but keeps the tabs, and upstream splits the list with `string(REPLACE " " ";" …)` only
  (`src/modules/CMakeLists.txt`), so names like `<tab><tab><tab>contextualprocess` never matched.
- Fix: the names live in a bash array `_skip_modules=( … )` above `build()`, one per line, passed as
  `-DSKIP_MODULES="${_skip_modules[*]}"` (joined with single spaces).
- Verified with a CMake configure of the fork's `d62849a`: 37 × "Skipping module … (user request)"; the 23 upstream
  modules still built are exactly the upstream ones Kiro's `settings.conf` uses.
- Edited in `calamares-next-3.4.2.r4.g841b478-19/` (the newest folder; flow-calamares-next copies it to `-20`).
- Built as `calamares-next-3.4.2.r20.gd62849a-20`: 23 modules in `/usr/lib/calamares/modules` (production `-19`
  still has 58), installed size 8.0 MB instead of 10.7 MB.
- kiro-iso-next install with `-20` (UEFI VM, Erase disk): all 42 jobs ran, root type set, no failed units.
- Then ported to production: `calamares-3.4.2.r4.g841b478-19/PKGBUILD` now equals calamares-next's except the
  name, pkgrel, `conflicts=` and `provides=` lines; flow-calamares builds it as `-20`.
- New `.codespellrc`: the global pre-commit hook runs codespell on `.desktop` files, and the translations in
  `cal-kiro.desktop` (`Sistem`, `Instal`, `Instale`, `Installator`) blocked every commit of a new build folder.

### Files Modified

- `.codespellrc`
- `calamares-next-3.4.2.r4.g841b478-19/PKGBUILD`
- `calamares-3.4.2.r4.g841b478-19/PKGBUILD`
- `CHANGELOG.md`

## 2026.11.28 — calamares-next: systemd root partition type + formats follow the picked language

### What Changed

- **UEFI installs mark `/` with the systemd root partition type** (`SD_GPT_ROOT_X86_64`,
  `4f68bce3-e8cd-4db1-96e7-fbcaf984b709`). With systemd-boot (Kiro's UEFI default) systemd's gpt-auto
  generator can then find the root partition by itself, so a broken `fstab` or boot entry no longer
  leaves the system unbootable. Ported from CachyOS cachyos-calamares `6d6b96fc0`.
- **Picking a language on the Welcome page now also sets the number, date and currency formats.** Before,
  GeoIP set the location while the UI was still English, every `LC_*` became `en_US`, and a language
  picked afterwards only changed `LANG` (picard, 2026-11-24: `LANG=nl_BE`, US dates and dollars). Every
  Calamares distro with GeoIP has this bug; upstream, CachyOS and mainstreamos are unchanged.
- **-next only.** Production `calamares` follows after an install test in 2–3 languages.

### Technical Details

- `0002-partition-root-systemd-gpt-type.patch` — `PartitionLayout::createPartitions()`: when a layout
  entry has no `partType`, its mount point is `/` and `PartUtils::isEfiSystem()`, call
  `setType("4f68bce3-…")`. An explicit `type:` in a `partitionLayout` still wins; Kiro sets none.
- `0003-locale-recompute-lc-on-language-change.patch` — `src/modules/locale/Config.cpp`: the no-argument
  `Config::setCurrentLocation()` runs on every locale-page activation (`LocaleViewStep::onActivate`). When
  the language is not explicit, a location is set and `explicit_lc` is false, it now copies the `lc_*`
  fields from `automaticLocaleConfiguration()` (which reads the Welcome page's `LANG` from GlobalStorage)
  and emits `currentLCStatusChanged` / `currentLCCodeChanged`. The 9-field copy is a static helper
  `copyLCValues()`, shared with the location overload. Formats set by hand on the locale page stay.
- Both patches apply without fuzz on the fork's HEAD `d62849a` (the `3.4.2.r20` source) and the locale +
  partition modules compile there without new warnings.
- Added to `source=` / `sha256sums` and applied in `prepare()` after the 0001 keyboard patch.
- `pkgver` set to `3.4.2.r20.gd62849a` (was the stale `r4.g841b478` placeholder). When `pkgver()` returns
  a different value, makepkg rewrites `pkgrel=1`. That is why kiro_repo holds `r20.gd62849a-1`, and why
  the patched build would have come out under the same file name. With the two in step, the build keeps
  its folder's pkgrel (`-19`) and is a real upgrade.
- **Built and verified (install 1, VirtualBox "Kiro next", UEFI, kiro-iso-next, 2026-11-28):**
  `calamares-next-3.4.2.r20.gd62849a-19` on the live ISO. GeoIP answered Europe/Brussels at 07:09:48; Nederlands
  was picked 53 s later. The target's `/etc/locale.conf` has `LANG` and every `LC_*` = `nl_BE.UTF-8`, and
  `/` (`sda2`, ext4) has PARTTYPE `4f68bce3-e8cd-4db1-96e7-fbcaf984b709`. **Install 2 (encrypted, Deutsch picked 5 s after GeoIP)**:
  LUKS2 root on `sda2` with PARTTYPE `4f68bce3-…`, unlocks and boots (systemd-boot, `rd.luks.uuid`); every `LC_*` =
  `de_BE.UTF-8`. **Install 3 (Français picked
  13 s after GeoIP, then language and formats both set by hand to English (US) on the locale page, back to Welcome
  with French still selected, forward again)**: the hand-set values stayed, and the target's `/etc/locale.conf` has
  `LANG` and every `LC_*` = `en_US.UTF-8`. All three -next installs passed.
- **Production `calamares` gets the same changes** (2026-11-28, after the v26.12.01 release): both patches copied into
  `calamares-3.4.2.r4.g841b478-18/`, and its PKGBUILD now matches calamares-next's apart from `pkgname`,
  `conflicts` and `provides`. That includes `pkgver=3.4.2.r20.gd62849a`: the build becomes `-19`, not another `-1`.

### Files Modified

- `calamares-next-3.4.2.r4.g841b478-18/PKGBUILD`
- `calamares-next-3.4.2.r4.g841b478-18/0002-partition-root-systemd-gpt-type.patch` (new)
- `calamares-next-3.4.2.r4.g841b478-18/0003-locale-recompute-lc-on-language-change.patch` (new)
- `calamares-3.4.2.r4.g841b478-18/PKGBUILD`, `0002-…patch`, `0003-…patch` (production)
- `CHANGELOG.md`

## 2026.11.03 — calamares-next: drop untranslated languages from the language menu

### What Changed

- The Calamares welcome page listed Japanese twice (`ja` and `ja-Hira`). `ja-Hira` (hiragana-only
  Japanese) has 0 of 882 UI strings and 0 of 83 Python job strings translated, so choosing it gives an
  English installer.
- Upstream marks 16 languages as "incomplete": `bs es_PR fr_CA gu ie ja-Hira kn lo lv mk ne_NP ta_IN ur zh
  zh_HK` and Telugu. All are 0–5% translated except `ie` (51%). `calamares-next` now builds without all 16,
  `ie` included; the menu goes from 82 to 66 languages. Users of those languages pick a complete
  sibling (`ja`, `es`, `fr`, `zh_CN`/`zh_TW`) or English, which is what they effectively got before.
- Same change in the stable `calamares` the same day, on Erik's go. Its next build also moves from
  `841b478` to the fork's newer upstream commits (see Technical Details).

### Technical Details

- Upstream `CMakeLists.txt` keeps the languages in `_tx_complete` / `_tx_good` / `_tx_ok` /
  `_tx_incomplete` and appends `_tx_incomplete` to `CALAMARES_TRANSLATION_LANGUAGES` only when
  `CALAMARES_RELEASE_MODE` is OFF. Turning release mode on would also change versioning and other build
  behaviour, so `prepare()` instead empties the list with a range `sed`:
  `/^set( _tx_incomplete /,/)/c\set( _tx_incomplete )` (the list spans two lines).
- The list can't be filtered from `kiro-calamares-config`: it is compiled into libcalamares.
- Completeness counted from `lang/calamares_<lang>.ts` (`type="unfinished"`) in the fork at `841b478`.
- `flow-calamares-next` copies this `-17` folder to `-18` and bumps `pkgrel` itself.
- Built as **`calamares-next 3.4.2.r20.gd62849a-1`**, not `…r4.g841b478-18`: the fork had moved 16 commits
  ahead (upstream partition fixes — 4k alignment on manual partitioning, no legacy Boot flag on GPT root —
  non-geographic time zones, Transifex merges), and makepkg resets `pkgrel` to 1 when `pkgver()` changes.
  Verified in the package: `libcalamares.so.3.4.3` no longer contains `ja-Hira`, `fr_CA` or `zh_HK`
  (the `-17` stable lib does), while `ca@valencia` and `zh_TW` remain.

### Files Modified

- `calamares-next-3.4.2.r4.g841b478-17/PKGBUILD`
- `calamares-3.4.2.r4.g841b478-17/PKGBUILD`
- `CHANGELOG.md`

---

## 2026.08.25 — field verification of the `kiro-trust-desktop-launchers` fix

### What Changed

- **No code change.** This entry records that the 2026.08.22 `-Dm755` fix is confirmed working on
  a shipping ISO, closing the one item that could not be verified from an installed system.
- The script installs to `/home/liveuser/` and `/usr/local/bin` and only runs in a **live**
  session, so every check before today could confirm the package *contents* but not the
  behaviour. Verified now against a live boot of **`kiro-v26.08.25`**.
- **Result: the "Untrusted application launcher" dialog is gone.** Erik launched Calamares from
  the desktop "Install kiro" icon with no prompt.

### Technical Details

Evidence gathered over SSH from the live session (`liveuser`, VirtualBox NAT 2020 → 22):

- `/usr/local/bin/kiro-trust-desktop-launchers` is `-rwxr-xr-x` (mode `0755`) — the `-Dm644` →
  `-Dm755` change from `-17` is present on the ISO.
- `kiro-trust-launchers.service` is `enabled` in
  `~/.config/systemd/user/default.target.wants/`, ran this boot, and exited
  `Main PID: 883 (code=exited, status=0/SUCCESS)`.
- `~/Desktop/cal-kiro.desktop` carries all three things the script sets: the exec bit,
  `metadata::trusted: true`, and `metadata::xfce-exe-checksum` = `440421000b96f1838f7a1…`, which
  matches the file's actual `sha256sum` of `440421000b96f1838f7a14b0…`. The runtime-computed
  checksum lining up with the on-disk file is the specific thing Thunar 4.20 tests, so this is
  the fix working rather than merely running.
- Note the `status=0/SUCCESS` masking described in the 2026.08.22 entry still applies — the unit
  would report success even with the bug present, which is why the checksum/permission evidence
  above matters more than the unit state.

### Files Modified

- `CHANGELOG.md` (this entry only — no PKGBUILD or package changes)

---

## 2026.08.22 — `calamares-3.4.2.r4.g841b478-17` / `calamares-next-3.4.2.r4.g841b478-16`

### What Changed

- **`kiro-trust-desktop-launchers` was being installed non-executable.** Both PKGBUILDs used
  `install -Dm644` for a `#!/bin/bash` script, so it landed at mode `0644` on the live ISO.
  Running it directly returns **exit 126 / Permission denied**.
- **Consequence:** the XDG autostart entry that is the script's *intended* trigger —
  `~/.config/autostart/trust-desktop-launchers.desktop`, whose `Exec=` points straight at the
  path — has been failing silently on every live boot. XFCE/Thunar then pops the "Untrusted
  application launcher" dialog on the desktop "Install kiro" icon, which is exactly the
  prompt this script exists to prevent.
- **Why it went unnoticed:** `kiro-trust-launchers.service` invokes it as
  `ExecStart=/bin/bash /usr/local/bin/kiro-trust-desktop-launchers`. Passing the script to
  `bash` as an argument bypasses the exec bit entirely, so the unit reported
  `status=0/SUCCESS` and masked the broken permission for as long as it has been wrong.
- Fixed to `install -Dm755` in both tracks. New build dirs rather than in-place edits, because
  `-16` / `-15` are already built and shipped on ISO v26.08.22.

### Technical Details

- `calamares-3.4.2.r4.g841b478-17/PKGBUILD` — `pkgrel=16` → `17`, line 151 `-Dm644` → `-Dm755`.
- `calamares-next-3.4.2.r4.g841b478-16/PKGBUILD` — `pkgrel=15` → `16`, same one-line change.
- Both dirs are otherwise byte-identical copies of their predecessor (the vconsole XKB patch,
  `build.sh`, `install`, `cal-kiro.desktop`, `calamares_polkit`, the unit and the script itself
  all carry over unchanged).
- **Both trigger paths are deliberately kept.** The `.desktop` and the systemd user unit now
  both work, and the script is idempotent — it only ever runs `chmod +x` plus two `gio set`
  calls in a loop, each `|| true`-guarded. Removing either mechanism would risk the feature on
  whichever session type the other one doesn't cover, for no gain.
- `calamares-wayland` in `~/KIROTUX/KIROTUX-PKG-BUILD/` carries the identical `-Dm644` bug at
  line 148 and was **intentionally left untouched** at Erik's instruction.
- Found by `/kiro-check` against a live ISO boot of v26.08.22.

---

## 2026.08.18 — `calamares` / `calamares-next` `-3.4.2.r4.g841b478-15`

### What Changed

- **New build dirs `calamares-3.4.2.r4.g841b478-15` and `calamares-next-3.4.2.r4.g841b478-15`**
  (both `pkgrel=15`) carrying a downstream patch:
  **`0001-keyboard-persist-xkb-state-in-vconsole-conf.patch`**.
- The patch makes Calamares write `XKBLAYOUT=` / `XKBMODEL=` / `XKBVARIANT=` / `XKBOPTIONS=`
  into the installed system's `/etc/vconsole.conf`, next to the `KEYMAP=` line it already wrote.
- **Why:** systemd >= 256 reads the X11/XKB keyboard configuration from `vconsole.conf`, not
  from `/etc/X11/xorg.conf.d/00-keyboard.conf`. Reproduced on a running system with systemd 261:
  `00-keyboard.conf` correctly held `XkbLayout "be"`, yet `localectl status` reported
  `X11 Layout: (unset)`. Everything that asks systemd-localed for the layout — Wayland
  compositors, greeters, desktop settings panels — got nothing on a fresh install.

### Technical Details

- Backported from CachyOS/cachyos-calamares commit `5afd22bd0` (PR #245), **trimmed to the
  vconsole change only**. The upstream commit also swaps X11 variant handling over to a new
  `variantList()` helper; that is a separate behavioural change affecting `writeX11Data()` and
  `writeKeyboardData()`, and was deliberately left out to keep the patch minimal. The vconsole
  variants therefore use the same `removeEmpty( { additionalVariant, m_variant } )` expression
  the tree already uses for X11, so the two files stay consistent.
- The patch also drops any stale `XKB*` lines already present in `vconsole.conf` before
  appending the new ones, so re-running the job cannot leave two conflicting values behind, and
  checks the return value of the read-side `file.open()`, which was ignored.
- `/etc/X11/xorg.conf.d/00-keyboard.conf` is still written exactly as before, for bare X11 sessions.
- Applied as a real patch file rather than a commit on `codeberg.org/erikdubois/calamares`, so
  the fork stays untouched. Wired into `prepare()` with `patch -Np1 -d "$srcdir/$_pkgname"` —
  the `-d` form is required because `prepare()` never `cd`s into the source tree.
- Verified to apply cleanly against a pristine `--depth 1` clone of the fork at `841b478`.
  **Not compile-tested** — `build.sh` (`makepkg`) is the real check.
- Note: `source=` pins no `#commit=` fragment, so `makepkg` builds the fork's default-branch tip.
  The patch was generated against that tip; if the fork moves, the patch may need refreshing.
- Drop the patch once the fix lands in the Calamares tree we build from.

- Both tracks build from the same fork with the same `_pkgname=calamares`, so the patch file is
  byte-identical in both dirs and the two PKGBUILDs now differ only in `pkgname`, `conflicts` and
  `provides`.

### Files Modified

- `calamares-3.4.2.r4.g841b478-15/PKGBUILD` — `pkgrel` 14 -> 15; patch added to `source=` +
  `sha256sums=`; `patch -Np1` step added to `prepare()`
- `calamares-3.4.2.r4.g841b478-15/0001-keyboard-persist-xkb-state-in-vconsole-conf.patch` — new
- `calamares-next-3.4.2.r4.g841b478-15/` — new build dir, copied from `-14` with the same
  `pkgrel` bump, patch file and `prepare()` wiring

---

## 2026-04-26 — `calamares-3.3.14.r132.g841b478-4`

Latest build — both `calamares` and `calamares-next` variants at version `-4`:

- **`PKGBUILD`** — full build definition (124 lines)
- **`build-calamares`** — build automation script (46 lines)
- **`cal-kiro.desktop`** — launcher (240 lines)
- **`calamares-wrapper`** — launch wrapper (38 lines)
- **`calamares_polkit`** — polkit rule (6 lines)
- **`install`** — post-install hook (40 lines)
- **Patched modules included:**
  - `bootloader/main.py` (966 lines) — custom bootloader logic
  - `packages/main.py` (832 lines) — custom package handling

**Previous builds in repo (newest → oldest):**

| Build dir                                   | Notes                                     |
|---------------------------------------------|-------------------------------------------|
| `calamares-3.3.14.r132.g841b478-4`          | Current — both calamares + calamares-next |
| `calamares-3.3.14.r132.g841b478-3`          | Previous iteration                        |
| `calamares-3.3.14.r132.g841b478-2`          | Earlier iteration                         |
| `calamares-3.3.14.r87.g3f6cd83-1`           | Earlier upstream snapshot                 |
| `calamares-3.3.14.r90.g53c70f8-1`           | Earlier upstream snapshot                 |
| `calamares-3.3.14.r81.g55f0c9e-2`           | Earlier upstream snapshot                 |
| `calamares-git-3.3.14.r51.g3b9ef52-2`       | Original `-git` named build               |
| `calamares-next-3.3.14.r132.g841b478-2/3/4` | Next-track parallel builds                |

---

## Build Structure

Each versioned folder contains:
```
PKGBUILD
build-calamares          # builds and installs the package
cal-kiro.desktop         # Calamares desktop launcher
calamares-wrapper        # shell wrapper for launch
calamares_polkit         # polkit authentication rule
install                  # pacman install hook
modules/
  bootloader/            # patched bootloader module
  packages/              # patched packages module
```
