# V3: rough proof of concept

**Everything in this folder is a rough proof of concept that Claude, an AI assistant, made from my V3 idea in
November 2026.** It was a way to see whether an arm built like a spine and bent by cables was worth pursuing. Nothing
here has been printed or tested on hardware, and every number and graph comes from a simulation.

I'm now redesigning V3 myself and taking it further. My version will be uploaded here when it's complete.

![The proof of concept on a seated wearer: a render of the simulation, not a photo](../../docs/images/v3_simulation.jpg)

## The idea

A tensegrity spine: a stack of printed vertebrae held apart by short cables and bent by long ones, pulled by servos on the
back. It came from a [Doctor Octopus build by Tyler Csatari](https://www.instagram.com/reel/De2eRQPSavN/) that used a
floating joint after its rigid ones snapped.

## What's here

| Folder | What | Verdict |
|---|---|---|
| `vertebrae/` | three vertebra designs (`cross`, `tetra`, `ypair`), each alone and as a joint | `cross` was the strongest of the three in simulation |
| `spool_module/` | the first box for the cable servos, spools and brake | too bulky |
| `mount/`, `slim_mount/`, `shell_mount/` | three ways to carry it on the back | rough concepts |
| `base_v3/`, `pod/` | a rotating base with a cycloidal gearbox, and the servo pod on top of it | **a bad design: I don't expect this gearbox to work, so it is here as a visual only** |
| `graphs/` | the simulation graphs and stress pictures | below |

## What the simulations showed

The proof of concept **failed its own table test**. It gripped the can but set it down 77 mm off, because the spine
twisted to about twice the point where its cables go slack. Twist is the main thing my redesign has to fix.

![Hand error and cable tension through the simulated table task](graphs/sim_task.png)

It also isn't lighter than V2: the CAD puts it at about 1 kg, and V2 weighs just under 1 kg. The older graphs compare it
with a V2 figure that was too high.

| Graph | Shows |
|---|---|
| [`buckling_and_twist`](graphs/buckling_and_twist.png) | the load that buckles the spine, and the poses where a cable goes slack |
| [`sweep_plant`](graphs/sweep_plant.png) | the table task repeated on slightly different builds; red is a failure |
| [`reach`](graphs/reach.png), [`reach3d`](graphs/reach3d.png) | where the hand can get to, from the side and over a table |
| [`prb_shapes`](graphs/prb_shapes.png), [`prb_chosen_shape`](graphs/prb_chosen_shape.png) | how far the spine sags from the commanded shape |
| [`prb_stiffness_window`](graphs/prb_stiffness_window.png), [`prb_torque_off`](graphs/prb_torque_off.png) | the effect of joint stiffness, and where the arm settles with the power off |
| [`prb_imu_count`](graphs/prb_imu_count.png) | how many motion sensors it takes to know where the hand is |
| [`spool_tradeoff`](graphs/spool_tradeoff.png), [`thickness_sweep`](graphs/thickness_sweep.png), [`taper_balance`](graphs/taper_balance.png) | spool size, arm thickness and taper against cable tension |
| `vertebra_*_cable`, `fea_*`, `mount_bracket_fea_*` | stress in the printed parts |
