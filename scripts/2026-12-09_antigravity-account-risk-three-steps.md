# 用反重力怕封号？三步保住主力号（映趣无限）

- 作者：映趣无限
- 分享短链：https://v.douyin.com/0bDp2zxbBFw/
- 原视频：https://www.iesdouyin.com/share/video/7713970406046059814/?region=CN&mid=7713970408409172774&u_code=1cchm9kkc798&did=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&iid=MS4wLjABAAAANwkJuWIRFOzg5uCpDRpMj4OX-QryoDgn-yYlXQnRwQQ&with_sec_did=1&video_share_track_ver=&titleType=title&share_sign=bT_CmeJzUHJUGwlQEDvRn5KfE1ghFQ1.B54_OG.xtYs-&share_version=400000&ts=1796828757&from_aid=1128&from_ssr=1
- 分类：AI 工具 / 账号风控 / Antigravity / Claude Code / Codex / Google 账号安全
- 风格标签：封号自查、只读体检、第三方授权清理、大小号隔离、Google Takeout 备份、OAuth、本地反代、凭据管理
- 关联话题：#Antigravity #AI编程 #反重力 #谷歌 #gemini
- 解析日期：2026-12-09
- 发布时间：2026-11-30 22:25:09（Asia/Shanghai）

## 视频简介

视频围绕 Antigravity（反重力）、Claude Code、Codex 等 AI 编程工具的账号风控展开。视频称，海外开发者曾出现整个 Google 账号被封的案例；封号可能只限制 AI 工具权限，也可能影响邮箱、网盘、相册以及使用 Google 登录的其他网站。

视频给出三步排雷方法：只读体检、清理云端授权并隔离大小号、使用 Google Takeout 定时备份。

## 三步排雷

### 1. 只读体检

用一段只读提示词让 AI 编程助手检查本机残留配置和后台服务，不修改文件、不打印密钥。检查范围包括：

#### 只读防封体检提示词

> 【只读防封体检】请帮我检查这台电脑。全程只读：不修改、不删除任何文件，不结束任何进程；不打印任何密钥、令牌或完整地址，变量只报名字，地址只说是不是官方的。
>
> 请扫这四块：
> 1. 环境变量：名字里带 BASE_URL、API_BASE、PROXY 的，有没有指向非官方中转。
> 2. 配置文件：Claude Code 的 settings、Codex 的 config，以及 Gemini、OpenCode、OpenClaw 的配置目录，有没有挂本地反代或第三方 OAuth 桥接。
> 3. 后台端口：本机正在监听的端口里，有没有疑似反代、中转的进程。
> 4. 开机自启：启动项里有没有相关的反代、切号工具。
>
> 最后用表格汇总：红色＝建议清理，黄色＝需要我确认，绿色＝正常。每条清理建议先给出备份方法，等我确认后再动手。

- 终端环境变量中是否残留非官方 BASE URL 或中转配置；
- Codex、Gemini、OpenCode、OpenClaw 等相关目录的配置文件；
- 是否存在本地反代、第三方 OAuth 桥接后台；
- 是否还有废弃反代端口和未关闭的开机自启项。

体检结果以红黄绿清单呈现，先备份，再按确认结果清理。

### 2. 清理授权，隔离主力号与 AI 小号

- 打开 Google 账号的「安全性」页面，进入第三方应用和服务关联列表；
- 删除不认识或长期不用的第三方工具授权；
- 清理 Mac 钥匙串访问或 Windows 凭据管理器中残留的 Gemini、Antigravity 旧凭据；
- 主力号与 AI 小号使用独立浏览器资料页；
- 第三方工具使用官方 API Key，避免把主力号直接接入第三方 Agent。

### 3. Google Takeout 定时备份

- Google 相册单独建立导出任务，每 2 个月增量导出一次，持续一年；
- Gmail 和云端硬盘分别另建任务，不要把所有数据混在一次导出里；
- Takeout 导出链接有 7 天有效期，收到提醒后需及时下载到本地硬盘或其他网盘。

## 视频提到的风险操作

- 将反重力 OAuth 授权直接接到 Claude Code、OpenClaw 等第三方 Agent；
- 使用 T3 Code 一类第三方套壳工具；
- 通过逆向工具将会员额度转为 API；
- 多账号自动轮换、绕开使用限制；
- 自带切号、反代功能的魔改版工具。

视频认为，普通汉化插件只要底层没有触碰上述红线，风险相对较低。

## 资料边界

- 视频中的封号案例、风险判断和恢复情况来自视频文案与画面说明；具体 Google 账号政策、风控规则和申诉流程以 Google 官方页面为准。
- 只读防封体检提示词已按用户提供文本入库；实际执行时仍需先确认检查范围、备份方式和清理边界。
- 互动数据：点赞 298、评论 7、收藏 286、转发 41。
