# 如何查看收集日志

打开 Kibana 界面。

点击左侧菜单 -> Management (齿轮图标) -> Stack Management。

在左侧点击 Kibana 下的 Index Patterns (新版本叫 Data Views)。

点击 Create index pattern (创建索引模式)。

在名字输入框输入：mikasa-app_*（对应log_type）。

点击下一步，选择 Time field 为 @timestamp。

点击 Create index pattern。

第二步：在 Discover 中搜索日志
点击左侧菜单最上方的 Analytics -> Discover。

在左上角的下拉菜单中选择你刚刚创建的 mikasa-app_*。

现在你就可以看到绿色的条形图和下方的日志列表了！

技巧： 你可以在左侧侧边栏点击字段名旁边的 + 号（如 level, log_message），将它们添加到表格列中，这样看起来更像一个表格。

第三步：使用搜索和过滤
查错误： 在搜索栏输入 level: "ERROR"。

查特定请求： 输入 response_code: 500。
