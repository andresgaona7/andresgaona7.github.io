---
title: Letting a Swarm Tune the Machine
subtitle: Particle swarm optimization for gantry synchronization and spectrometer-guided optical alignment
date: 2026-01-27T16:43:08+08:00
weight: 80
author: Andrés Gaona
featuredImage: post_03/cover-authentic.webp
categories:
  - Control systems
  - Optimization
tags:
  - Control systems
  - Optimization
  - Motion control
  - PSO
facts:
  - label: Role
    value: "Designed the tuning algorithm and its safeguards, and built the optical tuning application"
  - label: Team
    value: "Solo"
  - label: Duration
    value: "About three months on the gantry, one on the optics"
  - label: Stack
    value: "C++, C#, Python, MATLAB / Simulink, MCCL"
  - label: Status
    value: "Tested on a real gantry and a real optical setup"
  - label: Key result
    value: "Gantry synchronization error cut by about 90% at 3 and 5 Hz"
  - label: Code
    value: pso-autotuner on GitHub
    url: https://github.com/andresgaona7/pso-autotuner
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

I built an automatic tuner that searches for machine settings by trying them on the real hardware and scoring the sensor feedback. I used it on two machines. On a two-motor gantry it found controller gains that cut the synchronization error between the motors by roughly 90% at 3 and 5 Hz. On an optical setup it moved three motors until a spectrometer reported enough light at a chosen wavelength.

<!--more-->

## The problem in plain language

Many machines have a few settings that decide whether they run well. Examples are the gains of a controller or the position of a mirror or a lens. Finding good values usually means an engineer changes one number, runs the machine, looks at the result, and repeats. The settings affect each other, and the measurements are noisy, so this trial and error can take a long time and depends on who is doing it.

I wanted the machine to do that loop itself: **propose settings, run them, measure the result, and keep the best**.

## What is particle swarm optimization?

Particle swarm optimization (PSO) is a search method inspired by a flock looking for food. Each *particle* is one guess, such as a pair of controller gains. After every round, each particle moves partly toward the best spot it has found and partly toward the best spot the whole flock has found. Over a few rounds, the flock gathers around a good answer.

PSO does not need a mathematical model of the machine. It only needs a score for each guess. That made it a good fit for real hardware, where the score can come straight from the sensors.

## How the tuning loop works

![Five-step tuning loop from proposing settings to updating the swarm, applied to a gantry and an optical setup](post_03/tuning-loop-portrait.svg "The same loop drove both machines. Only the settings being searched and the sensor being read changed.")

Every guess is tested on the physical machine, so the search is slow compared with a simulation. It is also honest: the score reflects the friction, noise, and quirks of the real hardware rather than an idealized model.

## Application 1: keeping two gantry motors in step

An H-type gantry carries a bridge on two parallel rails, with one motor on each rail. Both motors receive the same position command, but small mechanical and electrical differences make them drift apart. That difference, the *synchronous error*, twists the bridge and can trip the drives' overcurrent protection.

A synchronization controller measures the difference between the two encoders and corrects the command sent to each motor. It is a PID controller, so its behavior depends on three gains. The tuner's job was to find gains that keep the error small.

### The main technical challenge

PSO only works if the score is trustworthy. On this gantry, it was not at first. Running the same gains twice gave visibly different error curves, so the swarm could chase noise instead of real improvement. Some gains also looked fine for a short test but slowly grew into an oscillation.

I added three safeguards between the encoders and the score:

- **Noise filtering.** A simple Kalman filter smoothed the error signal so that two runs with the same gains produced nearly the same score.
- **Rejecting odd trials.** Each candidate ran several times. A running estimate of the typical result, with a confidence interval around it, let the tuner ignore the occasional trial that broke the pattern.
- **Catching slow instability.** Each test lasted only 10 seconds, too short to see a slowly growing oscillation directly. The tuner fitted an exponential curve to the peaks of the encoder signal. If the peaks were clearly growing, it gave that candidate the worst possible score so the swarm moved away from it.

