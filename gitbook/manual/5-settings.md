# 5. Settings

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../.gitbook/assets/icons/CM_Session_settings.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Session_settings</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Session_settings.py"><code>CM_Session_settings.py</code></a></p> |

Under Settings, the global parameters of COMPAS Masonry and the display options can be changed. Choose a section, then edit it in a `Dialog` or on the `CommandLine`.

## Categories

### General

| Setting | Title | Default | Meaning |
| --- | --- | --- | --- |
| `autoupdate` | Auto Update | True | reserved; no command uses it in this version |
| `autosave` | Auto Save | False | reserved; no command uses it in this version |
| `dialog_input` | Use Dialogs For Command Input | False | ask for parameters in a dialog instead of on the command line |

`dialog_input` decides how every other command asks for its parameters: command line options (default) or a dialog with the same fields.

### Block model

| Setting | Title | Default | Meaning |
| --- | --- | --- | --- |
| `show_blocks` | Show Blocks | True | draw the blocks that are not supports |
| `show_supports` | Show Supports | True | draw the supports |
| `show_contacts` | Show Contacts | False | draw the contact faces |
| `show_interactions` | Show Interactions | False | draw a line between blocks in contact |
| `show_resultants` | Show Contact Resultants | True | the total force at each contact |
| `show_contactpoints` | Show Contact Points | True | the point where each resultant crosses its face |
| `show_reactions` | Show Reactions | True | the total force of each support on the structure |
| `show_normalforces` | Show Normal Forces | False | the part of the resultant perpendicular to the joint |
| `show_frictionforces` | Show Friction Forces | False | the part of the resultant along the joint |
| `show_horizontalforces` | Show Horizontal Forces | False | the horizontal part of the resultant (thrust) |
| `show_verticalforces` | Show Vertical Forces | False | the vertical part of the resultant (weight) |
| `show_selfweight` | Show Selfweight | False | the weight of each block |
| `show_cornerforces` | Show Corner Forces | False | the forces at the corners of each contact; compression and tension in different colours |
| `pickmode_face` | Display Mode While Picking Faces | Shaded | Rhino display mode while you pick faces; empty = unchanged |
| `pickmode_vertex` | Display Mode While Picking Vertices | Wireframe | Rhino display mode while you pick vertices; empty = unchanged |
| `results_display_mode` | Display Mode When Showing Results | Wireframe | Rhino display mode set by `CM_Results_show`; empty = unchanged |
| `scale_selfweight` | Scale Selfweight (relative) | 1.0 | size of the self-weight arrows relative to the other forces |
| `scale_gravity` | Scale Gravity (m per m/s2) | 0.1 | length of the gravity arrow |
| `scale_displacement_arrows` | Scale Displacement Arrows (relative) | 1.0 | size of the arrows of prescribed displacements |
| `scale_displacement` | Scale Result Displacements | 1.0 | exaggeration of the displaced blocks; 1 = true size |
| `scale_forces` | Scale Result Forces (relative) | 0.4 | size of all force arrows, see below |
| `contact_tolerance` | Contact Tolerance | 1e-3 | default tolerance of `CM_Model_contacts`, in m |
| `contact_minimum_area` | Contact Minimum Area | 1e-2 | default minimum area of `CM_Model_contacts`, in m² |

<figure><img src="../.gitbook/assets/examples_arch_2_input2.png" alt=""><figcaption><p>The BlockModel section of the settings dialog (macOS)</p></figcaption></figure>

`show_contactpoints` draws the point where each contact resultant crosses its face, on the layer `Forces::ContactPoints`; support contacts are red. Its User Text holds `eccentricity_ratio` (e/e_max).

`scale_forces` sets one scale for every force arrow: result forces, reactions, self-weight and the point loads of the problem. At 1.0 the weight of the heaviest block is drawn half as long as the largest block; the default 0.4 keeps the largest reaction of the example structures at about a quarter of their span. Lower it if the arrows cover the model.

Settings are kept in the session folder and are read back when Rhino starts again.

{% hint style="info" %}
**Under the hood** — settings are a pydantic model stored in the session ([compas_session](https://blockresearchgroup.github.io/compas_session/latest/api/generated/compas_session.session.Session.html)).
{% endhint %}
