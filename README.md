<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Yashasvi Jain. RTL design, GPU systems, and hardware acceleration. Toothless watches over a moonlit Berk landscape." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/yashasvi-jain-44a553322/">LinkedIn</a> &nbsp; | &nbsp;
  <a href="mailto:yashasvi.j0293@gmail.com">Email</a> &nbsp; | &nbsp;
  <a href="https://github.com/Y4shu?tab=repositories">Repositories</a>
</p>

## About

I'm an Electrical and Electronics Engineering undergraduate at **ABV-IIITM Gwalior**, interested in DFT (Desing for Test), Design and verification, GPU architecture, and FPGA Implementation.

I enjoy working out how the solution (of a problem ofc) becomes a hardware implementation, from arithmetic and pipelining to memory access and verifying it. I also build software projects when something catches my interest (only then).

Currently working on an **FPGA delay-and-sum beamformer for plane-wave ultrasound imaging** and my new and improved v2 **Power Efficient POSIT Multiplier** project.

<img src="assets/signs/experience.svg" width="100%" alt="Experience" />

### C-DAC, Bengaluru
**Research and Development Intern, Hardware Datapath Team** · May 2026 – Nov 2026

- Developed a **2D Matrix Memory Accelerator Unit (MMAU)** in SystemVerilog, integrating descriptor decoding, an 18-stage shift-add arithmetic pipeline, tile address generation, Row Planner, Sector Engine, and request formatting.
- Implemented **32-bank** shared-memory addressing, swizzling, and byte-enable generation for FP8/FP16/FP32 transfers, with ready/valid flow control, backpressure handling, request tagging, and completion tracking.
- Verified the integrated MMAU through 12 passing XSim test suites covering address generation, memory requests, backpressure, error handling, and functional correctness.
- Completed out-of-context implementation targeting AMD Alveo U55C using Vivado 2024.1, achieving **+0.759 ns** post-route WNS at a 200 MHz clock constraint with 2,129 LUTs, 3,811 flip-flops, and zero DSP blocks.
- Researched NVIDIA Hopper Tensor Core and AMD CDNA Matrix Core architectures, covering MMA/MFMA instructions, execution models, matrix tiling, GPU memory hierarchies, and mixed-precision datapaths; presented findings to the team.

### AIonSi
**RTL Design Intern** · Jul 2025 – Sep 2025

- Developed and simulated Verilog RTL for clock-frequency routing in a clock-control subsystem using QuestaSim.
- Worked with design and verification engineers on configurations supporting up to **32 channels**.

<img src="assets/signs/skills.svg" width="100%" alt="Skills" />

| Area | Skills and tools |
| --- | --- |
| HDL and programming | Verilog, SystemVerilog, C/C++, Python |
| Digital design | RTL design, FPGA implementation, pipelined datapaths, fixed-point arithmetic, ready/valid interfaces |
| Verification | SystemVerilog Assertions (SVA), RTL simulation, reference-model verification |
| Architecture | SoC design, GPU execution models, Tensor/Matrix Core architectures, memory hierarchies, mixed-precision arithmetic |
| FPGA and EDA | Vivado, XSim, QuestaSim, static timing analysis, Cadence Virtuoso, Silvaco TCAD, Logisim |
| Signal processing | MATLAB, Simulink |
| Hardware platforms | PYNQ-Z2, Basys3, STM32 Nucleo-L476RG, Raspberry Pi 5 |
| Development | Git, GitHub |
| Currently exploring | Design for Test (DFT) and more|

<details>
<summary>Software, ML, and application development</summary>

PyTorch, TensorFlow, Matplotlib, React, Flutter, Node.js, HTML/CSS, Android Studio.

</details>

<img src="assets/signs/projects.svg" width="100%" alt="Projects" />

### [Power Efficient POSIT Multiplier](https://github.com/Y4shu/posit-mac)
SystemVerilog, Python, Vivado

Posit arithmetic hardware with a Posit<16,2> multiplier, a 256-bit quire accumulator, and an exact Python reference model. Currently developing a pipelined revision and comparing conventional and segmented multiplication architectures.

### CORDIC Trigonometric Processor
Verilog, Python, Vivado

A 32-bit fixed-point cosine processor using 30 iterations of shift-add arithmetic. Verified the RTL against a Python reference model and evaluated numerical accuracy and convergence.

<img src="assets/signs/also-built.svg" width="100%" alt="Also built" />

| Project | What I worked on |
| --- | --- |
| **FPGA Ultrasound Beamformer** · In progress | A delay-and-sum beamformer for plane-wave ultrasound imaging. Planning a MATLAB/MUST reference and a fixed-point Vivado pipeline, exploring delay reuse, sample storage, and pipelined summation. |
| **[StrongARM Latch](https://github.com/Y4shu/StrongARM_Latch)** | Recreated a published latch topology and compared delay, power, kickback, and overshoot against a conventional reference using HSPICE and LTspice. |
| **[Worst-Case Robust Beamforming](https://github.com/Y4shu/Beamforming_WC)** | Compared SMI, diagonal loading, and SOCP-based robust beamforming under steering-direction mismatch using Python and CVXPY. |
| **[Scarcity Signals](https://github.com/Y4shu/Scarcity_signals)** | Built a simulation comparing AI accelerator procurement policies under uncertain demand, GPU shortages, and data and power constraints. |
| **[Followclear](https://github.com/Y4shu/Followclear)** | A browser-based tool for comparing Instagram follower exports, with local processing, search, CSV export, and a manual review queue. |
| **[HemoCycle](https://github.com/Y4shu/HemoCycle-2)** | A Flutter and machine-learning hackathon prototype exploring anemia screening through lower-eyelid images. |

<img src="assets/signs/activity.svg" width="100%" alt="Activity" />

<p align="center">
  <a href="https://github.com/Y4shu?tab=overview">
    <img src="assets/contribution-flight.svg" width="100%" alt="Toothless flying above Yashasvi's contribution calendar. Brighter green squares indicate more contributions." />
  </a>
</p>

<p align="center"><sub>A little Berk on my corner of GitHub. 🐉 (I couldn't get only the left tailfin to be red)</sub></p>
