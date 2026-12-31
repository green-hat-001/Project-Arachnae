# The gripper

I've built two hands for this arm. V1's was my attempt at a human hand, with three fingers pulled by tendons. V2's has two
prongs and one servo. The second one is much simpler, and it's the one that works.

| ![V1's hand, with three soft-tipped fingers](images/build/2026-01-02_v1_hand.jpg) | ![V2's gripper holding a plastic bottle](images/build/2026-09-30_v2_gripper_holding_bottle.jpg) |
|---|---|
| **V1:** three fingers and tendons | **V2:** two prongs, holding a bottle |

## V1: fingers and tendons

Each finger had joints like a real one and was pulled by a tendon. A servo turned a pulley, the pulley wound the tendon
in, and the finger curled.

![V1's hand in CAD, with and without its frame](images/cad/v1_hand.png)

*Fingers in pink, their mount in teal, the servos in dark grey and the tendon pulleys in red.*

The good part was that the whole finger could curl from the rotation of just one pulley.

| ![A tendon spool pulled apart into five pieces](images/build/2026-01-03_v1_tendon_spool_cad.png) | ![The hand wired, with its tendons in](images/build/2026-01-19_v1_hand_wired.jpg) |
|---|---|
| The pulley that winds the tendon in, taken apart | The hand wired up, with its tendons in |

### Why it didn't work

- **It was really hard to get an accurate grip.**
- **Three fingers weren't enough.** I found out later that this kind of finger needs five of them to work. Three human-like
  fingers don't get much grip.

So I pivoted to prongs.

## V2: two prongs

![V2's gripper in CAD, from the front and at an angle](images/cad/v2_gripper.png)

*Prongs in pink, gears in red, links in teal, the servo box in dark grey, and the round housing that joins it to the
forearm in brown.*

This one is a lot more rigid and a lot simpler. One servo turns a gear, that gear turns a second one, and the two prongs
open and close together. The links next to the gears keep the prongs pointing forwards as they move. There are
no tendons.

| ![The gripper from behind, with two gears meshing](images/cad/v2_gripper_gears.png) | ![The gripper on the end of the forearm, with pink fingertips](images/build/2026-09-30_v2_gripper_side.jpg) |
|---|---|
| The two gears that move the prongs | On the arm, with balloon stretched over the prongs for grip |

### Where the design came from

I started from RobotDigg's RC2SR, a two-finger gripper for hobby servos, and changed it to fit this arm. The way it moves and
the links are theirs. I reshaped the frame, the gears and the prongs, and added a box for the ST3215 servo and a housing
that twist-locks onto my forearm and holds the camera.

### How it grips

- **Open and closed are taught.** I jog the gripper to each position on the control page and save it.
- **It stops when it touches something.** While closing, the firmware reads the servo's load. When the load passes a
  limit, it holds that position instead of squeezing harder.
- **Its torque is capped** at 35% of what the servo can do.
- **It has its own wire.** With all five servos on one data line the messages stopped getting through, so the gripper
  got its own ([decision 5](DESIGN_DECISIONS.md)).

### How it's going

On 29 September it picked up an object and let go of it on command, the first time the arm did its actual job. The next day it
carried a bottle while I wore it.

![V2 putting a bottle down](images/v2_placing_a_bottle.gif)

I haven't measured how much it can hold. It also hasn't grabbed anything by itself yet: that needs the
[base joint](BASE_GEARBOX.md) to work first.

## Files

| | |
|---|---|
| V1 hand | [`cad/v1/iteration_2.5/hand/`](../cad/v1/iteration_2.5/hand) |
| V2 gripper, printed parts | [`cad/v2/printed_parts/gripper/`](../cad/v2/printed_parts/gripper) |
| V2 gripper on its forearm | [`Gripper_and_forearm_v2.step`](../cad/v2/assemblies/Gripper_and_forearm_v2.step) |
| V2's first hand, with an ESP32-CAM | [`Hand_module_ESP32CAM.step`](../cad/v2/assemblies/Hand_module_ESP32CAM.step) |
| More pictures | [the gallery](GALLERY.md#v2-section-by-section) |