The score itself was a time-weighted squared error, sampled every millisecond. Weighting later samples more heavily rewarded gains that settled well, which mattered more on this machine than the first moments of the move. The integral gain made the search unstable and slow, so I held it at zero during the search and fine-tuned it by hand afterward. PSO searched the proportional and derivative gains.

### What the gantry tests showed

![Measured synchronous error during a 3 Hz move, without control and with the PSO-tuned gains](post_03/sync-error-portrait.svg "Two seconds of encoder data from the gantry during a 3 Hz sinusoidal move, plotted on the same scale. Without synchronization control the motors drift up to about 30 encoder counts apart; with the tuned gains they stay within about 6.")

I ran sinusoidal moves at 1, 3, and 5 Hz, with and without the tuned controller. The average absolute synchronous error, in encoder counts and averaged over repeated tests, was:

- **1 Hz:** from 2.39 to 1.06. The error was already small at this speed.
- **3 Hz:** from 17.15 to 1.81, and the largest peak dropped from 30 to 6.
- **5 Hz:** from 36.90 to 3.75, and the largest peak dropped from 66 to 10.

The search usually settled in fewer than 10 iterations. Repeated runs returned almost the same proportional gain. The derivative gain varied more between runs, but always within a range where the difference barely changed the error. The tuned gains also followed a consistent trend: faster moves called for a higher proportional gain and a lower derivative gain.

These tests used the gantry without a load. I did not test the tuned gains under different payloads.

## Application 2: aligning optics against a spectrometer

The second machine was an optical setup with three motorized axes in front of a light source. Each axis could travel 20 mm. A spectrometer measured the light that came through, and the goal was to position the three motors so that the reading at one chosen wavelength, for example 545 nm, landed in a target range.

Here, each particle was a set of three motor positions, and the score came from the spectrometer counts at the target wavelength. Two simple rules shaped the search. A reading had to stay within the user's optimization limits for the search to continue. As soon as the best reading passed the upper limit, the search stopped and reported success. With 20 particles and 20 iterations, a full search was designed to take about five minutes.

![The tuning application with its settings, the swarm's progress chart, and the live spectrum](post_03/img2.webp "The application I built for the optical setup. On the left are the search and spectrometer settings. The top chart shows the three motor positions and the score at each iteration, and the bottom chart shows the live spectrum with the target wavelength marked.")

{{< project-video src="post_03/img1.mp4" poster="post_03/video-poster.webp" caption="A recorded search: the motor positions and score evolve in the top chart while the spectrum updates below. The camera on the right shows the three motorized axes in the setup." >}}

## How much time it saved

Tuning settings like these by hand typically took hours of trial and error. The automated searches finished in minutes: under 10 iterations on the gantry, and about five minutes for a full search on the optical setup. I did not run a formal side-by-side comparison against manual tuning, so I treat that as a practical observation rather than a measured result.

## How I built it

I worked on the gantry first, for about three months, and then on the optical setup, for about a month.

**Simulation first.** I modeled one motor and then the two-motor gantry in MATLAB and Simulink to try the PSO loop safely before touching the machine.

**Gantry tuner in C++.** The deployed tuner ran in C++ on the gantry's PC and talked to the motion-control card through its driver library. It set the gains, ran each 10-second test, read both encoders, and applied the filtering, trial rejection, and instability check before scoring.

**Analysis in Python.** I used Python to explore the noise filter and the instability test on recorded data, and to compare objective functions and test results across frequencies.

**Optical tuner in C#.** For the second machine, I rewrote the optimizer in C# and built a Windows application around it. It reads the spectrometer, drives the three motors through the MCCL motion library, and shows the search live. It also includes homing, a stop button that ends any running motion, and settings that lock while a search runs.

## My contribution

On the gantry, the machine itself was purchased equipment. I designed the tuning algorithm and its safeguards, deployed it on the machine, and ran the tests.

On the optical setup, another group provided the optics. I built the application: the optimizer, the spectrometer integration, the motor control, and the interface. I also ran the tests.

## Why it matters

The useful result is a tuning loop that can be trusted on real, noisy hardware. The search algorithm was the easy part. The real work was making the score repeatable and protecting the machine from settings that only fail after a while. Once that was solved, the same approach moved from a motion-control problem to an optical one with a new sensor and a new set of motors.
