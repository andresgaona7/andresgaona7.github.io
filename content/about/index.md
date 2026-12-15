+++
date = '2026-04-20T18:03:39+08:00'
lastmod = '2026-12-15T12:00:00+08:00'
draft = false
title = 'About me'
description = 'Andrés Gaona, robotics R&D engineer and project leader at ITRI: real-time EtherCAT motion control, legged robots and reinforcement learning, ROS 2 and MoveIt 2, and vision-guided manipulation.'
+++

<div class="about-page">

  <section class="about-intro" aria-label="Introduction">
    <figure class="about-photo">
      <img src="aboutme.webp" alt="Portrait of Andrés Gaona">
    </figure>
    <h1>I'm Andrés Gaona, a robotics engineer.</h1>
    <p>For the past eight years I've worked at the Industrial Technology Research Institute (ITRI), writing the software that makes robots move: the code that talks to motor drives on a fixed beat, the layers that plan motion on top of it, and lately the policies that let a robot learn to walk. Today I lead a team of four engineers working on legged and mobile robots.</p>
    <p class="about-links">
      <a class="about-link-button" href="/andres-gaona-cv.pdf">
        <span class="social-logo social-logo-document" aria-hidden="true"></span>
        <span>CV (PDF)</span>
      </a>
      <a class="about-link-button" href="mailto:adgaona7@gmail.com">
        <span class="social-logo social-logo-mail" aria-hidden="true"></span>
        <span>Email</span>
      </a>
      <a class="about-link-button" href="https://www.linkedin.com/in/andresgaona7" rel="noopener noreferrer me" target="_blank">
        <span class="social-logo social-logo-linkedin" aria-hidden="true"></span>
        <span>LinkedIn</span>
      </a>
      <a class="about-link-button" href="https://github.com/andresgaona7" rel="noopener noreferrer me" target="_blank">
        <span class="social-logo social-logo-github" aria-hidden="true"></span>
        <span>GitHub</span>
      </a>
    </p>
  </section>

  <section class="about-block" aria-labelledby="about-story">
    <h2 id="about-story">How I got here</h2>
    <p>I studied mechatronics in Ecuador, where research robots were expensive and hard to get. So for our bachelor's project, a classmate and I built one ourselves: a small indoor robot with stepper motors, a ring of sonar sensors, three Arduino boards and ROS on a laptop. Watching its odometry drift about half a metre around a taped square taught me early how much a real robot disagrees with its model. (<a href="/posts/post_08/">That robot, and a later industrial one</a>.)</p>
    <p>I then moved abroad for a master's at National Taipei University of Technology. My thesis combined a small neural network with a particle swarm to find where a gripper should grab an object it had never seen. On a real Stäubli arm it picked up 30 everyday objects in 94% of trials, partly because it was allowed to say "no safe grasp" instead of guessing. (<a href="/posts/post_05/">The grasping research</a>.)</p>
    <p>I joined ITRI in 2018, in the Mechatronics Control Department. My first project turned 3D camera scans into robot paths, and integrating its motion-control board was my introduction to hard real-time systems. Most of the next six years went into EtherCAT motion control: supporting drives from many vendors, helping maintain the department's MCCL motion library, and building applications on top of it, such as a G-code interpreter and the controller for a Stewart platform. Along the way I built the vision and picking software for a sorting robot that went from our lab into a recycling plant, where real, messy waste brought its accuracy from 97% down to about 83%. That gap taught me more than the lab numbers did.</p>
    <p>In 2024 I moved to the Mobile Robotics Department as a project leader. I led the control software for an in-house quadruped, whose walking controllers (MPC and whole-body control) were built by teammates on top of my real-time motor layer. That work grew into a panda robot: first a costume on a robot dog, then a custom four-legged body with its own ROS 2 software, arms that plan grasps with MoveIt 2, and a walking policy trained with reinforcement learning.</p>
  </section>

  <section class="about-block" aria-labelledby="about-now">
    <h2 id="about-now">What I'm working on now</h2>
    <p>The panda's reinforcement-learning walk runs in simulation, at 5 to 22 cm/s, turning and stopping on command, through the same ROS 2 software the hardware uses. All 20 motors and the IMU have passed bench tests. The next step is the one I'm most looking forward to: letting it take its first steps on a real floor. (<a href="/posts/post_15/">The reinforcement learning post</a>.)</p>
  </section>

  <section class="about-block" aria-labelledby="about-work">
    <h2 id="about-work">Selected work</h2>
    <ul class="about-work">
      <li>
        <span class="about-work-tag">Motion control</span>
        <a href="/posts/post_11/">One motion API for EtherCAT drives from many vendors</a>
        <p>Network configuration from vendor device files, PP and CSP drive modes in C++, and customer device bring-up.</p>
      </li>
      <li>
        <span class="about-work-tag">Legged robots</span>
        <a href="/posts/post_09/">Teaching an in-house quadruped robot to walk</a>
        <p>Motor communication over EtherCAT, RS485 and LCM, a PREEMPT-RT control loop, and the stand, walk and trot state machine.</p>
      </li>
      <li>
        <span class="about-work-tag">Robot learning</span>
        <a href="/posts/post_15/">Teaching the panda robot to walk with reinforcement learning</a>
        <p>A policy trained in MuJoCo to imitate animal motion, robust to a 1.7 kg costume, and running through ROS 2 in Gazebo.</p>
      </li>
      <li>
        <span class="about-work-tag">Motion planning</span>
        <a href="/posts/post_12/">Teaching a panda robot to pick up bamboo with MoveIt 2</a>
        <p>A staged MoveIt Task Constructor pick-and-place, upper-body collision checking, and a map of where the whole task succeeds.</p>
      </li>
      <li>
        <span class="about-work-tag">Legged robots</span>
        <a href="/posts/post_10/">Building a panda robot that grips, climbs, and walks</a>
        <p>A ROS 2 workspace with supervised startup, and a balance-aware gait that cut the walking cycle from 25 s to 8.3 s.</p>
      </li>
      <li>
        <span class="about-work-tag">Vision</span>
        <a href="/posts/post_06/">A robot that sorts plastic waste on a moving conveyor</a>
        <p>YOLO on the GPU, conveyor tracking and fast picking for a delta robot, taken from the lab into production.</p>
      </li>
      <li>
        <span class="about-work-tag">CNC software</span>
        <a href="/posts/post_13/">Turning G-code into motion on an EtherCAT controller</a>
        <p>An interpreter with tool radius compensation, a 3D toolpath preview and an operator screen, built on my own over nine months.</p>
      </li>
    </ul>
    <p><a href="/posts/">All fifteen projects →</a></p>
  </section>

  <section class="about-block" aria-labelledby="about-approach">
    <h2 id="about-approach">What I've learned to care about</h2>
    <ul class="about-notes">
      <li>Try it in simulation first. Gazebo, MuJoCo or Isaac Sim is a much cheaper place for a bad parameter to crash a robot.</li>
      <li>Check my output against something I didn't write, like a commercial tool's configuration file or a public satellite tracker. Sometimes the bug is mine, and sometimes it's the reference's.</li>
      <li>Let the system say when it isn't sure. A confidence check turned 82% grasp success into 94%, and a trajectory executor that reports a timeout is safer than one that carries on.</li>
      <li>Be honest about results, especially when the real world is harder than the lab.</li>
    </ul>
  </section>

  <section class="about-block" aria-labelledby="about-experience">
    <h2 id="about-experience">Experience</h2>
    <dl class="about-rows">
      <dt>2024 – now</dt>
      <dd>
        <strong>Project Leader / R&amp;D Engineer</strong>, Mobile Robotics Department, ITRI
        <span>Lead a team of four engineers on legged and mobile robots: quadruped control software, the panda robot's ROS 2 stack, MoveIt 2 grasping, reinforcement-learning locomotion, and motion software for an industrial AMR.</span>
      </dd>
      <dt>2018 – 2024</dt>
      <dd>
        <strong>Development &amp; Research Engineer</strong>, Mechatronics Control Department, ITRI
        <span>EtherCAT motion control and its applications, maintenance of the MCCL motion library, a vision-guided waste sorter, SCARA calibration, auto-tuning, point-cloud path generation and VR robot teaching. Supported customers during device bring-up and mentored junior engineers.</span>
      </dd>
      <dt>2015 – 2016</dt>
      <dd>
        <strong>Research Associate</strong>, Mechanical and Mechatronics Engineering, University of the Armed Forces ESPE, Ecuador
        <span>Robotics research, experimental setups and publications, and tutoring in control systems.</span>
      </dd>
    </dl>
  </section>

  <section class="about-block" aria-labelledby="about-education">
    <h2 id="about-education">Education</h2>
    <dl class="about-rows">
      <dt>2016 – 2018</dt>
      <dd>
        <strong>M.S. in Mechanical and Automation Systems</strong>, National Taipei University of Technology
        <span>Thesis on CNN and particle swarm grasp estimation. Master Thesis Excellence Award (2019), Best Student Award (2016), Excellence Scholarship (2016–2017).</span>
      </dd>
      <dt>2009 – 2015</dt>
      <dd>
        <strong>Mechatronics Engineering</strong>, University of the Armed Forces ESPE, Ecuador
        <span>Thesis on mobile robotics for simultaneous localization and mapping. High-Performance Athlete Scholarship throughout.</span>
      </dd>
    </dl>
  </section>

  <section class="about-block" aria-labelledby="about-tools">
    <h2 id="about-tools">Tools I use</h2>
    <dl class="about-rows about-rows-compact">
      <dt>Languages</dt>
      <dd>C++, Python, C#, C, MATLAB / Simulink</dd>
      <dt>Robot software</dt>
      <dd>ROS and ROS 2, MoveIt 2 and the MoveIt Task Constructor, Gazebo, MuJoCo, NVIDIA Isaac Sim and Isaac Lab, RViz</dd>
      <dt>Real-time control</dt>
      <dd>EtherCAT and CiA 402 (PP, CSP), PREEMPT-RT Linux, RTX64, CAN, RS485, Modbus TCP, G-code</dd>
      <dt>Perception and learning</dt>
      <dd>Reinforcement learning, OpenCV, YOLO, PCL, Intel RealSense, CNNs, particle swarm optimization, camera calibration</dd>
      <dt>Everyday</dt>
      <dd>Linux, Git, Docker, Unity, WPF</dd>
      <dt>Spoken</dt>
      <dd>Spanish (native), English (C1), Mandarin (B1)</dd>
    </dl>
  </section>

</div>
