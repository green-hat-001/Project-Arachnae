# Project Arachnae

**A low-cost robotic arm you wear on your back, with a camera in its hand.**

Project Arachnae started because I wanted Doctor Octopus's arms. Then it became something for a friend of mine who
doesn't have an arm, and from there a goal: make an assistive arm that people on a tight budget, or in developing countries, could actually build, adapt and
repair. V2 cost me about AED 1,200 (about USD 330) to develop, filament included.

Arachnae is a 1 m, 4-joint arm with a gripper that weighs just under 1 kg. It mounts on a back plate behind the right shoulder blade and
reaches around the body. The camera in the gripper feeds an object detector, and the arm's own firmware plans moves
that avoid the wearer's body.

![V2 putting a bottle down on a table, driven from my phone](docs/images/v2_placing_a_bottle.gif)

*V2 putting a bottle down, driven from my phone.*

![Arachnae worn, September 2026](docs/images/worn_2026-09-30.jpg)

**Short on time? Read these three:** [the base gearbox](docs/BASE_GEARBOX.md), seven redesigns of the joint that still breaks ·
[lessons learned](docs/LESSONS_LEARNED.md), the bugs that taught me the most · [the build gallery](docs/GALLERY.md), November 2025
to October 2026.

## Status (December 2026)

| | |
|---|---|
| **Works on the real arm** | jogging all four joints to commanded angles; the gripper; picking up and releasing an object; voice commands for the gripper; teaching poses; E-STOP and recovery; Wi-Fi control from a phone; over-the-air updates; live object detection from the hand camera |
| **Works in simulation** | the full autonomous grab (scan → approach → grip → lift → hand off → home), checked by 940 automated tests |
| **Not done yet** | **the base joint**: its printed gearbox still breaks under the full arm's weight, after seven redesigns ([the whole story](docs/BASE_GEARBOX.md)). Without it the arm can't lift itself, so autonomous grabbing hasn't run on the real arm yet. |
| **In redesign** | **V3**, an arm built like a spine and bent by cables. The idea is mine and I'm redesigning it now. What's here so far is Claude's rough proof of concept of it, which failed its simulated test ([details](cad/v3/README.md)). |

## How it works

