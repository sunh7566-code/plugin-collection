# Plugin Collection

A collection of small plugins for scientific software.

## PyMOL Auto Chain Groups

Automatically groups chains when you open a new multichain PDB or mmCIF file with **File → Open** or download a multichain structure with PyMOL's standard `fetch` command. Expand the group in the object panel to show or hide individual chains. The chains keep their original coordinates, and the complete source object is retained and hidden.

### Installation

1. [Download auto_chain_groups.py](https://raw.githubusercontent.com/sunh7566-code/plugin-collection/main/plugins/pymol-auto-chain-groups/auto_chain_groups.py). If the browser displays the source, save it as `auto_chain_groups.py`.
2. In PyMOL, open **Plugin → Plugin Manager**.

   ![PyMOL Plugin menu with Plugin Manager highlighted](pymol-plugin-manager-menu.png)

3. Open **Install New Plugin**, click **Choose file…**, and select the downloaded Python file.

   ![Install New Plugin tab with the Choose file button](pymol-install-new-plugin.png)

4. Restart PyMOL.

To try it, open a multichain PDB or mmCIF file, or enter `fetch 4hsa` at the PyMOL prompt. In the object panel, expand the group whose name ends in `_chains`.

Tested on **PyMOL 3.2 (Qt) for Windows**. Other versions and operating systems have not been verified.

### Example after installation

After opening a multichain structure, expand the group ending in `_chains` in the object panel. In this example, chains A, B, and C appear as individually toggleable objects.

![PyMOL showing an expanded chain group with chains A, B, and C](pymol-chain-groups-example.png)

### Disable or re-enable the plugin

1. Open **Plugin → Plugin Manager → Installed Plugins**.
2. Find `auto_chain_groups` and clear **Load on startup**.
3. Restart PyMOL to turn off automatic grouping. Groups already saved in a PyMOL session remain part of that session.

To re-enable automatic grouping, select **Load on startup** for the same plugin and restart PyMOL.

### Uninstall

1. Open **Plugin → Plugin Manager → Installed Plugins**.
2. Find `auto_chain_groups`, click **Uninstall**, and confirm.
3. Restart PyMOL to remove the plugin's effects from the running application.

If you installed the plugin by copying the file into a PyMOL startup directory, or if Plugin Manager cannot remove that copy, close PyMOL and delete `auto_chain_groups.py` from the startup directory where you placed it. If you installed multiple copies, check each startup directory you used. Reopen PyMOL to verify that automatic grouping is gone.

Groups already saved in `.pse` sessions remain in those sessions after uninstalling.

## License

[MIT](LICENSE)
