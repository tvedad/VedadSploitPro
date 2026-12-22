"""
VEDAD Toolkit - Android Security & ADB Automation

Based on PhoneSploit Pro (original by Azeem Idrisi, github.com/AzeemIdrisi)
Modified and rebranded by Team Vedad.

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
"""

version = "v3.0"

instruction = """
This attack will launch Metasploit-Framework    (msfconsole)

Use 'Ctrl + C' to stop at any point

1. Wait until you see:

    [green]meterpreter >      [/green]

2. Then use 'help' command to see all meterpreter commands:

    [green]meterpreter > [yellow]help       [/yellow][/green]

3. To exit meterpreter enter 'exit' or To exit Metasploit enter 'exit -y':

    [green]meterpreter > [yellow]exit       [/yellow][/green]

    [green]msf6 > [yellow]exit -y       [/yellow][/green]

[bold red]\\[VEDAD Toolkit][/bold red]   Press 'Enter' to continue attack / '0' to Go Back to Main Menu
    """

VEDAD_ART = r"""
██╗   ██╗███████╗██████╗  █████╗ ██████╗ 
██║   ██║██╔════╝██╔══██╗██╔══██╗██╔══██╗
██║   ██║█████╗  ██║  ██║███████║██║  ██║
╚██╗ ██╔╝██╔══╝  ██║  ██║██╔══██║██║  ██║
 ╚████╔╝ ███████╗██████╔╝██║  ██║██████╔╝
  ╚═══╝  ╚══════╝╚═════╝ ╚═╝  ╚═╝╚═════╝ 
"""

banner_vedad = """
[bold red]{art}[/bold red]

        [bold red]{version}[/bold red]            [bold white]By Team Vedad[/bold white]
""".format(art=VEDAD_ART, version=version)

banner_list = [banner_vedad]

instructions_banner = """[bold cyan]
        ██╗   ██╗███████╗██████╗  █████╗ ██████╗
        ██║   ██║██╔════╝██╔══██╗██╔══██╗██╔══██╗
        ██║   ██║█████╗  ██║  ██║███████║██║  ██║
        ╚██╗ ██╔╝██╔══╝  ██║  ██║██╔══██║██║  ██║
         ╚████╔╝ ███████╗██████╔╝██║  ██║██████╔╝
          ╚═══╝  ╚══════╝╚═════╝ ╚═╝  ╚═╝╚═════╝
[/bold cyan]"""

hacking_banner = """[bold green]
    █░█ ▄▀█ █▀▀ █▄▀ █ █▄░█ █▀▀ ░ ░ ░
    █▀█ █▀█ █▄▄ █░█ █ █░▀█ █▄█ ▄ ▄ ▄
[/bold green]"""