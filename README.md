<p align="center">
  <img src="assets/banner.svg" width="100%" alt="Yashasvi Jain. RTL design, GPU systems, and hardware acceleration. Toothless watches over a moonlit Berk landscape." />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/yashasvi-jain-44a553322/">LinkedIn</a> &nbsp; | &nbsp;
  <a href="mailto:yashasvi.j0293@gmail.com">Email</a> &nbsp; | &nbsp;
  <a href="https://github.com/Y4shu?tab=repositories">Repositories</a>
</p>

## About

I'm an Electrical and Electronics Engineering undergraduate at **ABV-IIITM Gwalior**, interested in RTL design and verification, GPU architecture, and hardware acceleration.

I enjoy working out how the solution (of a problem ofc) becomes a hardware implementation, from arithmetic and pipelining to memory access and verifying it. I also build software projects when something catches my interest (only then).

Currently working on an **FPGA delay-and-sum beamformer for plane-wave ultrasound imaging** and my new and improved v2 **Power Efficient POSIT Multiplier** project.

<img src="assets/signs/experience.svg" width="100%" alt="Experience" />

### C-DAC, Bengaluru
**Research and Development Intern, Hardware Datapath Team** · May 2026 – Nov 2026

- Developed modular RTL for descriptor decoding and 2D tile address generation for Tensor Core SoCs, including row planning, sector generation, swizzling, and ready/valid flow control.
- Implemented pipelined shift-add address calculations with zero DSP utilization in the routed design.
- Achieved **+2.363 ns post-route WNS under a 200 MHz clock constraint** using Vivado 2024.1.
- Studied GPU and Tensor Core architectures, execution models, and mixed-precision datapaths.

### AIonSi
**RTL Design Intern** · Jul 2025 – Sep 2025

- Developed and simulated Verilog RTL for clock-frequency routing in a clock-control subsystem using QuestaSim.
- Worked with design and verification engineers on configurations supporting up to **32 channels**.

<img src="assets/signs/skills.svg" width="100%" alt="Skills" />

| Area | Skills and tools |
| --- | --- |
| HDL and programming | Verilog, SystemVerilog, C/C++, Python |
| Digital design | RTL design, FPGA implementation, pipelined datapaths, fixed-point arithmetic, ready/valid interfaces |
| Verification | RTL simulation, Python reference models, waveform debugging |
| Architecture interests | GPU architecture, Tensor Core datapaths, SoC design, hardware acceleration |
| FPGA and EDA | Vivado, QuestaSim, Cadence Virtuoso, Silvaco TCAD, Logisim |
| Signal processing | MATLAB, Simulink |
| Hardware platforms | PYNQ-Z2, Basys3, STM32 Nucleo-L476RG, Raspberry Pi 5 |
| Development | Git, GitHub |

<details>
<summary>Software, ML, and application development</summary>

PyTorch, TensorFlow, Matplotlib, React, Flutter, Node.js, HTML/CSS, Android Studio.

</details>

<img src="assets/signs/projects.svg" width="100%" alt="Projects" />

### FPGA Ultrasound Beamformer
**In progress** · Verilog, MATLAB, Vivado 2024.1

A delay-and-sum beamformer for plane-wave ultrasound imaging, using a published architecture as a reference. The planned workflow starts with simulated RF data in MUST and a MATLAB reference, followed by a fixed-point RTL pipeline and numerical verification. I'm exploring delay reuse, on-chip sample storage, and pipelined summation, starting with a small configuration before scaling.

### [Power Efficient POSIT Multiplier v1](https://github.com/Y4shu/posit-mac)
Python, Verilog, Vivado

A parameterized posit multiplication project with a Python model supporting 8-, 16-, and 32-bit formats, including encoding, decoding, and normalization. The hardware work focuses on scalable implementation and power optimization.

### CORDIC Trigonometric Processor
Verilog, Python, Vivado

A 32-bit fixed-point cosine processor using 30 iterations of shift-add arithmetic. Verified the RTL against a Python reference model and evaluated numerical accuracy and convergence.

### [StrongARM Latch](https://github.com/Y4shu/StrongARM_Latch)
HSPICE, LTspice

Recreated a published StrongARM latch topology and compared it with a conventional reference under matched nominal 65 nm simulation conditions. Studied delay, power, input kickback, and output overshoot.

### [Worst-Case Robust Beamforming](https://github.com/Y4shu/Beamforming_WC)
Python, NumPy, CVXPY, Matplotlib

A numerical study of beamforming under steering-direction mismatch. Compared sample-matrix inversion, diagonal loading, and an SOCP-based worst-case formulation, with sweeps over snapshot count and uncertainty bounds.

### [HemoCycle](https://github.com/Y4shu/HemoCycle)
Flutter, Machine Learning

A Flutter application exploring non-invasive anemia screening using machine learning.

<img src="assets/signs/activity.svg" width="100%" alt="Activity" />

<p align="center">
  <a href="https://github.com/Y4shu?tab=overview">
    <img src="assets/contribution-flight.svg" width="100%" alt="Toothless flying above Yashasvi's contribution calendar. Brighter green squares indicate more contributions." />
  </a>
</p>

<p align="center"><sub>A little Berk on my corner of GitHub. 🐉</sub></p>
