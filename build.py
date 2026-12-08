"""Builds the guide pages in docs/ from the bodies below, so they share one head, bar and footer, and refuses any
dash used as punctuation. python3 build.py"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).parent / 'docs'
PLAY = 'https://play.google.com/store/apps/details?id=com.zanoshky.firewall&amp;referrer=utm_source%3Dgithub_guide%26utm_medium%3Dreferral%26utm_campaign%3Dfirewall-2026-11'
REPO = 'https://github.com/Zanoshky/firewall-app'
PAGES = [('index.html', 'Home'), ('guide.html', 'Guide'), ('cookbook.html', 'Cookbook'), ('runbook.html', 'Runbook'), ('faq.html', 'Questions'), ('report.html', 'Report a bug')]

EXTRA = [('privacy.html', 'Privacy policy', 'The Firewall privacy policy: Firewall collects nothing, and every permission is explained.'),
         ('terms.html', 'Terms and conditions', 'The Firewall license, the Pro purchase, and what a firewall can and cannot promise.'),
         ('whitepaper.html', 'How Firewall is built and tested', 'Why Firewall is built the way it is, how it was tested and where its limits are.'),
         ('changelog.html', 'What is new', 'What changed in every released version of Firewall, newest first.')]

def shell(file, title, desc, body):
    nav = ''.join(f'<a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{n}</a>' for f, n in PAGES)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · Firewall user guide</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0c1116">
<meta property="og:title" content="{title} · Firewall user guide">
<meta property="og:description" content="{desc}">
<link rel="icon" href="img/icon-192.png" type="image/png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon-192.png" alt="" width="34" height="34"><span>Firewall</span></a>
    <nav aria-label="Guide pages">{nav}</nav>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span>CC BY 4.0 covers the guide text and images. The Firewall app itself is proprietary. Made by Marko Zanoski.</span>
    <nav aria-label="Footer"><a href="{PLAY}">Google Play</a><a href="{REPO}/issues">Issues</a><a href="changelog.html">What is new</a><a href="whitepaper.html">How it is built</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></nav>
  </div>
</footer>
</body>
</html>
'''

def shot(name, alt, cap):
    return f'<figure><img src="img/screen-{name}.webp" alt="{alt}" width="560" height="1152" loading="lazy"><figcaption>{cap}</figcaption></figure>'

INDEX = f'''    <p class="kicker">User guide</p>
    <h1>Firewall</h1>
    <p class="sub">A firewall for Android that needs no root, with tracker blocking, DNS over HTTPS, and a log of everything your phone looks up. You decide, app by app, what the firewall does with it. Free, with an optional Pro and an optional Insider plan.</p>
    <div class="shots">
      {shot("apps", "The app list with lookups per app: Chrome, Calendar and Phosphor Filtered, Vinyl Blocked, and the bar at the bottom ending in Settings.", "Apps: Not filtered, Filtered or Blocked")}
      {shot("activity", "3.7K lookups, 1.0K blocked, 98% encrypted, and why lookups were stopped: tracker lists, your rules and blocked apps.", "Activity")}
      {shot("settings", "Settings: Look, then Protection with Encrypted lookups, Tracker lists, Your domain rules and New apps.", "Settings")}
      {shot("domains", "Your domain rules: a block list holding graph.facebook.com and tiktok.com, 2 of 3 free rules used.", "Your domain rules")}
      {shot("trackers", "Tracker lists: tracker blocking on with 129 names loaded, 848 blocked, and the memory the lists take.", "Tracker lists")}
    </div>
    <h2>New in 1.134</h2>
    <ul>
      <li>Pair on this phone: Firewall can now pair wireless debugging by itself, a third way beside Shizuku and root. It works on Android 12 and newer. On Android 10 and 11, run adb tcpip 5555 from a computer.</li>
      <li>The pairing notification no longer freezes the app after about 3 minutes on Android 14 and up.</li>
      <li>The Developer options key opens the right Settings page on Xiaomi.</li>
      <li>On Android 10 and 11, Firewall connects within seconds after you allow USB debugging.</li>
    </ul>
    <h2>Before that, in 1.130</h2>
    <ul>
      <li>A Firewall controls widget with keys for Protection, Watch only and the Kill switch, and a Stopped today widget that lists the apps stopped most.</li>
      <li>Two new Quick Settings tiles, Watch only and Kill switch.</li>
      <li>The protection notification has Turn off, Watch only, Resume blocking and Open buttons, and hides host names on the lock screen.</li>
      <li>Watch only and the Kill switch are part of Pro.</li>
      <li>Chosen options show a blue border instead of a tick.</li>
      <li>Restore purchase now says what Google Play answered.</li>
    </ul>
    <h2>New in 1.127</h2>
    <ul>
      <li>Insider buttons that cannot open Google Play say why under the tap. Where Google Play does not work, Firewall says purchases are not possible.</li>
      <li>Fixed a rare crash at start on some Android 16 phones.</li>
      <li>Tracker list cards use icon keys, and the download key shows the Pro lock.</li>
      <li>Rules and Apps no longer leave a blank band at 200% text.</li>
    </ul>
    <h2>New in 1.123</h2>
    <ul>
      <li>If you remove a tracker list, Firewall clears its names at once.</li>
      <li>Lists that share names count once against the memory limit.</li>
      <li>The built in tracker list is HaGeZi Light on one card. You can remove it, add it back and refresh it for free.</li>
      <li>Pro can view and search the names in any list.</li>
      <li>Even spacing on every screen.</li>
    </ul>
    <h2>New in 1.119</h2>
    <ul>
      <li>Daily tracker list refresh has four choices: Off, Wi-Fi only, Wi-Fi and mobile data, or Any network.</li>
      <li>Fixed a crash on phones that refuse Firewall's ongoing notification, and a rare crash in some languages.</li>
    </ul>
    <h2>New in 1.118</h2>
    <ul>
      <li>Tracker lists now refresh every day. Pick Off, Wi-Fi only, Wi-Fi and mobile data (not while roaming) or Any network.</li>
    </ul>
    <h2>New in 1.117</h2>
    <ul>
      <li>Opens faster.</li>
      <li>Fixed lookup replies with large records and some address reading mistakes.</li>
      <li>The block lists page no longer stalls.</li>
      <li>Screens change more smoothly.</li>
    </ul>
    <h2>New in 1.116</h2>
    <ul>
      <li>App details open smoothly on slower phones: app icons load in the background.</li>
    </ul>
    <h2>New in 1.115</h2>
    <ul>
      <li>With root, No VPN mode can filter lookups too: turn on Filter lookups and every app's lookups go through the tracker lists and your domain rules, without a VPN.</li>
      <li>Activity names the app behind each lookup, so per app rules apply.</li>
      <li>If Firewall stops, the phone's lookups go back to normal within seconds, so you are never left without the internet.</li>
    </ul>
    <h2>New in 1.108</h2>
    <ul>
      <li>Settings is the gear at the top right, and Rules (Tracker lists and Your domain rules) has its own place in the bar.</li>
      <li>The on and off switch is on Home only.</li>
      <li>Setup now walks you through Shizuku or root for No VPN mode, and offers Tor when Orbot is on the phone.</li>
      <li>No VPN mode works with root as well as Shizuku, and Settings is shorter, with related rows on one page.</li>
    </ul>
    <h2>New in 1.105</h2>
    <ul>
      <li>Text sizes are simpler and easier to read.</li>
    </ul>
    <h2>New in 1.104</h2>
    <ul>
      <li>Smaller, easier to read titles at the top of every page.</li>
    </ul>
    <h2>New in 1.103</h2>
    <ul>
      <li>Self check: every mark sits on a round circle in its own colour.</li>
    </ul>
    <h2>New in 1.102</h2>
    <ul>
      <li>Settings is tidier: About and Widgets and tiles have pages of their own, and Privacy, Help and About sit at the end.</li>
    </ul>
    <h2>New in 1.101</h2>
    <ul>
      <li>Settings, Language: pick the language Firewall speaks, or follow the phone. It lists the 11 languages Firewall ships with and the 12 more that Google Play translates.</li>
    </ul>
    <h2>New in 1.100</h2>
    <ul>
      <li>Kill switch: when another VPN app takes the VPN slot, your Blocked apps stay cut off. Firewall tells you with a notice and a line on Home.</li>
      <li>The widget and Self check no longer take the VPN slot from another VPN app. Firewall only takes the slot when you turn it on.</li>
      <li>Another VPN app knocks Firewall off? Android lets any VPN app you once allowed take the slot without asking. In Android Settings, VPN, turn on Always on VPN for the one you want to keep.</li>
    </ul>
    <h2>New in 1.98</h2>
    <ul>
      <li>Self check, in Settings under Help: Firewall looks at its own setup and says in plain words what can stop it from working. In No VPN mode it says which parts of Firewall that mode does not use.</li>
      <li>The widget draws a ring of how many of today's lookups Firewall stopped, and it is four cells wide. The Quick Settings tile says Protected, Watch only, Not filtering or Off under its name. Settings has an Add to Quick Settings row.</li>
      <li>A downloaded tracker list that is two weeks old or more now says it is older than it should be.</li>
      <li>Automation can turn the firewall on again from Tasker.</li>
    </ul>
    <h2>New in 1.91</h2>
    <ul>
      <li>A Setup guide in Settings checks each step on the phone as you read. A Pro tour does the same for the Pro features.</li>
      <li>Pro: the DNS Inspector, DNS guard, DNS through Tor with its own setup page, and a daily refresh of your downloaded lists.</li>
      <li>Insider: Insights joins No VPN mode, Open doors and Automation.</li>
      <li>Activity shows a privacy score, charts and the countries your apps reach.</li>
      <li>You can block one domain for one app only, and add the widget from Settings.</li>
      <li>Safer: a blocked app cannot reuse a name. Firewall checks payments again. Tor lookups refuse a port held by an app that is not Orbot or Tor Browser.</li>
    </ul>
    <h2>New in 1.77</h2>
    <ul>
      <li>No VPN mode moved from Pro to Insider too (1.78). Pro owners no longer have it; if Insider ends while it is on, No VPN mode and the firewall switch off, and you turn the firewall on again from Home.</li>
      <li>Automation and Open doors moved from Pro to Insider. Pro owners no longer have them; Insider now gives Automation, Open doors, No VPN mode, new features first, an Insider mark in About and your requests read first.</li>
    </ul>
    <h2>New in 1.55</h2>
    <ul>
      <li>Insider, the optional monthly plan, brings new features first. We read your reports first. It adds a mark in About. Since 1.77 it also gives Automation and Open doors. Since 1.78 it also gives No VPN mode.</li>
      <li>Firewall says when it is not filtering: Home, the notification and the widget read Not filtering while Private DNS sends lookups past it, and a notice tells you when Android stopped it.</li>
      <li>Domain rules take names in any script, and every place that adds a rule counts toward the 3 free ones.</li>
      <li>Another app, such as Netglow, our network scanner, can ask Firewall to block an app. Firewall asks you first.</li>
      <li>Block lists use far less memory, long DNS answers work again, and Greek, Cyrillic, Vietnamese and more letters show in the app's own fonts.</li>
    </ul>
    <div class="cta">
      <a class="btn main" href="guide.html">Read the guide</a>
      <a class="btn" href="report.html">Report a bug or ask for a feature</a>
      <a class="btn" href="privacy.html">Privacy policy</a>
      <a class="btn" href="terms.html">Terms</a>
    </div>'''

GUIDE = '''    <p class="kicker">Guide</p>
    <h1>How Firewall works</h1>
    <article>
    <h2>What it does</h2>
    <p>Firewall runs a local VPN, but it does not carry your traffic. The tunnel claims one small, reserved range of addresses. Every name that your phone looks up comes through it. Firewall answers a blocked name with an address that goes nowhere.</p>
    <p>Android refuses the connection that follows at once. Firewall resolves an allowed name for real, and encrypts the lookup if you ask for that. Your photos, video and downloads never enter the app. Nothing slows down and nothing keeps the processor awake.</p>
    <p>Turn it on with the switch in the card at the top of Home. That card, with the status and the switch, is on Home only. The first time, Android asks you to allow the VPN. Then Android asks if Firewall can send notifications. On a new install every app starts Filtered, with tracker blocking and encrypted lookups on. Apps work as before and Firewall stops trackers.</p>
    <p>The bar at the bottom has four buttons: Home, Apps, Activity and Rules. Back from any of them goes to Home first. Settings is not in the bar. Open it from the gear at the top right of every section.</p>
    <p>Back from Settings returns to the section that you came from. Apps, Activity and Rules show only their title and the gear. To turn Firewall off, use the switch on Home or the quick settings tile.</p>
    <h2>First run</h2>
    <p>The first screens show the two ways to block. With a VPN is free. No VPN with Insider uses Shizuku or root to cut whole apps off inside Android, so the VPN slot stays free. The picture changes with the way that you pick. The How strict screen has a picture for Everyday, Strict and Lockdown.</p>
    <p>No VPN needs Insider. Without Insider the only button is Get Insider. To go on without Insider, tap With a VPN.</p>
    <p>On the No VPN way, setup has a required Allow the helper step. It checks for Android 13 or newer. Then it shows Get Shizuku, Start Shizuku and Allow Firewall (or root on a rooted phone). It ends with Switch to No VPN mode and a sheet where you confirm.</p>
    <p>On the VPN way, setup offers Tor when Orbot is on the phone. With Pro, the button reads Set up Tor next. The last screen then opens the Tor through Orbot guided setup. Without Pro, setup offers Unlock with Pro or Skip. Setup does not offer Tor on the No VPN way, because DNS through Tor needs the VPN.</p>
    <h2>Setup guide</h2>
    <p>In Settings, open Setup guide. It lists Turn Firewall on, Pick how strict, encrypted lookups, tracker lists and Keep it running. It checks each one on the phone as you read. No step is a saved tick, so each step stays true after a restart. Tap a step to do it.</p>
    <p>After a restart or a crash, come back to the page. The page checks again and says what changed. Some phones have their own battery setting that Android cannot read. If this phone has one, the page asks you to open it, choose No restrictions and tap I set it.</p>
    <h2>Apps: three modes</h2>
    <dl>
      <dt>Filtered</dt><dd>The app works and Firewall stops trackers. Its lookups go through the firewall, so encryption, tracker blocking and your domain rules all apply. New apps start here. To change this, choose Blocked in Settings, Protection, App defaults, New apps.</dd>
      <dt>Not filtered</dt><dd>The firewall leaves the app alone. It costs nothing. Use it for an app that has trouble.</dd>
      <dt>Blocked</dt><dd>The app cannot go online. When it tries, you get a notice with an Allow button. You get the notice at most once every 12 hours for each app. To turn the notice off, open Settings, Protection, App defaults, New apps.</dd>
    </dl>
    <p>Changes take effect at once. An app that is already running can keep what it opened earlier, so close the app and open it again. Change all sets every app in the list that you see, and Undo puts each one back. Apps that went online lately are at the top. Tap the row of an app to open its own page. The page shows what the app looked up, which tracker companies it reached, and if they got through.</p>
    <h2>Your domain rules</h2>
    <p>Find them in Rules, on the Your domain rules tab. They are a block list and an allow list for ordinary websites, separate from the tracker lists. A rule covers the domain and everything under it. If you block google.com, you also block www.google.com and mail.google.com.</p>
    <p>The more specific rule wins, so you can block a domain and allow one name inside it. Rules apply at once, for every app set to Filtered. Names in any script work, like bücher.de. A name can have up to 253 characters.</p>
    <p>Free: 3 rules, block and allow together. This is the same if you add them here, from Activity or from the page of an app. Pro: as many as you like, and wildcards. A star in any other place, like <code>ads.*</code> or <code>*tracker*</code>, matches any text in its place.</p>
    <h2>Tracker lists</h2>
    <p>Find them in Rules, on the Tracker lists tab. Firewall checks every lookup against known tracker, ad and fingerprinting domains. The bundled list works out of the box. With Pro you can add the community lists (HaGeZi, OISD, 1Hosts, Steven Black, AdGuard) and refresh them.</p>
    <p>You can also add your own list by its https link: a hosts file, a plain list of domains, or an adblock style list. Firewall downloads the lists once and keeps them on the phone. The page shows how many names they hold and the memory they take.</p>
    <p>Refresh daily downloads your lists again once a day. If a download fails, Firewall keeps the copy that you have. Four rows on its card choose how:</p>
    <ul>
      <li>Off: you refresh by hand.</li>
      <li>Wi-Fi only: the default. It uses no mobile data at all.</li>
      <li>Wi-Fi and mobile data: it does not refresh while you roam.</li>
      <li>Any network: it refreshes when you roam too. This can cost more abroad.</li>
    </ul>
    <p>If a list gets a name wrong, undo it with an allow rule in Your domain rules.</p>
    <h2>Encrypted lookups (DNS over HTTPS)</h2>
    <p>Find them in Settings, Protection, DNS, Encrypted lookups. Plain DNS shows your network every site that you open. DNS over HTTPS encrypts the lookups. Google is free.</p>
    <p>With Pro you can pick Cloudflare, Quad9 or AdGuard, or type the address of any provider. Firewall tries a real lookup before it saves the address. If Firewall cannot reach the provider, it falls back to the resolver of the network. You always get an answer.</p>
    <h2>Forced SafeSearch</h2>
    <p>Find it in Settings, Protection, DNS, Encrypted lookups. Google, Bing and DuckDuckGo always show their SafeSearch results. YouTube runs in Restricted Mode. This is true in every app that the firewall filters.</p>
    <p>A browser with its own Secure DNS turned on asks its own server and gets past this. Turn that off in the browser too. Free.</p>
    <h2>Activity</h2>
    <p>Activity shows these items:</p>
    <ul>
      <li>The lookups seen, how many Firewall stopped, and what share it encrypted.</li>
      <li>What did the stopping: a tracker list, your own rules, or a blocked app.</li>
      <li>The chart of the last 24 hours, and the names blocked most often.</li>
      <li>The full log, which you can search, with the app behind every entry.</li>
    </ul>
    <p>Tap an entry to block that domain, or to always allow it. When Firewall blocked the app itself, the entry offers to allow the app.</p>
    <p>The top of Activity shows a privacy score with a grade, and how many lookups Firewall stopped.</p>
    <p>Pro adds more items:</p>
    <ul>
      <li>The chart of the last 7 days (30 days when you keep a longer history).</li>
      <li>Your busiest hours of the day.</li>
      <li>The apps that look up the most, and the tracker companies behind them.</li>
      <li>Countries contacted: where the answers to the lookups of your apps pointed in the last 7 days. Firewall reads this from a table kept on the phone.</li>
      <li>The most contacted addresses, and Export CSV.</li>
    </ul>
    <h2>Alerts (Pro)</h2>
    <dl>
      <dt>New apps</dt><dd>Tells you when a newly installed app goes online. You can allow or block it from the notification. With App Lock on, the notification only opens the app.</dd>
      <dt>New tracker companies</dt><dd>Tells you when an app reaches a tracker company that it never reached before. Firewall has not seen a new app before. It gives that app a day to show its usual companies quietly.</dd>
    </dl>
    <p>Turn them on in Settings, under Alerts and weekly summary.</p>
    <h2>Daily mobile data cap (Pro)</h2>
    <p>Open the page of an app from the Apps tab and tap Daily mobile data cap. When the app has used that much mobile data today, Firewall stops its new connections on mobile data until midnight. Wi-Fi still works. Android counts the data, so Firewall needs Usage access.</p>
    <p>The app takes you to that screen. Caps need Android 10 or newer. A cap cannot stop an app set to Not filtered.</p>
    <h2>DNS Inspector (Pro)</h2>
    <p>Find it in Settings, Tools, DNS Inspector. It shows every lookup as a packet, as in Wireshark: who asked, what for, the answer and the raw bytes. Turn on Capture lookups to keep the last 500 lookups in memory. Firewall never saves them.</p>
    <p>Export as pcapng opens in Wireshark with the app named in each packet. Live link for Wireshark streams packets over adb. No other app can connect.</p>
    <p>Tap a lookup to copy it as a dig command, a DoH curl command, a Wireshark filter or just the domain. Test lookup asks the system and every resolver the same question. It tells you when one returns no addresses or a private address. This can be a local override or a hijack.</p>
    <h2>DNS rules and DNS guard (Pro)</h2>
    <p>Find them in Settings, DNS, DNS rules. Use the network's DNS for local names keeps names like printer.local or router.lan working. It keeps Wi-Fi login pages working too. With Pro, Block DNS tunnelling refuses very long names and names that look like encoded data. You can also refuse record types such as ANY, TXT, NULL and HTTPS. Activity shows refused lookups as blocked.</p>
    <h2>Kill switch (Pro)</h2>
    <p>Find it in Settings, Protection, How Firewall blocks. The Kill switch row is on that page, under Normal. Normally Firewall stops a Blocked app when it refuses every name that the app looks up. A few apps get past that when they connect straight to an address.</p>
    <p>With the Kill switch on, Android itself cuts a Blocked app off. The app cannot reach the internet at all, and a connection that it already had stops at once. The Kill switch does not touch Filtered and Not filtered apps. It costs no battery.</p>
    <p>It needs Android 13 or newer and a connection to the own tools of Android. Under the Kill switch switch you choose how to connect: Connect on this phone (called Pair on this phone on Android 12 and newer), Shizuku, or root where the phone has it.</p>
    <h2>Pair on this phone</h2>
    <p>Open the gear at the top right of Home, then How Firewall blocks, then Kill switch. Pair on this phone needs no second app.</p>
    <p>On Android 12 and newer, four steps tick themselves as Android confirms them: Developer options on, On Wi-Fi, Type the pairing code, Connected. For the code, open Wireless debugging and tap Pair device with pairing code. Type the six digits into the box in the notification of Firewall.</p>
    <p>On Android 10 and 11 there is no in-app pairing. The name of the row is Connect on this phone. These are the steps:</p>
    <ol>
      <li>Developer options on.</li>
      <li>Started from a computer: run adb tcpip 5555 once after each restart.</li>
      <li>Allow USB debugging: Android asks once. Tick Always allow from this computer.</li>
      <li>Connected.</li>
    </ol>
    <p>The row reads Ready once connected. No VPN mode (Insider) uses the same connection. After a phone restart, turn Wireless debugging on again (Android 12 and newer) or run adb tcpip 5555 again (Android 10 and 11).</p>
    <p>Shizuku is a free helper app and the second way. Only the own system tools of Android can switch the internet of another app off. Shizuku lends Firewall that one power without root. Turn the switch on.</p>
    <p>The page then shows one step at a time: get Shizuku, start it, allow Firewall. After a phone restart, open Shizuku and tap Start once. Firewall reminds you. Until then, Blocked works the normal way.</p>
    <p>If you turn the Kill switch or the firewall off, every app gets its connection back. The Kill switch never cuts off a few parts of the phone: Firewall and Shizuku, the network stack, calls, Settings, the launcher and Google Play services. It cuts off an app that came with the phone only if you blocked it yourself. Shizuku also lets Firewall handle strict Private DNS without the adb command.</p>
    <h2>No VPN mode (Insider)</h2>
    <p>In Settings, Protection, open How Firewall blocks and pick Normal, Watch only or No VPN. In No VPN mode Firewall never starts its VPN, so your VPN slot stays free for another VPN app. Shizuku or root and the firewall of Android cut the apps that you Blocked, the same way as the Kill switch. The Kill switch turns on with it. Root works as well as Shizuku.</p>
    <p>Self check in this mode says this plainly: tracker lists, encrypted lookups and Private DNS are not used, and it sends no test lookup. Know the trade. Firewall can cut only whole apps. There is no name filtering, no tracker blocking, no domain rules and no Activity log. Watch only, Screen off and DNS guard pause.</p>
    <p>With root there is more. Turn on Filter lookups on the No VPN page. Then every plain lookup of every app goes through the local resolver of Firewall. Tracker lists and your domain rules work without a VPN.</p>
    <p>Activity lists the latest lookups with the app behind each one. Filtered apps get the lists and rules. Firewall leaves Not filtered apps alone.</p>
    <p>Some lookups can still go around it: apps with their own encrypted DNS, such as a browser with secure DNS, and Private DNS set to a provider name. Set Private DNS to Automatic. If Firewall stops, it takes the redirect out within seconds, so lookups keep working.</p>
    <p>The Allow the helper step in setup, or the page itself, shows one step at a time: Android 13 or newer, Get Shizuku, Start Shizuku and Allow Firewall (or root on a rooted phone). The last step is Switch to No VPN mode. It asks you to confirm before it starts.</p>
    <p>After a phone restart, Firewall blocks nothing until you open Shizuku and tap Start again. Firewall shows "No VPN mode paused" with a Fix button and posts a reminder. The cut comes back on its own when Shizuku runs. You can switch back to Normal at any time. The VPN then returns.</p>
    <h2>DNS through Tor (Pro)</h2>
    <p>Your encrypted lookups normally go to the provider that you picked. The provider sees which phone asks. With DNS through Tor, the lookups travel through Orbot, the free Tor app. The provider then sees Tor and not you.</p>
    <p>This hides who is asking from your DNS provider and your network. It does not hide the connections that your apps make themselves. The first lookups can take a few seconds while Tor builds a circuit.</p>
    <p>Set it up once, in this order. The Pro tour, on the Pro and Insider page in Settings, shows each step. It ticks a step only when your phone proves it.</p>
    <ol>
      <li>Install Orbot from Google Play (F-Droid has it too).</li>
      <li>Open Orbot, then its Settings, General, and turn on Power User Mode. This is important. Without it, Orbot takes the one VPN slot of the phone and Firewall stops.</li>
      <li>In the same General settings, turn on Start Orbot on Boot, so it comes back after a restart.</li>
      <li>On the Orbot start screen, leave the transport on Direct Connection (or Smart Connect). Tap Connect and wait for Connected.</li>
      <li>In Orbot 17.9, with Power User Mode on, Connect first asks to set alarms and to run in the background. Allow both.</li>
      <li>In Firewall, make sure that Encrypted lookups is on. Then open Settings, DNS, DNS rules and turn on Send encrypted lookups through Tor. The guided setup is Tor through Orbot in the same DNS group.</li>
    </ol>
    <p>Refuse lookups if Tor is down decides what happens when Orbot stops. If it is on, Firewall answers no lookup until Orbot is back, so nothing leaks to your provider. If it is off, Firewall falls back to the normal encrypted path. Check Orbot on the same page tells you if Tor is reachable. If Orbot is not running, the Pro tour shows an amber mark with what to do.</p>
    <p>Also set the battery of Orbot to Unrestricted in Android settings, so that Android does not stop it. Firewall asks Android which app holds the Tor port. It refuses to send lookups to an app that is not Orbot or Tor Browser.</p>
    <h2>Wi-Fi, mobile data and roaming</h2>
    <p>Open an app from the Apps list. Under Can connect on there are three tiles: Wi-Fi, Mobile data and Roaming. Tap one to block or allow the app on that network. The Apps list shows Wi-Fi only for an app blocked on mobile data.</p>
    <p>Mobile data includes roaming, so an app that you block on mobile data stays blocked while it roams. The rule works for Filtered and Not filtered apps alike. Free.</p>
    <h2>Data used</h2>
    <p>Firewall can show how much data each app used. It is the same count that Android keeps in its own data usage settings. It needs Usage access. Allow it from the app sheet with Allow usage access (Android 10 or newer).</p>
    <p>Then the Apps list shows the data of each app today and can sort by Most data. The app sheet shows Today, 7 days and 30 days: downloaded, uploaded, Wi-Fi against mobile data, and a chart of the day. Change all is now in the sort menu. Free.</p>
    <h2>Screen off</h2>
    <p>Find it in Settings, Protection, App defaults, Screen off. If Block while the screen is off is on, apps cannot go online while you do not use the phone. It starts 1 minute after the screen goes off, so a quick look at the clock changes nothing. It stops the moment the screen comes on.</p>
    <p>The apps under Stay online keep working: your phone app, your messages app and Google Play services, which carries notifications for every app. Add music or a messenger with Add an app. Free.</p>
    <h2>History</h2>
    <p>Firewall keeps the log on your phone for 7 days. With Pro you can keep 30 or 90 days, in Settings, History and backup, History. A longer history uses more storage.</p>
    <h2>Automation (Insider)</h2>
    <p>Find it in Settings, Tools, Automation. It lets Tasker, MacroDroid or a shell script set the mode of one app, for example Blocked while you are at work. Turn on Allow automation. Firewall then shows a secret token. Every request must carry it. Firewall ignores a request with the wrong token.</p>
    <p>Copy token and Copy the example with your token give you a ready command to paste into your automation app. Make a new token stops the old one at once. The page also shows the last request and what became of it.</p>
    <p>A request can only set the mode of an app (Blocked, Filtered or Not filtered). It cannot read your log, change your rules or turn the firewall off. Automation is part of Insider. It was part of Pro until 1.77, so Pro alone no longer unlocks it.</p>
    <h2>Open doors (Insider)</h2>
    <p>Find it in Settings, Tools, Open doors. It shows which apps on this phone take connections from your Wi-Fi, and who each app talks to right now. It reads the socket tables of Android through Shizuku, a free helper app. It looks again every 2 seconds while the page stays open. Nothing leaves the phone and Firewall looks up no name.</p>
    <p>The Listening on your Wi-Fi list shows the open ports that another device on the same Wi-Fi can try to connect to. Firewall marks risky ports red, with a line that says why. Risky ports are Android debugging, Telnet, FTP, file sharing, screen sharing, a remote login, a proxy or a database. The Talking right now list shows live connections as numbers. Open doors is part of Insider. It was part of Pro until 1.77, so Pro alone no longer unlocks it.</p>
    <h2>Insights (Insider)</h2>
    <p>Find it in Settings, Tools, Insights. It shows what your log says about the last 7, 30 or 90 days, up to the history that you keep. It shows these items:</p>
    <ul>
      <li>Which apps talk most and their tracker share.</li>
      <li>The names stopped most often, and the tracker companies.</li>
      <li>Activity at night, a week by hour map, and the trend against the period before.</li>
      <li>Data per app (this needs Usage access).</li>
      <li>Names seen for the first time, reasons and protocol mix.</li>
      <li>How fast answers come each day, and streaks.</li>
    </ul>
    <p>You can export it as CSV. Firewall works out all of it on this phone from the log. Nothing leaves the phone.</p>
    <h2>Settings</h2>
    <p>Settings opens from the gear at the top right of every section. Back returns to the section that you came from. It lists, top to bottom: Setup guide; Look (Look, Language); Protection (How Firewall blocks, App defaults, DNS, Tools); Lock, alerts and backup (App Lock, Alerts and weekly summary, History and backup, Widgets and tiles); Pro and Insider; Privacy; Help and feedback; and About Firewall.</p>
    <p>Some rows open a small page that holds related rows:</p>
    <ul>
      <li>App defaults holds New apps and Screen off.</li>
      <li>DNS holds Encrypted lookups, DNS rules, DNS through Tor and Tor through Orbot.</li>
      <li>Tools holds DNS Inspector, Open doors, Insights and Automation.</li>
      <li>History and backup holds History and Backup and restore.</li>
    </ul>
    <p>Tracker lists and Your domain rules are not in Settings. They are the two tabs of Rules in the bar.</p>
    <dl>
      <dt>Look</dt><dd>Follow the phone, Light, Dark or Black. Black uses true black grounds, which save power on OLED screens.</dd>
      <dt>New apps</dt><dd>Under App defaults. It sets if a newly installed app starts Filtered or Blocked. It also sets if a blocked app that tries to go online brings a notice with Allow.</dd>
      <dt>App Lock</dt><dd>A passcode before the app opens, so that a person who holds your phone cannot change your rules. Letters, digits and symbols are all allowed.</dd>
      <dt>Weekly summary (Pro)</dt><dd>Under Alerts and weekly summary. Once a week, a notification shows what the firewall stopped and which tracker companies your apps went for.</dd>
      <dt>Backup and restore</dt><dd>Under History and backup. It saves how Firewall handles each app, your domain rules, which tracker lists you downloaded, and your tracker and encryption settings, as plain JSON. It never includes your passcode, your activity and your counters. Restore here or on another phone.</dd>
      <dt>Privacy</dt><dd>Its own page. It shows the promises of Firewall (no ads, no tracking, no analytics, no account, no AI). Then it shows every permission that Firewall asks for and why. Firewall never asks for location, contacts, camera and microphone.</dd>
      <dt>Add to Quick Settings</dt><dd>On the Widgets and tiles page. Android asks you to confirm. Then the Firewall tile turns the firewall on or off from the swipe down panel and says its state under its name. Two more tiles, Watch only and Kill switch (Pro), are on the same page. Before Android 13 the page shows the manual way: swipe down twice, tap the pencil and drag Firewall into your tiles.</dd>
      <dt>Add the controls widget</dt><dd>On the Widgets and tiles page. A Firewall controls widget with keys for Protection, Watch only and the Kill switch. Watch only and the Kill switch are part of Pro.</dd>
      <dt>Add the Stopped today widget</dt><dd>On the Widgets and tiles page. It lists the apps stopped most today.</dd>
      <dt>Add the widget</dt><dd>On the Widgets and tiles page. It pins the Firewall status widget to your home screen. The widget draws a ring of how many of the lookups of today Firewall stopped, with the count inside. It has one key to turn the firewall on or off. If your launcher cannot add it from here, touch and hold an empty spot on the home screen, tap Widgets, then pick Firewall.</dd>
      <dt>About Firewall</dt><dd>The last row, a page of its own with the version and the credits.</dd>
      <dt>Self check</dt><dd><p>The first row inside Help and feedback. It has one row for each thing that can stop Firewall from working. The rows are: if it runs (or Watch only, or No VPN mode), the VPN permission, another VPN that holds the slot, notifications, battery saving, the tracker lists, encrypted lookups, Private DNS and the Kill switch. The tracker lists row also shows how old the newest downloaded list is. Each row has a tick, a ban sign or an info sign.</p><p>It sends out only one test lookup of example.com to your own DNS over HTTPS provider. It does this only when encrypted lookups are on and Tor does not carry them. Copy result puts the rows on the clipboard for a support mail. It holds no domain, no app name and no address that you looked up.</p></dd>
      <dt>Help and feedback</dt><dd>Its own page, with links to this guide and to the form to report a bug or ask for a feature.</dd>
      <dt>Pro and Insider</dt><dd><p>One page: the Pro row, the Insider plate, then the Pro tour. If Firewall helps you, you can support it. Insider is an optional subscription, 0.99 a month through Google Play. It pays for bug fixes and fresh tracker lists. Insiders get Automation, Open doors, No VPN mode and Insights. They get new features before everyone else (each one opens to every user on a set date).</p><p>We read their bug reports and ideas first. They get an Insider mark in About with their date. Automation and Open doors used to be part of Pro and moved to Insider in 1.77. No VPN mode followed in 1.78. Apart from those three, nothing free or in Pro moves behind it. Once you subscribe, the row says thank you and opens Google Play, where you cancel any time.</p></dd>
      <dt>About</dt><dd>The version that you have, and that Firewall has no server of its own.</dd>
    </dl>
    <h2>Always on</h2>
    <p>Firewall starts again after a reboot and after an app update. The Quick Settings tile switches it from the notification shade, and it respects App Lock. The protection notification has Turn off, Watch only, Resume blocking and Open buttons. It hides host names on the lock screen. The Firewall status widget shows if protection is on and what Firewall stopped today.</p>
    <p>Firewall never claims to protect you when it does not. While Private DNS sends lookups straight to its provider, Home, the notification and the widget say Not filtering. Tap to fix it. If Android stops the firewall and it cannot come back, the switch goes off. A Firewall stopped notice asks you to turn it on again.</p>
    <h2>Requests from other apps</h2>
    <p>Netglow, our network scanner, runs no VPN of its own, so it asks Firewall. Any app can ask Firewall to block an app. Firewall shows its own dialog first, and nothing changes until you say yes. A request can only block. It can never let an app out again.</p>
    <p>To change it back, open Apps. While the firewall runs, Netglow can read the connection log, read only. No other app can. Firewall checks Netglow by its name and its Google Play signature.</p>
    <h2>Languages and big screens</h2>
    <p>Firewall speaks English, German, Spanish, French, Hindi, Indonesian, Japanese, Korean, Brazilian Portuguese, Russian and Turkish. It follows the phone. You can also pick a language for Firewall alone in Settings, Language inside the app (Android's settings, Apps, Firewall, Language works too). From Google Play, Firewall also speaks Czech, Dutch, Greek, Hungarian, Italian, Polish, Romanian, Swedish, Thai, Ukrainian, Vietnamese and Simplified Chinese. Greek, Cyrillic, Vietnamese and other accented letters show in the own fonts of the app. It uses two columns on a tablet.</p>
    <h2>Firewall Pro</h2>
    <p>Pro is one payment on Google Play. There is no subscription and no account. It stays with your Google account. If you used Firewall before Pro existed, Pro is already yours, for free.</p>
    </article>'''

FAQ = '''    <p class="kicker">Questions</p>
    <h1>Questions and fixes</h1>
    <article>
    <h2>An app or a site stopped working</h2>
    <p>Open Activity and look for its lookups marked as stopped. If you blocked the app itself, tap the entry and pick Allow. You can also tap Allow on the notice. Otherwise, pick always allow for that name, or set the app to Filtered or Not filtered on the Apps tab. If a tracker list blocked a name that the app needs, undo it with an allow rule in Rules, on the Your domain rules tab.</p>
    <h2>I blocked an app, but it still works</h2>
    <p>Close the app and open it again. An app that was already running can keep what it opened earlier. A firewall that works on names cannot stop an app that connects straight to an address without a name lookup. With Pro, the Kill switch stops those apps too (Android 13 or newer, connected on this phone or with Shizuku).</p>
    <h2>It says Private DNS is in the way</h2>
    <p>If you set Private DNS to a provider, Android sends every lookup straight there. The firewall never sees them. Tap the warning. Firewall can switch Private DNS to Automatic while it runs, and put your setting back when you turn it off. You can also set it to Automatic or Off yourself under Network and internet. Turn on DNS over HTTPS in Firewall to keep lookups encrypted.</p>
    <h2>The firewall turned itself off</h2>
    <p>Android allows one VPN at a time. If you start another VPN app, Firewall stops. Switch it back on when you are done. If Android stopped it, a Firewall stopped notice says so. Tap the notice to turn the firewall back on.</p>
    <h2>Home says Not filtering</h2>
    <p>You set Private DNS to a provider, so lookups go past the firewall. Tap the warning. Let Firewall move Private DNS aside while it runs.</p>
    <h2>I am uninstalling Firewall</h2>
    <p>Turn the firewall off first, so that it puts your Private DNS setting back. If you uninstall it while it runs, set Private DNS back yourself under Network and internet.</p>
    <h2>Another app asked me to block an app</h2>
    <p>Apps like Netglow can ask Firewall to block an app. Firewall asks you in its own dialog. A request can never unblock anything. If you say no, nothing changes.</p>
    <h2>Do I still need Shizuku?</h2>
    <p>No. Shizuku is now one of three ways to connect. On Android 12 and newer, Firewall can pair wireless debugging by itself, with no second app. On Android 10 and 11, it connects after you run adb tcpip 5555 from a computer.</p>
    <p>Root works too, where the phone has it. Pick one under Settings, How Firewall blocks, Kill switch. The Kill switch needs Android 13 or newer and Pro. No VPN mode (Insider) uses the same connection.</p>
    <h2>Does it drain the battery?</h2>
    <p>Very little. Only the names that your phone looks up pass through the app. Your traffic itself never passes through it.</p>
    <h2>The data cap shows no data used</h2>
    <p>Firewall needs Usage access to read the data counts of Android. Open the page of the app and tap the cap row. Follow the button to Usage access. Then turn Firewall on in that list. Caps count mobile data only.</p>
    <h2>I bought Pro on another phone</h2>
    <p>Sign in to Google Play with the same account and open Firewall. Pro comes back on its own.</p>

    <h2>What is Insider?</h2>
    <p>Insider is an optional subscription, 0.99 USD or EUR a month, for those who want to help more. It pays for bug fixes and fresh tracker lists. Insiders get Automation, Open doors and No VPN mode. They get new features before everyone else (each one opens to every user on a set date). We read their bug reports and ideas first. They get an Insider mark in About with their date.</p>
    <p>Automation and Open doors used to be part of Pro and moved to Insider in 1.77. No VPN mode followed in 1.78. Apart from those three, nothing free or in Pro moves behind it. Find it in Settings, on the Pro and Insider page. Cancel any time in Google Play.</p>
    <h2>Does Firewall send my data anywhere?</h2>
    <p>No. There is no account, no analytics and no server of ours. Lookups that you allow go to the DNS provider that you chose, as they do without the app. See the <a href="privacy.html">privacy policy</a>.</p>
    </article>'''

COOKBOOK = '''    <p class="kicker">Cookbook</p>
    <h1>Short recipes</h1>
    <p>Each recipe takes a few taps. Every recipe starts from the bar at the bottom: Home, Apps, Activity and Rules. Settings is the gear at the top right.</p>
    <article>
    <h2>Stop trackers, keep the app working</h2>
    <ol><li>Open Apps and tap the app.</li><li>Pick Filtered.</li><li>Close the app and open it again.</li></ol>
    <p>It works as before. Activity shows each tracker that it tried to reach.</p>
    <h2>Keep an app off mobile data</h2>
    <ol><li>Open Apps and tap the app.</li><li>Under Can connect on, tap Mobile data to block it there.</li></ol>
    <p>The list then says Wi-Fi only for that app. Mobile data includes roaming.</p>
    <h2>Block a site in every app</h2>
    <ol><li>Open Rules, then the Your domain rules tab.</li><li>Add the domain to the block list, like example.com.</li></ol>
    <p>The rule covers www.example.com and every other name under it, for every app set to Filtered.</p>
    <h2>Safe search for a child's phone</h2>
    <ol><li>Open Settings, DNS, Encrypted lookups.</li><li>Turn on Forced SafeSearch.</li><li>In the browser, turn off its own Secure DNS.</li><li>Turn on App Lock in Settings, so that nobody changes it.</li></ol>
    <h2>Quiet nights</h2>
    <ol><li>Open Settings, App defaults, Screen off.</li><li>Turn on Block while the screen is off.</li><li>Under Stay online, add the apps that you want to hear from, like your messenger.</li></ol>
    <p>It starts a minute after the screen goes off. Calls, messages and Google Play services keep working.</p>
    <h2>A daily mobile data cap (Pro)</h2>
    <ol><li>Open Apps and tap the app.</li><li>Tap Daily mobile data cap and pick an amount.</li><li>When Firewall asks, allow Usage access.</li></ol>
    <h2>Cut an app off completely (Pro)</h2>
    <ol><li>Set the app to Blocked.</li><li>Open Settings, How Firewall blocks, and turn on the Kill switch under Normal.</li><li>Pick how to connect: Pair on this phone, Shizuku or root. Follow the steps.</li></ol>
    <p>It needs Android 13 or newer. After a restart, connect again. See the Pair on this phone recipes below, or open Shizuku and tap Start.</p>
    <h2>Pair on this phone, Android 12 or newer</h2>
    <ol><li>Tap the gear at the top right of Home, then How Firewall blocks, then Kill switch.</li><li>Pick Pair on this phone. Four steps tick themselves: Developer options on, On Wi-Fi, Type the pairing code, Connected.</li><li>Open Wireless debugging and tap Pair device with pairing code.</li><li>Type the six digits into the box in the notification of Firewall.</li></ol>
    <p>You do not need a second app. After a restart, turn Wireless debugging on again.</p>
    <h2>Connect on this phone, Android 10 and 11</h2>
    <ol><li>Tap the gear at the top right of Home, then How Firewall blocks, then Kill switch, and pick Connect on this phone.</li><li>Turn Developer options and USB debugging on.</li><li>Plug the phone into a computer and run adb tcpip 5555.</li><li>When Android asks to allow USB debugging, tick Always allow from this computer and tap Allow.</li></ol>
    <p>The row reads Ready when the phone connects. Run adb tcpip 5555 again after each restart.</p>
    <h2>Send lookups through Tor (Pro)</h2>
    <ol><li>Install Orbot. Open its Settings, General and turn on Power User Mode and Start Orbot on Boot.</li><li>Tap Connect in Orbot and wait for Connected.</li><li>In Orbot 17.9, Connect first asks to set alarms and to run in the background. Allow both.</li><li>In Firewall, turn on Encrypted lookups. Then open Settings, DNS, DNS rules, Send encrypted lookups through Tor.</li></ol>
    <p>The Pro tour, on the Pro and Insider page in Settings, checks every step for you.</p>
    <h2>Your rules on a new phone</h2>
    <ol><li>On the old phone, Settings, History and backup, Backup and restore, save a backup.</li><li>Copy the file to the new phone.</li><li>On the new phone, Settings, History and backup, Backup and restore, Restore from file.</li></ol>
    <p>Your passcode and your activity are never in the backup.</p>
    <h2>Support Firewall monthly</h2>
    <ol><li>Open Settings, then Pro and Insider.</li><li>Tap Insider.</li><li>Google Play shows the price and how to cancel. Confirm there.</li></ol>
    <p>This is optional. Insiders get Automation, Open doors and No VPN mode, new features first, and their requests read first. To manage or cancel it, tap the row again.</p>
    </article>'''

RUNBOOK = '''    <p class="kicker">Runbook</p>
    <h1>When something goes wrong</h1>
    <p>This page shows what you see, why it happens, and the taps that fix it. More answers are in the <a href="faq.html">questions</a>.</p>
    <article>
    <h2>An app or a site stopped working</h2>
    <p>Firewall stopped something that the app needs: the app itself, a tracker list, or one of your rules.</p>
    <ol><li>Open Activity and find its lookups marked as stopped.</li><li>Tap one and pick Always allow, or Allow for a blocked app.</li><li>If it is still broken, set the app to Not filtered on the Apps tab. Then close the app and open it again.</li></ol>
    <h2>Firewall turned itself off</h2>
    <p>Android allows one VPN at a time, so another VPN app stops Firewall. Some phones also stop apps in the background to save battery.</p>
    <ol><li>Switch it back on from Home or the Quick Settings tile.</li><li>Android settings, Apps, Firewall, Battery: pick Unrestricted.</li><li>Network and internet, VPN, Firewall: turn on Always on VPN.</li></ol>
    <h2>Nothing shows in Activity, or Home says Not filtering</h2>
    <p>If you set Private DNS to a provider, Android sends lookups straight there. Firewall never sees them.</p>
    <ol><li>Tap the Private DNS warning on Home.</li><li>Let Firewall switch it to Automatic while it runs, or set it yourself under Network and internet.</li></ol>
    <h2>A blocked app still gets online</h2>
    <p>The app was already connected, or it connects straight to an address without a lookup.</p>
    <ol><li>Close the app and open it again.</li><li>With Pro, turn on the Kill switch (Android 13 or newer, connected on this phone or with Shizuku).</li></ol>
    <h2>The Kill switch stopped after a restart</h2>
    <p>You must make the connection again after every restart. Firewall reminds you. If you use Shizuku, open Shizuku and tap Start. If you paired on this phone (Android 12 or newer), turn Wireless debugging back on. On Android 10 and 11, run adb tcpip 5555 from a computer again.</p>
    <ol><li>Open Settings, How Firewall blocks, Kill switch and look at the row for how you connect.</li><li>Turn on what it asks for until it reads Ready.</li></ol>
    <p>Until then, Blocked works the normal way.</p>
    <h2>Firewall rejects the pairing code</h2>
    <p>The six digit code works only while you keep the Pair device with pairing code box open on the phone. The code changes each time that the box opens.</p>
    <ol><li>Open Wireless debugging, tap Pair device with pairing code, and leave that box open.</li><li>Pull down the notification of Firewall, tap the box and type the six digits that show now.</li><li>If the code is still rejected, close the box and open it again for a fresh code. Type that code.</li></ol>
    <p>The phone must be on Wi-Fi. Any Wi-Fi works, with or without internet.</p>
    <h2>A pairing step is stuck after a restart</h2>
    <p>Wireless debugging switches off when the phone restarts, so the steps go back to waiting.</p>
    <ol><li>Open Settings, How Firewall blocks, Kill switch and tap Pair on this phone.</li><li>Turn Developer options and Wireless debugging back on, and join Wi-Fi.</li><li>If the pairing step asks for a code, pair again. The last step ticks when the phone connects.</li></ol>
    <h2>Android 10 or 11 asks to allow USB debugging</h2>
    <p>This is the last step on Android 10 and 11. Android asks once for Firewall.</p>
    <ol><li>Tick Always allow from this computer, then tap Allow.</li><li>If no question appears, run adb tcpip 5555 from a computer again. Run it once after each restart.</li></ol>
    <p>Firewall connects within seconds after you allow it, and the row reads Ready.</p>
    <h2>The Tor row says Orbot is not running</h2>
    <p>Orbot stops when the phone restarts, unless Start Orbot on Boot is on. While Refuse lookups if Tor is down is on, Firewall answers no name until Orbot is back.</p>
    <ol><li>Open Orbot and tap Connect, then wait for Connected.</li><li>In Orbot, Settings, General: turn on Power User Mode and Start Orbot on Boot.</li><li>In Orbot 17.9, Connect first asks to set alarms and to run in the background. Allow both.</li><li>If Firewall stops when Orbot connects, Power User Mode is off. Orbot is using the VPN slot.</li></ol>
    <h2>Data used or a cap shows nothing</h2>
    <p>Firewall reads the own data counts of Android. They need Usage access.</p>
    <ol><li>Open the page of the app and tap Allow usage access.</li><li>Turn Firewall on in the list of Android.</li></ol>
    <h2>A tracker list will not download</h2>
    <p>The server of the list is slow or gone, or the phone has too little memory for very big lists.</p>
    <ol><li>Open Rules, on the Tracker lists tab, and tap Refresh on that list.</li><li>If it still fails, remove one of the biggest lists. The page shows the memory that each list takes.</li></ol>
    <h2>Forgot the App Lock passcode</h2>
    <p>The phone keeps the passcode only on the phone. Nobody, we included, can read it.</p>
    <ol><li>Android settings, Apps, Firewall, Storage, Clear storage.</li><li>Open Firewall and restore your last backup.</li></ol>
    <h2>Pro is missing on a new phone</h2>
    <ol><li>Sign in to Google Play with the account that bought it.</li><li>Open Firewall. Pro comes back on its own.</li></ol>
    <h2>The subscription will not start</h2>
    <p>Insider runs through the Google Play app. Some phones cannot reach it: a copy not installed from Google Play, an old Play Store, or no account on the phone.</p>
    <ol><li>Open the Play Store once and make sure that you signed in.</li><li>Update Firewall and the Play Store.</li><li>Try the row again in Settings, on the Pro and Insider page.</li></ol>
    <p>To cancel, tap the same row. You can also use Play Store, your profile, Payments and subscriptions.</p>
    </article>'''

REPORT = f'''    <p class="kicker">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p>Found something broken, or have an idea? Tell us on GitHub. A free GitHub account is all you need.</p>
    <div class="grid">
      <div class="card"><h3>Bug report</h3><p>Something does not work, looks wrong or crashes.</p><p class="go"><a class="btn main" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></p></div>
      <div class="card"><h3>Feature request</h3><p>Something that you want Firewall to do.</p><p class="go"><a class="btn" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></p></div>
    </div>
    <p id="insider" hidden><b>Insider:</b> we read your request first. The title starts with [insider] so it stands out.</p>
    <script>
    document.addEventListener('DOMContentLoaded',function(){{if(!/[?&]insider=1(&|$)/.test(location.search))return;
    var n=document.getElementById('insider');if(n)n.hidden=false;
    document.querySelectorAll('a[href*="/issues/new"]').forEach(function(a){{var t=/feature_request/.test(a.href)?'[insider] [idea] ':'[insider] [bug] ';a.href+='&title='+encodeURIComponent(t)}});
    document.querySelectorAll('a[href^="mailto:"]').forEach(function(a){{a.href+=(a.href.indexOf('?')<0?'?':'&')+'subject='+encodeURIComponent('Insider: ')}})}});
    </script>
    <article>
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If yours is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="faq.html">questions and fixes</a>.</li>
      <li>One problem per report makes it faster to fix.</li>
    </ul>
    <h2>What helps</h2>
    <dl>
      <dt>App version</dt><dd>Firewall, Settings, About Firewall, at the bottom.</dd>
      <dt>Phone model and Android version</dt><dd>Android settings, About phone.</dd>
      <dt>Which screen</dt><dd>Home, Apps, Activity, a Rules tab such as Tracker lists or Your domain rules, a Settings page, the page of an app, the tile, the widget or a notification.</dd>
      <dt>The app and the domain</dt><dd>Which app misbehaves and, from Activity, the name it looked up.</dd>
      <dt>Steps</dt><dd>What you did, one step per line.</dd>
    </dl>
    <p>Issues on GitHub are public. Your activity log shows which sites you visit, so crop screenshots and leave out anything private.</p>
    <h2>Other ways</h2>
    <p>Prefer not to use GitHub? Write to support@zanoski.com (<a href="mailto:support@zanoski.com">write an email</a>).</p>
    </article>'''

bad = 0
PARTS = pathlib.Path(__file__).parent / 'parts'
ALL = list(zip(PAGES,
        ['The user guide for Firewall, the no root firewall for Android with tracker blocking and DNS over HTTPS.',
         'How to use Firewall: app modes, domain rules, tracker lists, encrypted lookups, activity, alerts, data caps and settings.',
         'Short Firewall recipes: stop trackers, keep an app off mobile data, safe search, quiet nights, data caps and more.',
         'When something in Firewall goes wrong: a broken app, the VPN turning off, an empty Activity, the Kill switch, Pro and the subscription.',
         'Answers to common questions about Firewall.', 'How to report a Firewall bug or ask for a feature.'],
        [INDEX, GUIDE, COOKBOOK, RUNBOOK, FAQ, REPORT]))
ALL += [((f, t), d, (PARTS / f).read_text().replace('{PLAY}', PLAY)) for f, t, d in EXTRA]
for (file, title), desc, body in ALL:
    html = shell(file, title, desc, body)
    text = re.sub(r'<[^>]+>', ' ', html)
    for m in re.finditer(r'\s[-–—]\s|–|—', text):
        bad += 1; print(file, 'dash near', text[max(0, m.start() - 30):m.end() + 30].replace('\n', ' '))
    (ROOT / file).write_text(html)
    print('built', file)
sys.exit(1 if bad else 0)
