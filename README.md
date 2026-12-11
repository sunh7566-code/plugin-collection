# Plugin of PyMOL by Hao

## PyMOL Auto Chain Groups

Automatically groups chains when you open a new multichain PDB or mmCIF file with **File → Open** or download a multichain structure with PyMOL's standard `fetch` command. Expand the group in the object panel to show or hide individual chains. The chains keep their original coordinates, and the complete source object is retained and hidden.

### Installation

1. [Download auto_chain_groups.py](https://raw.githubusercontent.com/sunh7566-code/plugin-collection/main/plugins/pymol-auto-chain-groups/auto_chain_groups.py). If the browser displays the source, save it as `auto_chain_groups.py`.
2. In PyMOL, open **Plugin → Plugin Manager**.

   ![PyMOL Plugin menu with Plugin Manager highlighted](plugins/pymol-auto-chain-groups/images/pymol-plugin-manager-menu.png)

3. Open **Install New Plugin**, click **Choose file…**, and select the downloaded Python file.

   ![Install New Plugin tab with the Choose file button](plugins/pymol-auto-chain-groups/images/pymol-install-new-plugin.png)

4. Restart PyMOL.

To try it, open a multichain PDB or mmCIF file, or enter `fetch 4hsa` at the PyMOL prompt. In the object panel, expand the group whose name ends in `_chains`.

Tested on **PyMOL 3.2 (Qt) for Windows**. Other versions and operating systems have not been verified.

### Example after installation

After opening a multichain structure, expand the group ending in `_chains` in the object panel. In this example, chains A, B, and C appear as individually toggleable objects.

![PyMOL showing an expanded chain group with chains A, B, and C](plugins/pymol-auto-chain-groups/images/pymol-chain-groups-example.png)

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

---

## 中文版

**Hao 的 PyMOL 插件**

### PyMOL 自动按链分组

通过 **File → Open** 打开新的多链 PDB 或 mmCIF 文件，或者用 PyMOL 自带的 `fetch` 下载多链结构时，插件会自动把各条链放进一个可折叠的组。展开右侧对象面板里的组，就可以单独显示或隐藏每条链。各条链保留原始坐标，完整的原对象会保留并隐藏。

### 安装

1. [下载 auto_chain_groups.py](https://raw.githubusercontent.com/sunh7566-code/plugin-collection/main/plugins/pymol-auto-chain-groups/auto_chain_groups.py)。如果浏览器直接显示源码，请将其另存为 `auto_chain_groups.py`。
2. 在 PyMOL 中打开 **Plugin → Plugin Manager**。

   ![PyMOL 的 Plugin 菜单中高亮显示 Plugin Manager](plugins/pymol-auto-chain-groups/images/pymol-plugin-manager-menu.png)

3. 切换到 **Install New Plugin**，点击 **Choose file…**，选中下载的 Python 文件。

   ![Install New Plugin 页面上的 Choose file 按钮](plugins/pymol-auto-chain-groups/images/pymol-install-new-plugin.png)

4. 重启 PyMOL。

打开一个多链文件，或在 PyMOL 命令栏输入 `fetch 4hsa`。在右侧对象面板展开名称以 `_chains` 结尾的组。

已在 **Windows 上的 PyMOL 3.2（Qt）** 验证。其他版本和操作系统尚未验证。

### 安装后效果

展开右侧的链组后，可以分别显示或隐藏 A、B、C 链。

![PyMOL 中展开的链组，包含 A、B、C 三条链](plugins/pymol-auto-chain-groups/images/pymol-chain-groups-example.png)

### 停用或重新启用

1. 打开 **Plugin → Plugin Manager → Installed Plugins**。
2. 找到 `auto_chain_groups`，取消勾选 **Load on startup**。
3. 重启 PyMOL。要重新启用，勾选同一选项并再次重启。

### 卸载

1. 打开 **Plugin → Plugin Manager → Installed Plugins**。
2. 找到 `auto_chain_groups`，点击 **Uninstall** 并确认。
3. 重启 PyMOL。

如果你是手动复制安装，或者插件管理器无法移除该副本，请退出 PyMOL，再从当初放置插件的启动目录中删除 `auto_chain_groups.py`。如果装过多份，请检查用过的各个启动目录。重新打开 PyMOL 后，可载入一个多链文件确认自动分组已关闭。

停用或卸载后，已保存到 `.pse` 会话里的分组仍会保留。

### 许可证

[MIT](LICENSE)
