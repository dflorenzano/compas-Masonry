# 5. Settings

|  |  |  |
| :-: | --- | --- |
| <p align="center"><img src="../.gitbook/assets/icons/CM_Session_settings.svg" alt="" data-size="original"></p> | <p><strong>Rhino command name</strong></p><p><code>CM_Session_settings</code></p> | <p><strong>source file</strong></p><p><a href="https://github.com/BlockResearchGroup/compas-Masonry/blob/main/commands/CM_Session_settings.py"><code>CM_Session_settings.py</code></a></p> |

Under Settings, the global parameters of COMPAS Masonry and the display options can be changed. Choose a section, then edit it in a `Dialog` or on the `CommandLine`.

## Categories

### General

| Setting | Title | Default |
| --- | --- | --- |
| `autoupdate` | Auto Update | True |
| `autosave` | Auto Save | False |
| `dialog_input` | Use Dialogs For Command Input | False |

`dialog_input` decides how every other command asks for its parameters: command line options (default) or a dialog with the same fields.

### Block model

| Setting | Title | Default |
| --- | --- | --- |
| `show_blocks` | Show Blocks | True |
| `show_supports` | Show Supports | True |
| `show_contacts` | Show Contacts | False |
| `show_interactions` | Show Interactions | False |
| `show_resultants` | Show Contact Resultants | True |
| `show_contactpoints` | Show Contact Points | True |
| `show_reactions` | Show Reactions | True |
| `show_normalforces` | Show Normal Forces | False |
| `show_frictionforces` | Show Friction Forces | False |
| `show_horizontalforces` | Show Horizontal Forces | False |
| `show_verticalforces` | Show Vertical Forces | False |
| `show_selfweight` | Show Selfweight | False |
| `show_cornerforces` | Show Corner Forces | False |
| `pickmode_face` | Display Mode While Picking Faces | Shaded |
| `pickmode_vertex` | Display Mode While Picking Vertices | Wireframe |
| `results_display_mode` | Display Mode When Showing Results | Wireframe |
| `scale_selfweight` | Scale Selfweight (relative) | 1.0 |
| `scale_gravity` | Scale Gravity (m per m/s2) | 0.1 |
| `scale_displacement_arrows` | Scale Displacement Arrows (relative) | 1.0 |
| `scale_displacement` | Scale Result Displacements | 1.0 |
| `scale_forces` | Scale Result Forces (relative) | 0.4 |
| `contact_tolerance` | Contact Tolerance | 1e-3 |
| `contact_minimum_area` | Contact Minimum Area | 1e-2 |

{% hint style="warning" %}
**To do:** one-line meaning per setting (the code comments in `src/compas_masonry/settings.py` explain most of them).
{% endhint %}

`show_contactpoints` draws the point where each contact resultant crosses its face, on the layer `Forces::ContactPoints`; support contacts are red. Its User Text holds `eccentricity_ratio` (e/e_max).

`scale_forces` sets one scale for every force arrow: result forces, reactions, self-weight and the point loads of the problem. At 1.0 the weight of the heaviest block is drawn half as long as the largest block; the default 0.4 keeps the largest reaction of the example structures at about a quarter of their span. Lower it if the arrows cover the model.

Settings are kept in the session folder and are read back when Rhino starts again.

{% hint style="info" %}
**Under the hood** — settings are a pydantic model stored in the session ([compas_session](https://blockresearchgroup.github.io/compas_session/latest/api/generated/compas_session.session.Session.html)).
{% endhint %}
