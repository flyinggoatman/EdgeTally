# EdgeTally Addon for Blender

## Overview

EdgeTally is a Blender addon designed for version 4.0.0. It adds functionality to the right-click context menu in Edit Mode, allowing users to quickly count the number of selected vertices, edges, and faces in their mesh.

## Installation

### Requirements

- Blender 4.0.0 or later.

### Steps

1. Download the `edgetally.zi[` file.
2. Open Blender and navigate to `Edit` > `Preferences` > `Add-ons`.
3. Click `Install...`, then select the downloaded `edgetally.zip `file.
4. Enable the addon by checking the box next to "EdgeTally".

## Usage

1. Enter Edit Mode in Blender.
2. Make a selection of vertices, edges, or faces.
3. Right-click to open the context menu.
4. Click "Count Selected Elements" to display the count of selected vertices, edges, and faces.

## Features

- Quick and easy access to count selected mesh elements.
- Integrated into Blender's native right-click context menu in Edit Mode.
- Works seamlessly with Blender's existing UI and workflows.

## Contributing

Feedback and contributions to the project are welcome. Please feel free to fork the repository, make changes, and submit pull requests.

## License

EdgeTally is licensed under the GNU General Public License v3.0. See the LICENSE file for more details.

## Blender Extension package (Blender 4.2 and newer)

For Blender 4.2 or newer, use the `edge_tally-1.1.1.zip` extension package.
Open **Edit → Preferences → Get Extensions**, open the top-right menu and choose
**Install from Disk**. Select the ZIP without extracting it. Enable EdgeTally in
**Preferences → Add-ons** if it is not already enabled.

In mesh Edit Mode, right-click and choose **Count Selected Elements** as before.
Disable the legacy EdgeTally add-on before enabling the extension so only one
copy of the operator is registered. The original `EdgeTally.zip` remains
available for Blender 4.0–4.1.

Build from the repository root with Blender 4.2 or newer:

```sh
mkdir -p dist
blender --command extension build --source-dir extension --output-dir dist
blender --command extension validate dist/edge_tally-1.1.1.zip
```

### See what an edit cost

In Edit Mode, right-click and choose **Pin Mesh Count**, make a change, then
right-click and choose **Compare with Pinned Count**. The result shows the
triangle count before and after, plus changes in vertices, edges and faces.
It measures the entire active editable mesh, not the current selection or
the result of unapplied modifiers. The pin lasts until you replace it, open
another file or restart Blender. **Count Selected Elements** still works as
before.