| | |
|---|---|
| **Mechanics** | Shoulder, elbow and wrist driven by ST3215 servos through HTD3M timing belts (6.7:1, 6:1, 2.25:1). The base, which lifts the whole arm, uses a self-locking worm stage into a 10:1 cycloidal reducer. Everything structural is printed in PETG. The gripper has two prongs and one servo, and twist-locks on and off ([why it isn't a hand](docs/GRIPPER.md)). |
| **Electronics** | One Seeed XIAO ESP32-S3 Sense runs everything: five serial bus servos, the camera, Wi-Fi and the control pages. The servos connect to the board through just two resistors per bus. A 3S LiPo powers it. |
| **Firmware** | Multi-turn motion on single-turn servos, inverse kinematics with a model of the wearer's body, seven taught poses, a grab state machine, and a safety layer that never trusts a servo write it hasn't read back. |
| **Voice control** | My phone's microphone listens for key words, and the arm does the matching action, such as gripping or letting go. It started with [this V1 script](archive/v1-arduino/voice_and_tracking.py). |
| **Vision** | YOLOv8s on a laptop reads the hand camera, estimates the object's 3D position (within about 3 cm, calibrated for one bottle so far), and sends it to the arm. Once all the calibration is complete, the YOLO model will run on the user's phone, which becomes the main processing hub for the AI, so no laptop is needed. The phone's battery life, and whether budget phones can run it, haven't been tested yet. |
| **Testing** | The exact firmware compiles on a PC against a simulated servo bus, so every bug I find on the arm becomes a test first. |

Read more: [system overview](docs/ARCHITECTURE.md) · [hardware](docs/HARDWARE.md) · [firmware](docs/FIRMWARE.md) ·
[safety](docs/SAFETY.md) · [testing](docs/TESTING.md) · [vision](docs/VISION.md) · [gripper](docs/GRIPPER.md) ·
[base gearbox](docs/BASE_GEARBOX.md) · [operating the arm](docs/OPERATING.md)

## The story

- [**TIMELINE.md**](TIMELINE.md): day by day, from the first base design in November 2025 to now.
- [**Design decisions**](docs/DESIGN_DECISIONS.md): what I chose and why.
- [**Lessons learned**](docs/LESSONS_LEARNED.md): the failures that taught me the most.

## Repository

| Folder | What |
|---|---|
| [`firmware/`](firmware) | the arm's firmware (PlatformIO, C++), the servo ID tool and the simulator |
| [`vision/`](vision) | the laptop vision pipeline (Python, ONNX Runtime) |
| [`cad/`](cad) | all CAD for V1 and V2: STEP assemblies, print files and the base gearbox iterations, plus the V3 proof of concept ([index](cad/README.md), [rename log](cad/RENAMES.md)) |
| [`docs/`](docs) | how everything works, and why ([index](docs/README.md)), with a [build gallery](docs/GALLERY.md) and [videos](docs/videos/README.md) |
| [`archive/`](archive) | the V1 Arduino code and the first V2 code |

CAD files and models are stored with Git LFS (about 1.1 GB). To clone just the code:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/green-hat-001/Project-Arachnae.git
```

![The full arms in CAD: V1 on the left, V2 on the right](docs/images/full_arms_cad.png)

The full arms are [`V1_full_arm_assembly_v2.step`](cad/v1/assemblies/V1_full_arm_assembly_v2.step) and
[`Full_arm_v2.stp`](cad/v2/assemblies/Full_arm_v2.stp).

## Quick start

```bash
cd firmware
cp Final_Firmware_Main/secrets.h.example Final_Firmware_Main/secrets.h   # Wi-Fi + OTA passwords
tools/host_sim/run_tests.sh      # 940 checks, no hardware needed
pio run -e main_fw -t upload     # flash the XIAO ESP32-S3 over USB-C
```

Then power the arm, join its `ARACHNAE` network and open `http://192.168.4.1/`. Before moving it, read
[SAFETY.md](docs/SAFETY.md) and [OPERATING.md](docs/OPERATING.md).

## History

**V1** (Nov 2025 to Apr 2026): an Arduino Uno R4 driving a NEMA 23 stepper base, DS3218 servos, and a three-finger hand,
my attempt at replicating a human hand, pulled by MG996R servos and rubber-band tendons. V2 swapped it for a two-prong gripper ([why](docs/GRIPPER.md)). Its code is in [`archive/v1-arduino/`](archive/v1-arduino) and its CAD
in [`cad/v1/`](cad/v1).

![V1 on the bench and worn, January 2026](docs/images/v1_bench_and_worn.jpg)

**V2** (February 2026 onward) moved to serial bus servos with position feedback, a single ESP32 with
a camera, and everything above.

More pictures are in the [build gallery](docs/GALLERY.md), and more clips in [`docs/videos/`](docs/videos/README.md).

![V2 with its parts labelled, CAD render](docs/images/v2_labelled.jpg)

**V3** (in redesign): my idea for turning the whole arm into a tensegrity spine, bent by cables from servos on the back. I'm
redesigning it now, and my version will go up when it's complete. Until then, [`cad/v3/`](cad/v3) holds the rough proof of
concept Claude made from the idea in November 2026.

![The V3 proof of concept: a render of the simulation, not a photo](docs/images/v3_simulation.jpg)

## What's next

My friend hasn't tested Arachnae yet, because the base can't hold the arm up reliably. I'm either going to find a fix for the
base or finish V3, and then my friend can test it.

If that works out, I want Arachnae to do more than the expensive prosthetics that offer little real functionality.

## Licence

[MIT](LICENSE) for my own work: use it, change it, build on it. The YOLOv8 models and the parts based on other companies' CAD keep
their own terms, listed in [THIRD_PARTY.md](THIRD_PARTY.md).

## Contact

For more detail, email me at gal1le02620@gmail.com.

## AI Disclosure

I've used Claude, an AI assistant, on this project since September 2026. I used AI for the below:

- **Firmware:** final bug fixes and final simulator tests. Overall commenting and file organisation.
- **Vision:** general, initial research.
- **FEA and V3:** FEA analysis and rough first drafts for V3.
- **Notes:** writing up the docs and timeline from my logs.

**V3 is my idea, and I'm redesigning it myself.** The models and simulations in [`cad/v3/`](cad/v3) are Claude's rough proof of
concept. My version will be uploaded when it's complete.
