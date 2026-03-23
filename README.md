# SolidWorks-Gear-Macro-Generator
A dark-themed web tool for generating SolidWorks VBA macros to create parametric spur gears safely and efficiently.

# SolidWorks Gear Macro Generator

A dark-themed web tool for generating **SolidWorks VBA macros** to create **parametric spur gears** safely and efficiently. It validates gear parameters in real-time, warns about potential undercutting, teeth overlap, or critical geometry issues, and outputs ready-to-run VBA code for SolidWorks.

## Features

* Input gear parameters: **Module, Teeth, Pressure Angle, Face Width**
* **Real-time warnings** for unsafe or critical gear configurations
* **Generate**, **Copy**, and **Download** SolidWorks VBA macros
* Professional, responsive **dark UI** optimized for engineers
* Fully parametric: integrates directly with SolidWorks workflows

## Usage

1. Open the HTML file in any modern browser.
2. Enter gear parameters in the sidebar.
3. Click **Generate Macro** to create the VBA code.
4. Review any warnings in the status panel.
5. Copy the macro to the  clipboard or download as `.swp`.
6. Paste the code in SolidWorks and run to generate the gear model.

## Engineering Checks

* Minimum teeth calculation to prevent **undercut**
* Module-to-teeth ratio check for **overlap risk**
* Root radius calculation to prevent **CAD cut failures**

## Tech Stack

* **HTML5 / CSS3 / JavaScript**
* Dark-themed responsive UI
* Clipboard & download support
