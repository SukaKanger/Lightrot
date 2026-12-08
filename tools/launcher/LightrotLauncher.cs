using System;
using System.Diagnostics;
using System.IO;
using System.Text;
using System.Threading;
using System.Windows.Forms;

// LIGHTROT 最终启动器
// ---------------------------------------------------------------------------
// 旧版启动器拉起的是 Ren'Py 自带外壳 LIGHTROT.exe。该外壳在本机/部分 N 卡机器上
// 于初始化阶段偶发 0xC0000005（日志尚未生成），实测约 3/10；同一包内用 pythonw.exe
// + LIGHTROT.py 启动 10/10 正常。因此最终版改为：
//   1) 优先 lib\py3-windows-x86_64\pythonw.exe LIGHTROT.py（无控制台）；
//   2) 找不到 pythonw 时退回 python.exe；
//   3) 两者都缺时才退回 LIGHTROT_renpy.exe（旧 Ren'Py 外壳，仅作兜底）。
// 正常退出、玩家主动关闭不重试；仅启动 30 秒内 0xC0000005 才重试，最多 3 次。
// 命令行参数原样透传，--savedir 等诊断参数仍可用。
// ---------------------------------------------------------------------------
internal static class LightrotLauncher
{
    private const int CrashAccessViolation = unchecked((int)0xC0000005);
    private const int MaxAttempts = 3;
    private const int StartupWindowMs = 30000;

    [STAThread]
    private static int Main(string[] args)
    {
        string dir = AppDomain.CurrentDomain.BaseDirectory;
        string pythonw = Path.Combine(dir, @"lib\py3-windows-x86_64\pythonw.exe");
        string python = Path.Combine(dir, @"lib\py3-windows-x86_64\python.exe");
        string script = Path.Combine(dir, "LIGHTROT.py");
        string renpyShim = Path.Combine(dir, "LIGHTROT_renpy.exe");

        string exe;
        string arguments;

        if (File.Exists(pythonw) && File.Exists(script))
        {
            exe = pythonw;
            arguments = JoinArguments(script, args);
        }
        else if (File.Exists(python) && File.Exists(script))
        {
            exe = python;
            arguments = JoinArguments(script, args);
        }
        else if (File.Exists(renpyShim))
        {
            exe = renpyShim;
            arguments = JoinArguments(null, args);
        }
        else
        {
            MessageBox.Show(
                "找不到游戏启动组件（LIGHTROT.py / lib\\py3-windows-x86_64\\pythonw.exe）。\n" +
                "请确认压缩包已完整解压，且启动器与游戏文件在同一目录。",
                "LIGHTROT", MessageBoxButtons.OK, MessageBoxIcon.Error);
            return 2;
        }

        for (int attempt = 1; attempt <= MaxAttempts; attempt++)
        {
            ProcessStartInfo psi = new ProcessStartInfo(exe, arguments)
            {
                WorkingDirectory = dir,
                UseShellExecute = false,
                CreateNoWindow = true
            };

            DateTime started = DateTime.UtcNow;
            int exitCode;
            try
            {
                using (Process p = Process.Start(psi))
                {
                    p.WaitForExit();
                    exitCode = p.ExitCode;
                }
            }
            catch (Exception ex)
            {
                MessageBox.Show("无法启动游戏：\n" + ex.Message,
                    "LIGHTROT", MessageBoxButtons.OK, MessageBoxIcon.Error);
                return 3;
            }

            double ranSeconds = (DateTime.UtcNow - started).TotalSeconds;

            // 正常退出，或已经进入游戏很久之后才崩溃：不再重试。
            if (exitCode != CrashAccessViolation || ranSeconds > StartupWindowMs / 1000.0)
            {
                return exitCode;
            }

            if (attempt < MaxAttempts)
            {
                Thread.Sleep(800);
            }
        }

        MessageBox.Show(
            "游戏连续多次启动失败（0xC0000005）。\n" +
            "请先关闭杀毒软件/网盘同步后重试，或重启电脑。",
            "LIGHTROT", MessageBoxButtons.OK, MessageBoxIcon.Error);
        return 1;
    }

    // 生成 Windows 命令行：脚本路径与每个参数独立加引号，避免空格路径被拆开。
    private static string JoinArguments(string first, string[] rest)
    {
        StringBuilder sb = new StringBuilder();
        if (first != null)
        {
            sb.Append(Quote(first));
        }

        if (rest != null)
        {
            foreach (string a in rest)
            {
                if (sb.Length > 0)
                {
                    sb.Append(' ');
                }
                sb.Append(Quote(a));
            }
        }

        return sb.ToString();
    }

    private static string Quote(string s)
    {
        if (string.IsNullOrEmpty(s))
        {
            return "\"\"";
        }

        bool need = false;
        foreach (char c in s)
        {
            if (c == ' ' || c == '\t' || c == '"')
            {
                need = true;
                break;
            }
        }

        if (!need)
        {
            return s;
        }

        return "\"" + s.Replace("\"", "\\\"") + "\"";
    }
}
