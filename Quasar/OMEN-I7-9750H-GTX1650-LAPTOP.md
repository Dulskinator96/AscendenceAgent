# OMEN-I7-9750H-GTX1650 — Windows laptop system profile

**Short identifier:** OMEN-1650
**Recorded:** 2026-12-17, 13:15:32 +08:00
**Status:** owner-supplied local CIM and NVIDIA-SMI examination receipts; not independently rerun remotely.
**Purpose:** portable coursework and local AI development; distinct from the [primary desktop](DULSKINATOR96-WINDOWS-DESKTOP.md), Quasar machine, and separate MSI laptop (inventory pending).

| Component | Measured configuration |
|---|---|
| Manufacturer / model | HP / OMEN by HP Laptop 15-dc1xxx |
| OEM SKU | 6UD95UA#ABA |
| Motherboard | HP 8575, version 21.16 |
| OS | Windows 11 Home x64, build 26300 |
| CPU | Intel Core i7-9750H, 2.60 GHz nominal, 6 cores / 12 threads |
| Reported max clock | 2592 MHz (CIM; not a measured turbo limit) |
| RAM | 12 GiB installed (8 + 4); 11.81 GiB reported usable |
| Slot 1 | SK Hynix HMA81GS6JJR8N-VK, 8 GiB, 2667 MT/s reported |
| Slot 2 | SK Hynix HMA851S6JJR6N-VK, 4 GiB, 2667 MT/s reported |
| Memory array | Two slots, firmware-reported maximum 32 GiB; OEM compatibility not verified |
| Dedicated GPU | NVIDIA GTX 1650, 4096 MiB VRAM, driver 577.03 |
| Integrated GPU | Intel UHD Graphics 630 |
| Internal storage | Samsung MZVLB256HAHQ-000H1 NVMe SSD, 238.47 GiB, healthy |
| Virtualization | Firmware enabled; SLAT and VM monitor extensions supported |
| Battery | Lithium-ion (CIM chemistry 6), 92% charge at examination, design voltage 17.573 V; runtime and health unverified |

## Portable storage (separate physical asset)

TOSHIBA-USB3-2TB: Toshiba external USB 3.0 disk, 1863.02 GiB physical capacity, NTFS volume 1863.01 GiB, 1411.8 GiB free at preflight, healthy, read/write probe passed. Owner confirms it also attaches to the primary desktop. Drive letter E: is specific to the examined session, not a permanent identity. Intended use: coursework archive and portable development storage. Same-disk copies do not protect against physical disk failure.

## Environment checkpoint

At preflight: C: 6.81 GiB free; VS Code present; Git and Ollama not detected on PATH; Python Windows Store alias only; WSL not installed; local AIE coursework repository not found in examined locations. TCP 443 checks to GitHub, Hugging Face, PyPI and Ollama passed; downloads and inference not verified. WSL installation was subsequently proposed, not confirmed. Do not treat this checkpoint as a permanent software inventory.

## Continuity requirements — proposed, not implemented

Preserve shared knowledge, source code, coursework, device-specific environment manifests and verified execution checkpoints across the Predator desktop, OMEN laptop and MSI laptop. Resolve portable storage by volume identity rather than assuming a drive letter. Keep machine-specific runtime configuration separate from shared source. Avoid copying active WSL virtual disks between running hosts; shut down before disconnecting portable storage. Preserve independent copies of important coursework. No synchronization service or new architecture is authorized by this record alone.

## Evidence boundaries

No inference benchmark, thermal test, battery endurance test, or OEM memory upgrade compatibility test has been performed. No serial numbers, usernames, network identifiers or unrestricted system dumps are published. This record does not rename the Windows computer or modify any existing hardware profile.
