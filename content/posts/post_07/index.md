---
title: Predicting Where a Satellite Will Be So an Antenna Can Follow It
subtitle: Orbit prediction and antenna pointing angles for a ground-station tracking system
date: 2026-01-27T17:04:23+08:00
weight: 110
author: Andrés Gaona
featuredImage: post_07/cover-authentic.webp
categories:
  - Control system
  - Motion control
tags:
  - Satellite tracking
  - SGP4
  - Python
  - C#
  - Orbital mechanics
facts:
  - label: Role
    value: "Built the orbit prediction, look-angle calculation and validation tools"
  - label: Team
    value: "A mechanical and control team built the antenna mount"
  - label: Duration
    value: "About two months"
  - label: Stack
    value: "Python, C#, SGP4, OpenGL"
  - label: Status
    value: "Tested on a real ground-station antenna"
  - label: Key result
    value: "Within 1° of online trackers, and 2° of commercial software on a real antenna"
  - label: Code
    value: satellite-tracker on GitHub
    url: https://github.com/andresgaona7/satellite-tracker
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

I built the software that tells a ground-station antenna where to point to follow a satellite across the sky. It predicts the satellite's position from published orbit data, then converts that position into the two angles the antenna mount needs. My predictions stayed within 1° of public satellite trackers. When the team ran it on a real antenna, its tracking stayed within 2° of commercial tracking software.

<!--more-->

## The problem in plain language

A satellite in low orbit crosses the sky in a few minutes, moving at about 7.5 km per second. To keep a radio link with it, a ground-station antenna has to turn and follow it the whole time, like a person tracking a plane with binoculars. If the antenna falls behind, the signal weakens or drops.

The antenna can't see the satellite, so it has to know in advance where the satellite will be. The project's goal was to calculate that position continuously and turn it into pointing commands for the antenna. I was responsible for that calculation. A mechanical and control team built the antenna mount and its motion control.

## How it works

Every satellite's orbit is published as a short block of numbers called a two-line element set, or TLE. A TLE is a snapshot of the orbit at one moment. To know where the satellite is now, you need a model that carries the orbit forward in time. The standard model for this is SGP4, which accounts for effects such as air drag and the slightly flattened shape of the Earth.

![Workflow from loading orbit data and the ground station through SGP4 propagation, position, look angles, validation, and hand-off to the antenna team](post_07/tracking-pipeline-portrait.svg "The first five steps are the software I built. The last step, driving the antenna, was the mechanical and control team's work, using my angles as input.")

The software takes two inputs: the satellite's TLE and the ground station's latitude, longitude, and height. In a loop, it moves the orbit forward to the current time and works out the satellite's position over the Earth. Then it calculates two look angles from the station: azimuth, the compass direction to face, and elevation, how high above the horizon to tilt. Those two angles are exactly what a two-axis antenna mount needs.

## Choosing a library I could trust

Writing SGP4 from scratch would have been slow and error-prone, so I compared the free implementations available. The Python package and the CelesTrak code had limited documentation and few recent updates. I chose the Standardized Astrodynamic Algorithm Library, the U.S. Space Force's official implementation, which is approved for public release. It's well documented, includes examples, and comes with tools to verify its accuracy.

The library is a set of compiled Windows modules, each with one job: loading orbit data, handling time formats, setting Earth constants, propagating the orbit, and converting between coordinate systems. I wrote Python wrappers that load and initialize them in the right order and expose a small interface: set the satellite, set the ground station, and ask for the position and look angles at any moment.

## The main technical challenge: getting the angles right

Space positions can be described in several coordinate systems. Some are fixed to the stars, some rotate with the Earth, and some are centered on the observer standing on the ground. A small mistake in time or in how you switch between these systems makes the answer wrong by degrees, even when the orbit itself is correct.

To catch errors like that, I built a tester that read live values for the same satellite from public tracking websites and logged them next to my own predictions, one row per moment. I used FORMOSAT-5, a Taiwanese Earth-observation satellite, as the test case.

The first comparisons showed real gaps. In one early run, my azimuth was off by more than 3°. I reworked the time handling and the look-angle calculation and repeated the comparison. One of the three websites still disagreed by a wide margin, and the problem seemed to be on its side: it appeared to be using outdated orbit data.

The other two trackers agreed with the final version closely. Over two runs of about a minute each, the largest differences were:

| Quantity | Largest difference |
| --- | --- |
| Latitude and longitude | 0.07° |
| Altitude | 0.15 km |
| Azimuth | 0.10° |
| Elevation | 0.04° |

Those runs were short snapshots of one satellite, so I summarized the result conservatively as staying within 1° of the online trackers.

## On a real antenna

I delivered the prediction software as an API the antenna team could build on. They connected it to the antenna mount's motion control and tested it on a real ground-station antenna. Compared with commercial tracking software, the system's tracking stayed within 2°.

## How I built it

I worked on the project for about two months.

**Python first.** Most of the development and all of the testing happened in Python. Alongside the comparison tester, I wrote a small 3D viewer with OpenGL that draws the Earth and the satellite's predicted position. That made it easy to see at a glance whether a prediction made sense.

{{< project-video src="post_07/orbit-viewer-recreation.mp4" poster="post_07/orbit-viewer-recreation-poster.webp" caption="Re-creation, not project footage: my 3D viewer redrawing one orbit of FORMOSAT-5, sped up about 400 times, with the camera following the satellite (green dot). It was recorded later on a Mac, where the original orbit library can't run, so an open-source SGP4 package stands in for it." >}}

**A C# version for integration.** I also built a C# version of the same interface on the library's .NET wrappers, so the interface could also be used from C# applications on Windows.

**Documentation for hand-off.** I documented each version: which library files it needs, how to run it, and how to repeat the comparisons, so another engineer could pick it up.

## My contribution

I researched the tracking problem and chose the library. I built the Python and C# prediction interfaces, the look-angle calculation, the comparison tester, and the 3D viewer. The mechanical and control team built the antenna mount and its motion control, and they ran the antenna test.

## Why it matters

Every satellite ground station depends on this kind of calculation, and a wrong angle shows up straight away as a lost signal. The project showed that a well-validated open library, wrapped behind a small, clear interface, can match commercial software closely enough to point a real antenna. It also reinforced a habit I rely on: compare against an independent source early, because some disagreements are your own bug and some are the reference's.
