"""Builds the guide pages in docs/ from the bodies below, so they share one head, bar and footer, and refuses any
dash used as punctuation. python3 build.py"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).parent / 'docs'
PLAY = 'https://play.google.com/store/apps/details?id=com.zanoshky.firewall&amp;referrer=utm_source%3Dgithub_guide%26utm_medium%3Dreferral%26utm_campaign%3Dfirewall-2026-11'
REPO = 'https://github.com/Zanoshky/firewall-app'
SITE = 'https://zanoshky.github.io/firewall-app/'
PLAYURL = 'https://play.google.com/store/apps/details?id=com.zanoshky.firewall'
HOME_TITLE = 'Firewall: no root blocker for Android'
HOME_DESC = 'Firewall blocks trackers and apps on Android with no root. It has DNS over HTTPS and a log of every lookup. Free, with an optional Pro.'
LD = """{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Firewall: No Root Blocker",
  "operatingSystem": "Android 10 or later",
  "applicationCategory": "SecurityApplication",
  "description": "A firewall for Android that needs no root. It blocks trackers, uses DNS over HTTPS and logs every name your phone looks up. Free, with optional in-app purchases.",
  "url": "https://play.google.com/store/apps/details?id=com.zanoshky.firewall",
  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "description": "Free to use. Pro and Insider are optional in-app purchases on Google Play."},
  "publisher": {"@type": "Person", "name": "Marko Zanoški", "url": "https://zanoski.com"}
}"""
PAGES = [('index.html', 'Home'), ('guide.html', 'Guide'), ('cookbook.html', 'Cookbook'), ('runbook.html', 'Runbook'), ('faq.html', 'Questions'), ('report.html', 'Report a bug')]

EXTRA = [('privacy.html', 'Privacy policy', 'The Firewall privacy policy. Firewall collects nothing. This page explains each permission.'),
         ('terms.html', 'Terms and conditions', 'The Firewall license, the Pro purchase, and what a firewall can and cannot promise.'),
         ('whitepaper.html', 'How Firewall is built and tested', 'Why we built Firewall this way, how we tested it and where its limits are.'),
         ('changelog.html', 'What is new', 'The changes in each released version of Firewall, newest first.')]

def shell(file, title, desc, body):
    home = file == 'index.html'
    full = HOME_TITLE if home else f'{title} · Firewall user guide'
    url = SITE if home else SITE + file
    ld = f'<script type="application/ld+json">{LD}</script>\n' if home else ''
    nav = ''.join(f'<a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{n}</a>' for f, n in PAGES)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0c1116">
<meta property="og:type" content="website">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}img/screen-apps.webp">
{ld}<link rel="icon" href="img/icon-192.png" type="image/png">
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
    <span>CC BY 4.0 covers the guide text and images. The Firewall app is proprietary. Marko Zanoski made it.</span>
    <nav aria-label="Footer"><a href="{PLAY}">Google Play</a><a href="{REPO}/issues">Issues</a><a href="changelog.html">What is new</a><a href="whitepaper.html">How it is built</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></nav>
  </div>
</footer>
</body>
</html>
'''

NEW_SHOTS = {"apps", "activity", "trackers"}  # captured at 1080 x 2400

def shot(name, alt, cap):
    return f'<figure><img src="img/screen-{name}.webp" alt="{alt}" width="560" height="{1244 if name in NEW_SHOTS else 1152}" loading="lazy"><figcaption>{cap}</figcaption></figure>'

INDEX = f'''    <p class="kicker">User guide</p>
    <h1>Firewall</h1>
    <p class="sub">Firewall is a firewall for Android 10 and up that needs no root. It has tracker blocking, DNS over HTTPS and a log of every name that your phone looks up. You decide for each app what the firewall does with it. A local VPN reads only the names that your phone looks up, so your traffic does not go through us. There are no ads, no account and no analytics. Using Firewall costs nothing. Pro is one optional payment of 2.49 (1.99 in some countries). Insider is optional, 0.99 a month, and Insider Lifetime is one payment of 29.99.</p>
    <p><a class="btn main" href="{PLAY}">Get it on Google Play</a></p>
    <div class="shots">
      {shot("apps", "The app list is sorted by data. It shows the data and the lookups of each app. Hyprtile is marked Wi-Fi only, the apps are Filtered and Bloat Ban is Blocked. The bar at the bottom has Home, Apps, Activity and Rules.", "Apps: Not filtered, Filtered or Blocked")}
      {shot("activity", "Activity shows 3.9K lookups, 1.1K blocked and 98% encrypted. It also shows why Firewall stopped lookups: tracker lists, your rules and blocked apps.", "Activity")}
      {shot("settings", "Settings shows Look, then Protection with Encrypted lookups, Tracker lists, Your domain rules and New apps.", "Settings")}
      {shot("domains", "Your domain rules shows a block list with graph.facebook.com and tiktok.com. The page uses 2 of 3 free rules.", "Your domain rules")}
      {shot("trackers", "Tracker lists shows the groups Harmful sites and Topics to keep away. Each list has a switch. HaGeZi Threats Mini, HaGeZi Fake Shops and Gambling are on.", "Tracker lists")}
    </div>
    <h2>In the next update</h2>
    <p>These changes are in Firewall 1.167. They reach you with the next update from Google Play.</p>
    <ul>
      <li>Keys, the bottom bar and drawers move on springs. A key sinks and its corners round a little while you press it. With animations off in the phone settings, nothing moves.</li>
      <li>Settings, History and backup, Backup and restore has a new row: Export rules as a text file. It writes your app modes, domain rules, lists and a few settings as plain lines. No logs and no personal data. Restore reads it, and it still reads the old backup file.</li>
      <li>App Lock can open with your fingerprint or the screen lock of the phone, as well as the passcode. It is off until you turn it on.</li>
      <li>On tablets and unfolded phones, Home has two columns and the first setup stays in the middle. On a keyboard, Ctrl with 1 to 4 opens Home, Apps, Activity and Rules, and Ctrl with a comma opens Settings.</li>
      <li>The weekly summary shows how many lookups Firewall stopped as a number on the app icon.</li>
    </ul>
    <h2>New in 1.163</h2>
    <ul>
      <li>New: Rule changes. See which app or domain you blocked or allowed, and when. Tap a line, then tap Undo. It works days later and after a restart, also for a whole preset.</li>
      <li>An Undo never touches a rule that you changed again later.</li>
      <li>Each line says if a notification, Automation or another app made the change.</li>
      <li>In Settings, long page titles break with a hyphen when the text is big.</li>
    </ul>
    <h2>Before that, in 1.162</h2>
    <ul>
      <li>To pair, you tap the six digits of the code on number keys right in the notification of Firewall. No keyboard is needed. The old field stays behind Use the keyboard.</li>
      <li>The Language page works again after you pick a language.</li>
      <li>Your long history (Pro) is kept until Google Play has answered.</li>
      <li>The No VPN page says what is true without Insider: No VPN mode comes with Insider, and you can set up the connection first.</li>
    </ul>
    <h2>Before that, in 1.159</h2>
    <ul>
      <li>New light look: clear blue and white. A finished step is blue everywhere.</li>
      <li>Pair on this phone is the first way to connect, with no second app. Firewall also works with Shevery, next to Shizuku.</li>
      <li>In Settings, tap a question to read its answer. Setup guides show one card for each step. A key that cannot go on yet says what is missing.</li>
      <li>Every row in Settings now has a title and one short line. Alerts and Weekly summary have their own pages.</li>
      <li>Activity shows app icons and short numbers. Its counts of your apps match Home.</li>
      <li>Help has Share debug bundle, free. Self check is in Help too.</li>
      <li>App Lock also locks again after a restore, a Google Play sheet or a pairing step, and open drawers close.</li>
      <li>A backup keeps your own DNS address (Pro).</li>
      <li>In No VPN mode, the Quick Settings tile does not take the VPN place of another app.</li>
      <li>On Android 10 and 11, Allow on a blocked app notice waits until you unlock the phone.</li>
      <li>Your long history (Pro) is kept until Google Play has confirmed Pro.</li>
      <li>The Activity tab no longer freezes on slow phones, and a crash when the firewall starts on some phones is fixed.</li>
      <li>On the page How Firewall blocks, the card tells you when protection is down.</li>
    </ul>
    <h2>Before that, in 1.152</h2>
    <ul>
      <li>Pro has many more lists, in groups: ads and trackers, the trackers that phone makers build in, harmful sites, adult sites, gambling, social networks, and lists by language. The built in list stays free.</li>
      <li>Each list is one row with its state and a switch. Tap a list to read what it does and which server it comes from. There you can also refresh it, view its names or take it out.</li>
      <li>The list page keeps its place while a list loads. It no longer says that blocking is off during that time.</li>
      <li>The texts of the app are corrected in Chinese, Czech, Dutch, Greek, Hungarian, Italian, Polish, Romanian, Swedish, Thai, Ukrainian and Vietnamese.</li>
      <li>On a tablet or phone that you hold sideways, the page of an app opens fully.</li>
    </ul>
    <h2>Before that, in 1.149</h2>
    <ul>
      <li>Every row in Settings now shows its icon. The on and off rows, such as Kill switch, Encrypted only, Screen off, App Lock and the alerts, had none before.</li>
    </ul>
    <h2>Before that, in 1.148</h2>
    <ul>
      <li>You can block Google Play services again. Open its page on the Apps tab, choose Blocked and confirm the warning. Most apps then get no notifications until you allow it again.</li>
      <li>A Blocked app that Firewall keeps open now says Kept open on its row, and its page says why. These are parts of the phone that calls, downloads or the network need, and apps that came with the phone when Blocked is only the default.</li>
      <li>Every warning and choice now opens in a drawer at the bottom of the screen.</li>
    </ul>
    <h2>Before that, in 1.146</h2>
    <ul>
      <li>New: Encrypted only, free and off by default. Find it in Settings, Protection, DNS, Encrypted lookups. If your DNS provider does not answer, lookups stop. They never go out unencrypted.</li>
      <li>Your own address (Pro) now also takes a Private DNS hostname, like one from NextDNS, Control D or AdGuard DNS. Firewall turns it into the DNS over HTTPS address of that provider and tests it with a real lookup before it saves it.</li>
      <li>The Activity screen no longer freezes on slow phones with a long log.</li>
      <li>The DNS provider row shows your new choice at once.</li>
      <li>In No VPN mode with root, Filter lookups now ends when you leave No VPN mode. Before, with the Kill switch on, the name filter of root kept answering lookups in Normal mode, so the VPN and the DNS Inspector did not see them.</li>
    </ul>
    <h2>Before that, in 1.144</h2>
    <ul>
      <li>Nothing shows through the buttons at the bottom of the screen any more.</li>
      <li>Icons and marks stay readable in dark mode on every phone.</li>
    </ul>
    <h2>Before that, in 1.143</h2>
    <ul>
      <li>Background checks, like the weekly summary, finish faster on slow phones.</li>
    </ul>
    <h2>Before that, in 1.142</h2>
    <ul>
      <li>Lookups no longer go out in plain text to public DNS servers when the DNS of your network is slow. Firewall uses public servers only when the network offers none, and never for local names.</li>
      <li>In VPN mode, system apps that you gave no rule, and protected apps, are no longer blocked. Strict and Lockdown no longer block protected apps such as Play services and the download manager.</li>
      <li>Wi-Fi calling and VoLTE parts of Qualcomm, Samsung and MediaTek phones are protected.</li>
      <li>The tile and the widget show On only while the firewall really runs. If Android stops it in VPN mode, Firewall starts it again by itself.</li>
      <li>A backup now keeps the New apps choice and the daily data caps.</li>
      <li>After the phone wakes from deep sleep, lookups are fast again at once.</li>
      <li>When you unblock a domain, it works at once.</li>
      <li>A lookup from an app that Firewall cannot name follows your New apps choice.</li>
      <li>Self check and the Apps legend say when a work profile or another user is not covered in VPN mode.</li>
      <li>Pairing on Android 17: Android hides the debugging switches from apps, so Firewall no longer trusts that reading.</li>
    </ul>
    <h2>Before that, in 1.141</h2>
    <ul>
      <li>Animations rest when idle, so Firewall uses less battery and stays smooth on slower devices.</li>
      <li>Settings has one More apps row that opens the list on its own page.</li>
    </ul>
    <h2>Before that, in 1.140</h2>
    <ul>
      <li>Insider Lifetime: one payment of 29.99 on Google Play for Insider and Pro. It is not a subscription.</li>
    </ul>
    <h2>Before that, in 1.139</h2>
    <ul>
      <li>No VPN mode with root: blocks stay in place when Firewall starts in the background, for example after a widget update, a tile or a restart of the phone. Before, such a start could lift every block until you opened the app.</li>
      <li>No VPN mode with root and Filter lookups on: no other app can take the place of the name filter of Firewall. Before, another app on the phone could listen on the same local port and receive the lookups of the phone.</li>
      <li>No VPN mode with root and Filter lookups on: an app set to Blocked can no longer look up names through the name filter of Firewall. The phone refuses the request before the filter sees it. Activity shows it as DNS, App blocked.</li>
      <li>Android 10 and 11: Turn off and Watch only on the notification now ask for the unlock first when the phone is locked. On Android 12 and newer, Android already asked.</li>
      <li>Pair on this phone: Firewall now checks that the port it found is the real debugging service of Android before it trusts it.</li>
      <li>Root mode asks for root far less often: one request for each 30 second check, not one for each read.</li>
    </ul>
    <h2>Before that, in 1.138</h2>
    <ul>
      <li>Blocked apps can no longer get through by using other public DNS servers. Firewall now claims about 55 resolver addresses for IPv4 and for IPv6, and the ad code of an app in its own sandbox follows the mode of the app.</li>
      <li>The Allow and Block keys on the new app notification and the restore after a restart are more reliable.</li>
      <li>Settings choices open in a drawer, so pages are shorter.</li>
      <li>Screen off and New apps moved into Protection, the passcode opens in a drawer and Insights shows app icons.</li>
      <li>More apps lists all our apps.</li>
    </ul>
    <h2>Before that, in 1.134</h2>
    <ul>
      <li>Pair on this phone: Firewall can now pair wireless debugging itself. This is a third way to connect, after Shizuku and root. It works on Android 12 and newer. On Android 10 and 11, run adb tcpip 5555 from a computer.</li>
      <li>On Android 14 and newer, the pairing notification does not freeze the app after approximately 3 minutes now.</li>
      <li>On Xiaomi phones, the Developer options key opens the correct Settings page.</li>
      <li>On Android 10 and 11, Firewall connects in a few seconds after you allow USB debugging.</li>
    </ul>
    <h2>New in 1.130</h2>
    <ul>
      <li>A new Firewall controls widget has keys for Protection, Watch only and the Kill switch. A new Stopped today widget lists the apps that Firewall stopped most.</li>
      <li>Two new Quick Settings tiles are available: Watch only and Kill switch.</li>
      <li>The protection notification has the buttons Turn off, Watch only, Resume blocking and Open. It hides host names on the lock screen.</li>
      <li>Watch only and the Kill switch are part of Pro.</li>
      <li>A chosen option shows a blue border, not a tick.</li>
      <li>Restore purchase now tells you the answer from Google Play.</li>
    </ul>
    <h2>New in 1.127</h2>
    <ul>
      <li>If an Insider button cannot open Google Play, a line under the button tells you why. If Google Play does not work, Firewall tells you that you cannot buy.</li>
      <li>We fixed a rare crash at start on some Android 16 phones.</li>
      <li>Tracker list cards use icon keys. The download key shows the Pro lock.</li>
      <li>At 200% text, Rules and Apps do not show a blank band now.</li>
    </ul>
    <h2>New in 1.123</h2>
    <ul>
      <li>If you remove a tracker list, Firewall clears its names immediately.</li>
      <li>If two lists have the same names, those names count one time against the memory limit.</li>
      <li>The built in tracker list is HaGeZi Light on one card. You can remove it, add it again and refresh it for free.</li>
      <li>With Pro, you can see and search the names in each list.</li>
      <li>Every screen has the same spacing.</li>
    </ul>
    <h2>New in 1.119</h2>
    <ul>
      <li>The daily refresh of tracker lists has four choices: Off, Wi-Fi only, Wi-Fi and mobile data, or Any network.</li>
      <li>We fixed a crash on phones that refuse the ongoing notification of Firewall. We also fixed a rare crash in some languages.</li>
    </ul>
    <h2>New in 1.118</h2>
    <ul>
      <li>Tracker lists now refresh every day. Pick Off, Wi-Fi only, Wi-Fi and mobile data (not while you roam) or Any network.</li>
    </ul>
    <h2>New in 1.117</h2>
    <ul>
      <li>The app opens faster.</li>
      <li>We fixed lookup replies with large records. We also fixed some mistakes when the app reads an address.</li>
      <li>The block lists page does not stall now.</li>
      <li>Screens change more smoothly.</li>
    </ul>
    <h2>New in 1.116</h2>
    <ul>
      <li>On slower phones, app details open smoothly. App icons load in the background.</li>
    </ul>
    <h2>New in 1.115</h2>
    <ul>
      <li>With root, No VPN mode can also filter lookups. Turn on Filter lookups. Then the lookups of every app go through the tracker lists and your domain rules, without a VPN.</li>
      <li>Activity shows the app that made each lookup, so rules for each app apply.</li>
      <li>If Firewall stops, the lookups of the phone go back to normal in a few seconds. You always keep the internet.</li>
    </ul>
    <h2>New in 1.108</h2>
    <ul>
      <li>Settings is now the gear at the top right. Rules (Tracker lists and Your domain rules) has its own place in the bar.</li>
      <li>The on and off switch is on Home only.</li>
      <li>Setup now guides you through Shizuku or root for No VPN mode. If Orbot is on the phone, setup offers Tor.</li>
      <li>No VPN mode works with root and with Shizuku. Settings is shorter, because related rows are on one page.</li>
    </ul>
    <h2>New in 1.105</h2>
    <ul>
      <li>Text sizes are simpler and easier to read.</li>
    </ul>
    <h2>New in 1.104</h2>
    <ul>
      <li>The titles at the top of every page are smaller and easier to read.</li>
    </ul>
    <h2>New in 1.103</h2>
    <ul>
      <li>Self check: Every mark is on a round circle in its own colour.</li>
    </ul>
    <h2>New in 1.102</h2>
    <ul>
      <li>Settings is tidier. About and Widgets and tiles have their own pages. Privacy, Help and About are at the end.</li>
    </ul>
    <h2>New in 1.101</h2>
    <ul>
      <li>Settings, Language: Pick the language of Firewall, or follow the phone. The list shows the 11 languages in Firewall and 12 more that Google Play translates.</li>
    </ul>
    <h2>New in 1.100</h2>
    <ul>
      <li>Kill switch: If another VPN app takes the VPN slot, your Blocked apps stay cut off. Firewall tells you with a notice and a line on Home.</li>
      <li>The widget and Self check do not take the VPN slot from another VPN app now. Firewall takes the slot only when you turn it on.</li>
      <li>Did another VPN app stop Firewall? Android lets each VPN app that you allowed one time take the slot without a question. In Android Settings, VPN, turn on Always on VPN for the app that you want to keep.</li>
    </ul>
    <h2>New in 1.98</h2>
    <ul>
      <li>Self check is in Settings, under Help. Firewall examines its own setup. It tells you in plain words what can stop it. In No VPN mode, it tells you which parts of Firewall that mode does not use.</li>
      <li>The widget shows a ring for the share of lookups that Firewall stopped today. It is four cells wide. Under its name, the Quick Settings tile shows Protected, Watch only, Not filtering or Off. Settings has an Add to Quick Settings row.</li>
      <li>If a downloaded tracker list is two weeks old or older, Firewall tells you that it is too old.</li>
      <li>Automation can turn the firewall on again from Tasker.</li>
    </ul>
    <h2>New in 1.91</h2>
    <ul>
      <li>A Setup guide in Settings checks each step on the phone while you read. A Pro tour does the same for the Pro features.</li>
      <li>Pro: Pro adds the DNS Inspector, DNS guard and DNS through Tor with its own setup page. It also adds a daily refresh of your downloaded lists.</li>
      <li>Insider: Insights is now part of Insider, with No VPN mode, Open doors and Automation.</li>
      <li>Activity shows a privacy score, charts and the countries that your apps reach.</li>
      <li>You can block one domain for one app only. You can add the widget from Settings.</li>
      <li>Safer: A blocked app cannot use a name again. Firewall checks payments again. Tor lookups refuse a port if an app that is not Orbot or Tor Browser holds it.</li>
    </ul>
    <h2>New in 1.77</h2>
    <ul>
      <li>No VPN mode also moved from Pro to Insider (1.78). Pro owners do not have it now. If Insider ends while No VPN mode is on, No VPN mode and the firewall switch off. Then turn the firewall on again from Home.</li>
      <li>Automation and Open doors moved from Pro to Insider. Pro owners do not have them now. Insider now gives Automation, Open doors and No VPN mode. It also gives new features first, an Insider mark in About, and we read your requests first.</li>
    </ul>
    <h2>New in 1.55</h2>
    <ul>
      <li>Insider Lifetime (1.140) is one payment of 29.99 that unlocks Insider and Pro for good. It is not a subscription.</li>
      <li>Insider is the optional monthly plan. It gives you new features first. We read your reports first. It adds a mark in About. Since 1.77 it also gives Automation and Open doors. Since 1.78 it also gives No VPN mode.</li>
      <li>Firewall tells you when it does not filter. If Private DNS sends lookups past it, Home, the notification and the widget show Not filtering. A notice tells you when Android stopped Firewall.</li>
      <li>Domain rules accept names in all scripts. Each place that adds a rule counts toward the 3 free rules.</li>
      <li>Another app, such as Netglow, our network scanner, can ask Firewall to block an app. Firewall asks you first.</li>
      <li>Block lists use much less memory. Long DNS answers work again. Greek, Cyrillic, Vietnamese and more letters show in the own fonts of the app.</li>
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
    <p>Firewall runs a local VPN, but it does not carry your traffic. The tunnel uses one small, reserved range of addresses. Each name that your phone looks up goes through it. If a rule blocks a name, Firewall answers with an address that goes nowhere.</p>
    <p>Android then refuses the connection immediately. If the rules allow a name, Firewall gets the real address. If you ask, it encrypts the lookup. Your photos, video and downloads do not go through the app. Nothing becomes slower, and the processor can sleep.</p>
    <p>Turn Firewall on with the switch in the card at the top of Home. This card, with the status and the switch, is on Home only. The first time, Android asks you to allow the VPN. Then Android asks if Firewall can send notifications. On a new install, every app starts as Filtered, with tracker blocking and encrypted lookups on. Apps work as before, and Firewall stops trackers.</p>
    <p>The bar at the bottom has four buttons: Home, Apps, Activity and Rules. From each of them, Back goes to Home first. Settings is not in the bar. Open it with the gear at the top right of each section.</p>
    <p>Back from Settings goes to the section that you came from. Apps, Activity and Rules show only their title and the gear. To turn Firewall off, use the switch on Home or the Quick Settings tile.</p>
    <h2>First run</h2>
    <p>The first screens show the two ways to block. With a VPN is free. No VPN with Insider uses Shizuku or root to cut whole apps off inside Android, so the VPN slot stays free. The picture changes with the way that you pick. The How strict screen has a picture for Everyday, Strict and Lockdown.</p>
    <p>No VPN needs Insider. Without Insider, the only button is Get Insider. To continue without Insider, tap With a VPN.</p>
    <p>On the No VPN way, setup has a mandatory Allow the helper step. This step checks for Android 13 or newer. Then it shows Get Shizuku, Start Shizuku and Allow Firewall (or root on a rooted phone). At the end, it shows Switch to No VPN mode and a sheet where you confirm.</p>
    <p>On the VPN way, setup offers Tor if Orbot is on the phone. With Pro, the button shows Set up Tor next. The last screen then opens the Tor through Orbot guided setup. Without Pro, setup offers Unlock with Pro or Skip. Setup does not offer Tor on the No VPN way, because DNS through Tor needs the VPN.</p>
    <h2>Setup guide</h2>
    <p>In Settings, open Setup guide. It lists Turn Firewall on, Pick how strict, encrypted lookups, tracker lists and Keep it running. It checks each step on the phone while you read. No step is a saved tick, so each step stays correct after a restart. Tap a step to do it.</p>
    <p>After a restart or a crash, come back to the page. The page checks again and tells you what changed. Some phones have their own battery setting that Android cannot read. If this phone has one, the page asks you to open it. Choose No restrictions, then tap I set it.</p>
    <h2>Apps: three modes</h2>
    <dl>
      <dt>Filtered</dt><dd>The app works and Firewall stops trackers. Its lookups go through the firewall, so encryption, tracker blocking and your domain rules apply. New apps start in this mode. To change this, choose Blocked in Settings, Protection, New apps.</dd>
      <dt>Not filtered</dt><dd>The firewall does not touch the app. This costs nothing. Use it for an app that has problems.</dd>
      <dt>Blocked</dt><dd>The app cannot go online. When it tries, you get a notice with an Allow button. You get this notice one time in 12 hours for each app, at most. To turn the notice off, open Settings, Protection, New apps.</dd>
    </dl>
    <p>Some apps stay open even when they show Blocked. Their row says Kept open, and their page says why. Firewall keeps open the parts of the phone that calls, downloads and the network need. It also keeps open an app that came with the phone when Blocked is only the default: choose Blocked on its page to block it.</p>
    <p>Google Play services is kept open too, because most apps get their notifications through it. To block it anyway, open its page, choose Blocked and confirm the warning. A preset, Change all or an alert never blocks it.</p>
    <p>Changes apply immediately. An app that runs already can keep the connections that it opened before. To stop them, close the app and open it again.</p>
    <p>Change all sets every app in the list that you see. Undo puts each app back. You can also undo it later in Settings, History and backup, Rule changes. The apps that went online most recently are at the top. Tap the row of an app to open its own page.</p>
    <p>The page of an app shows what the app looked up and which tracker companies it reached. It also shows if those companies got through.</p>
    <h2>Your domain rules</h2>
    <p>Find them in Rules, on the Your domain rules tab. They are a block list and an allow list for ordinary websites. They are separate from the tracker lists. A rule covers the domain and all names under it. If you block google.com, you also block www.google.com and mail.google.com.</p>
    <p>The more specific rule wins, so you can block a domain and allow one name in it. Rules apply immediately, for every app set to Filtered. Names in all scripts work, for example bücher.de. A name can have up to 253 characters.</p>
    <p>Free: You get 3 rules, block and allow together. This is the same if you add them here, from Activity or from the page of an app. Pro: You get as many rules as you want, and wildcards. A star in any other position, as in <code>ads.*</code> or <code>*tracker*</code>, matches any text in its position.</p>
    <h2>Tracker lists</h2>
    <p>Find them in Rules, on the Tracker lists tab. Firewall compares each lookup with known tracker, ad and fingerprinting domains. The bundled list works immediately. With Pro, you can turn on more lists. They are in groups:</p>
    <ul>
      <li>Ads and trackers: general lists, for example from HaGeZi, OISD, 1Hosts, Steven Black and AdGuard.</li>
      <li>Built in by the maker: the trackers of Samsung, Xiaomi, Huawei, Oppo and Realme, Vivo, Amazon, Apple, Microsoft and TikTok.</li>
      <li>Harmful sites: dangerous sites, fake shops and hidden coin miners.</li>
      <li>Topics to keep away: adult sites, gambling and social networks.</li>
      <li>By language: local ads and trackers. These lists hold few names, because most of their rules hide parts of a page, which only a browser can do.</li>
    </ul>
    <p>The switch of a list downloads it and turns it on. Tap the row to open the list. There you can read what it does and which server it comes from. You can also refresh it, view its names or take it out.</p>
    <p>You can also add your own list with its https link. The list can be a hosts file, a plain list of domains or an adblock style list. Firewall downloads the lists one time and keeps them on the phone. The page shows how many names they have and how much memory they use.</p>
    <p>Refresh daily downloads your lists again one time each day. If a download fails, Firewall keeps the copy that you have. Four rows on its card set how it works:</p>
    <ul>
      <li>Off: You refresh the lists manually.</li>
      <li>Wi-Fi only: This is the default. It uses no mobile data.</li>
      <li>Wi-Fi and mobile data: It does not refresh while you roam.</li>
      <li>Any network: It also refreshes while you roam. This can cost more in other countries.</li>
    </ul>
    <p>If a list blocks a name by mistake, undo it with an allow rule in Your domain rules.</p>
    <h2>Encrypted lookups (DNS over HTTPS)</h2>
    <p>Find them in Settings, Protection, DNS, Encrypted lookups. With plain DNS, your network sees each site that you open. DNS over HTTPS encrypts the lookups. Google is free.</p>
    <p>With Pro, you can pick Cloudflare, Quad9 or AdGuard. You can also type the address of any provider. Firewall tries a real lookup before it saves the address. If Firewall cannot reach the provider, it uses the resolver of the network. You always get an answer.</p>
    <p>Your own address also takes a Private DNS hostname, like abc123.dns.nextdns.io from NextDNS, a Control D hostname like p2.freedns.controld.com, or an AdGuard DNS hostname. Firewall turns it into the DNS over HTTPS address of that provider. It tests the address with a real lookup before it saves it.</p>
    <p>Encrypted only is free and off by default. It is a row under Encrypted lookups. Tap the ? button on the page to read what it does.</p>
    <ul>
      <li>Without it, Firewall uses the plain DNS of the network when the provider fails 3 times in a row. It rests 30 seconds, then tries the provider again.</li>
      <li>With it, Firewall refuses the lookups instead. They never go out unencrypted.</li>
      <li>Names that only the local network knows still use the network.</li>
      <li>While the provider does not answer, Home says Lookups are stopped, and the notification says the same. The page says Stopped, with the name of the provider. The Fix link on Home opens Encrypted lookups.</li>
      <li>It ends on its own when the provider answers again.</li>
      <li>With no network at all, like airplane mode, the warning does not show. The provider is not at fault.</li>
    </ul>
    <h2>Forced SafeSearch</h2>
    <p>Find it in Settings, Protection, DNS, Encrypted lookups. Google, Bing and DuckDuckGo always show their SafeSearch results. YouTube runs in Restricted Mode. This applies in every app that the firewall filters.</p>
    <p>If a browser has its own Secure DNS on, it asks its own server and goes around this. Also turn Secure DNS off in the browser. This feature is free.</p>
    <h2>Activity</h2>
    <p>Activity shows these items:</p>
    <ul>
      <li>The number of lookups, how many Firewall stopped, and the share that it encrypted.</li>
      <li>The cause of each stop: a tracker list, your own rules, or a blocked app.</li>
      <li>The chart of the last 24 hours, and the names that Firewall blocked most often.</li>
      <li>The full log, which you can search. Each entry shows the app that made the lookup.</li>
    </ul>
    <p>Tap an entry to block that domain or to always allow it. If Firewall blocked the app itself, the entry offers to allow the app.</p>
    <p>The top of Activity shows a privacy score with a grade. It also shows how many lookups Firewall stopped.</p>
    <p>Pro adds more items:</p>
    <ul>
      <li>The chart of the last 7 days (30 days if you keep a longer history).</li>
      <li>The hours of the day when your phone is most active.</li>
      <li>The apps that make the most lookups, and the tracker companies behind them.</li>
      <li>Countries contacted: This shows where the answers to the lookups of your apps pointed in the last 7 days. Firewall gets this from a table on the phone.</li>
      <li>The addresses that your apps contacted most, and Export CSV.</li>
    </ul>
    <h2>Alerts (Pro)</h2>
    <dl>
      <dt>New apps</dt><dd>This alert tells you when a new app goes online. You can allow or block the app from the notification. If App Lock is on, the notification only opens the app.</dd>
      <dt>New trackers</dt><dd>This alert tells you when an app reaches a tracker company for the first time. For a new app, Firewall has no history. For this reason, it gives that app one day to show its usual companies without alerts.</dd>
    </dl>
    <p>Turn the alerts on in Settings, under Alerts.</p>
    <h2>Daily mobile data cap (Pro)</h2>
    <p>Open the page of an app from the Apps tab and tap Daily mobile data cap. When the app uses that much mobile data in one day, Firewall stops its new connections on mobile data until midnight. Wi-Fi still works. Android counts the data, so Firewall needs Usage access.</p>
    <p>The app takes you to that screen. Caps need Android 10 or newer. A cap cannot stop an app set to Not filtered.</p>
    <h2>DNS Inspector (Pro)</h2>
    <p>Find it in Settings, Tools, DNS Inspector. It shows each lookup as a packet, as Wireshark does. You see who asked, what for, the answer and the raw bytes. Turn on Capture lookups to keep the last 500 lookups in memory. Firewall does not save them.</p>
    <p>Export as pcapng makes a file that opens in Wireshark, with the app name in each packet. Live link for Wireshark sends packets live over adb. No other app can connect.</p>
    <p>Tap a lookup to copy it. You can copy it as a dig command, a DoH curl command, a Wireshark filter or only the domain. Test lookup asks the system and each resolver the same question. It tells you if one of them gives no addresses or a private address. This can be a local override or a hijack.</p>
    <h2>DNS rules and DNS guard (Pro)</h2>
    <p>Find them in Settings, DNS, DNS rules. Use the network's DNS for local names keeps names such as printer.local or router.lan in operation. It also keeps Wi-Fi login pages in operation. With Pro, Block DNS tunnelling refuses very long names and names that look like encoded data. You can also refuse record types such as ANY, TXT, NULL and HTTPS. Activity shows refused lookups as blocked.</p>
    <h2>Kill switch (Pro)</h2>
    <p>Find it in Settings, Protection, How Firewall blocks. The Kill switch row is on that page, under Normal. Usually, Firewall stops a Blocked app because it refuses every name that the app looks up. Some apps go around this, because they connect directly to an address.</p>
    <p>If the Kill switch is on, Android itself cuts a Blocked app off. The app cannot reach the internet. A connection that it has already stops immediately. The Kill switch does not touch Filtered and Not filtered apps. It uses no battery.</p>
    <p>It needs Android 13 or newer and a connection to the system tools of Android. Under the Kill switch switch, choose how to connect. The choices are Connect on this phone, Shizuku, or root if the phone has root. On Android 12 and newer, Connect on this phone has the name Pair on this phone.</p>
    <h2>Pair on this phone</h2>
    <p>Open the gear at the top right of Home, then How Firewall blocks, then Kill switch. Pair on this phone needs no second app.</p>
    <p>On Android 12 and newer, four steps tick themselves when Android confirms them: Developer options on, On Wi-Fi, Tap the pairing code, Connected. To get the code, open Wireless debugging and tap Pair device with pairing code. Open the notification of Firewall and tap the six digits on its number keys. Prefer a keyboard? Tap Use the keyboard.</p>
    <p>On Android 10 and 11, the app cannot pair. The name of the row is Connect on this phone. Do these steps:</p>
    <ol>
      <li>Developer options on: Turn on Developer options.</li>
      <li>Started from a computer: Run adb tcpip 5555 one time after each restart.</li>
      <li>Allow USB debugging: Android asks one time. Tick Always allow from this computer.</li>
      <li>Connected: Firewall has a connection now.</li>
    </ol>
    <p>When the phone connects, the row shows Ready. No VPN mode (Insider) uses the same connection. After a phone restart, turn Wireless debugging on again (Android 12 and newer). On Android 10 and 11, run adb tcpip 5555 again.</p>
    <p>The second way is Shizuku, a free helper app. Shevery, a similar helper, also works. Only the system tools of Android can switch off the internet of another app. Shizuku gives Firewall that one power without root. Turn the switch on.</p>
    <p>The page then shows one step at a time: get Shizuku, start it, allow Firewall. After a phone restart, open Shizuku and tap Start one time. Firewall reminds you. Until then, Blocked works the usual way.</p>
    <p>If you turn the Kill switch or the firewall off, every app gets its connection back. The Kill switch does not cut off some parts of the phone. These are Firewall, Shizuku, the network stack, calls, Settings and the launcher. It cuts off Google Play services only if you blocked it on its page and confirmed the warning. It cuts off an app that came with the phone only if you blocked it yourself. With Shizuku, Firewall can also handle strict Private DNS without the adb command.</p>
    <h2>No VPN mode (Insider)</h2>
    <p>In Settings, Protection, open How Firewall blocks. Pick Normal, Watch only or No VPN. In No VPN mode, Firewall does not start its VPN, so your VPN slot stays free for another VPN app. Shizuku or root and the firewall of Android cut the apps that you Blocked, as the Kill switch does. The Kill switch turns on with No VPN mode. Root works as well as Shizuku.</p>
    <p>In this mode, Self check tells you clearly that it does not use tracker lists, encrypted lookups and Private DNS. It sends no test lookup. Know the limits of this mode. Firewall can cut only whole apps. There is no name filter, no tracker blocking, no domain rules and no Activity log. Watch only, Screen off and DNS guard pause.</p>
    <p>With root, you get more. Turn on Filter lookups on the No VPN page. Then every plain lookup of every app goes through the local resolver of Firewall. Tracker lists and your domain rules work without a VPN.</p>
    <p>Activity lists the latest lookups with the app that made each one. The lists and rules apply to Filtered apps. Firewall does not touch Not filtered apps.</p>
    <p>Some lookups can still go around Firewall. Apps with their own encrypted DNS can do this, for example a browser with secure DNS. Private DNS set to a provider name can also do this. Set Private DNS to Automatic. If Firewall stops, it removes the redirect in a few seconds, so lookups continue to work.</p>
    <p>The Allow the helper step in setup, or the page itself, shows one step at a time. The steps are Android 13 or newer, Get Shizuku, Start Shizuku and Allow Firewall (or root on a rooted phone). The last step is Switch to No VPN mode. It asks you to confirm before it starts.</p>
    <p>After a phone restart, Firewall blocks nothing until you open Shizuku and tap Start again. Firewall shows "No VPN mode paused" with a Fix button and sends a reminder. When Shizuku runs, the cut comes back automatically. You can switch back to Normal at any time. The VPN then comes back.</p>
    <h2>DNS through Tor (Pro)</h2>
    <p>Usually, your encrypted lookups go to the provider that you picked. The provider sees which phone asks. With DNS through Tor, the lookups go through Orbot, the free Tor app. The provider then sees Tor and not you.</p>
    <p>This hides your identity from your DNS provider and your network. It does not hide the connections that your apps make themselves. The first lookups can take some seconds while Tor builds a circuit.</p>
    <p>Set it up one time, in this sequence. The Pro tour, on the Pro and Insider page in Settings, shows each step. It ticks a step only when your phone proves it.</p>
    <ol>
      <li>Install Orbot from Google Play (F-Droid also has it).</li>
      <li>Open Orbot, then its Settings, General, and turn on Power User Mode. This is important. Without it, Orbot takes the one VPN slot of the phone and Firewall stops.</li>
      <li>In the same General settings, turn on Start Orbot on Boot. Then Orbot starts again after a restart.</li>
      <li>On the Orbot start screen, keep the transport on Direct Connection (or Smart Connect). Tap Connect and wait for Connected.</li>
      <li>In Orbot 17.9, with Power User Mode on, Connect first asks to set alarms and to run in the background. Allow both.</li>
      <li>In Firewall, make sure that Encrypted lookups is on. Then open Settings, DNS, DNS rules and turn on Send encrypted lookups through Tor. The guided setup is Tor through Orbot, in the same DNS group.</li>
    </ol>
    <p>Refuse lookups if Tor is down sets what Firewall does when Orbot stops. If it is on, Firewall answers no lookup until Orbot comes back. Then no lookup goes to your provider without Tor. If it is off, Firewall uses the usual encrypted path. Check Orbot on the same page tells you if Firewall can reach Tor. If Orbot does not run, the Pro tour shows an amber mark and tells you what to do.</p>
    <p>In Android settings, also set the battery of Orbot to Unrestricted, so that Android does not stop it. Firewall asks Android which app holds the Tor port. Firewall does not send lookups to an app that is not Orbot or Tor Browser.</p>
    <h2>Wi-Fi, mobile data and roaming</h2>
    <p>Open an app from the Apps list. Under Can connect on, there are three tiles: Wi-Fi, Mobile data and Roaming. Tap one to block or allow the app on that network. If you block an app on mobile data, the Apps list shows Wi-Fi only for it.</p>
    <p>Mobile data includes roaming. If you block an app on mobile data, it stays blocked while you roam. The rule works for Filtered and Not filtered apps. This feature is free.</p>
    <h2>Data used</h2>
    <p>Firewall can show how much data each app used. This is the same count that Android keeps in its own data usage settings. Firewall needs Usage access for it. Allow it from the app sheet with Allow usage access (Android 10 or newer).</p>
    <p>Then the Apps list shows the data of each app today, and it can sort by Most data. The app sheet shows Today, 7 days and 30 days. For each period, it shows data downloaded, data uploaded, Wi-Fi against mobile data, and a chart of the day. Change all is now in the sort menu. This feature is free.</p>
    <h2>Screen off</h2>
    <p>Find it in Settings, Protection, Screen off. If Block with screen off is on, apps cannot go online while you do not use the phone. It starts 1 minute after the screen goes off. A quick look at the clock does not start it. It stops immediately when the screen comes on.</p>
    <p>The apps under Stay online continue to work. These are your phone app, your messages app and Google Play services. Google Play services carries the notifications for every app. To add music or a messenger, tap Add an app. This feature is free.</p>
    <h2>History</h2>
    <p>Firewall keeps the log on your phone for 7 days. With Pro, you can keep it for 30 or 90 days. Set this in Settings, History and backup, History. A longer history uses more storage.</p>
    <h2>Automation (Insider)</h2>
    <p>Find it in Settings, Tools, Automation. With it, Tasker, MacroDroid or a shell script can set the mode of one app. For example, it can set an app to Blocked while you are at work.</p>
    <p>Turn on Allow automation. Firewall then shows a secret token. Each request must have this token. Firewall ignores a request with an incorrect token.</p>
    <p>Copy token and Copy the example with your token give you a command to paste into your automation app. Make a new token stops the old token immediately. The page also shows the last request and its result.</p>
    <p>A request can only set the mode of an app (Blocked, Filtered or Not filtered). It cannot read your log, change your rules or turn the firewall off. Automation is part of Insider. It was part of Pro until 1.77, so Pro alone does not unlock it now.</p>
    <h2>Open doors (Insider)</h2>
    <p>Find it in Settings, Tools, Open doors. It shows which apps on this phone accept connections from your Wi-Fi. It also shows who each app talks to now. It reads the socket tables of Android through Shizuku, a free helper app. While the page stays open, it reads them again every 2 seconds. Nothing goes off the phone, and Firewall looks up no name.</p>
    <p>The Listening on your Wi-Fi list shows the open ports that another device on the same Wi-Fi can try to connect to. Firewall shows risky ports in red, with a line that tells you why. Risky ports are Android debugging, Telnet, FTP, file sharing, screen sharing, a remote login, a proxy or a database. The Talking right now list shows live connections as numbers. Open doors is part of Insider. It was part of Pro until 1.77, so Pro alone does not unlock it now.</p>
    <h2>Insights (Insider)</h2>
    <p>Find it in Settings, Tools, Insights. It shows what your log tells about the last 7, 30 or 90 days, up to the history that you keep. It shows these items:</p>
    <ul>
      <li>The apps that talk most, and their share of trackers.</li>
      <li>The names that Firewall stopped most often, and the tracker companies.</li>
      <li>Activity at night, a map of the week by hour, and the trend against the period before.</li>
      <li>Data for each app (this needs Usage access).</li>
      <li>New names, reasons and the mix of protocols.</li>
      <li>How fast answers come each day, and streaks.</li>
    </ul>
    <p>You can export it as CSV. Firewall calculates all of it on this phone from the log. Nothing goes off the phone.</p>
    <h2>Settings</h2>
    <p>Settings opens from the gear at the top right of each section. Back goes to the section that you came from. From top to bottom, it lists: Setup guide; Look (Look, Language); Protection (How Firewall blocks, Screen off, New apps, DNS, Tools); Lock, alerts and backup (App Lock, Alerts, Weekly summary, History and backup, Widgets and tiles); Pro (Pro and Insider, More apps); Privacy; Help and feedback; and About Firewall.</p>
    <p>Some rows open a small page with related rows:</p>
    <ul>
      <li>DNS has Encrypted lookups, DNS rules, DNS through Tor and Tor through Orbot.</li>
      <li>Tools has DNS Inspector, Open doors, Insights and Automation.</li>
      <li>History and backup has Rule changes, History, and Backup and restore.</li>
    </ul>
    <p>Tracker lists and Your domain rules are not in Settings. They are the two tabs of Rules in the bar.</p>
    <dl>
      <dt>Look</dt><dd>Pick Follow the phone, Light, Dark or Black. Black uses true black backgrounds, which save power on OLED screens.</dd>
      <dt>New apps</dt><dd>This row is under Protection. It sets if a new app starts as Filtered or Blocked. It also sets if a blocked app that tries to go online shows a notice with Allow.</dd>
      <dt>App Lock</dt><dd>App Lock asks for a passcode before the app opens. Then a person who holds your phone cannot change your rules. You can use letters, digits and symbols. App Lock locks again each time you leave Firewall, also after a restore, a Google Play sheet or a pairing step. Drawers that were open close, and nothing under the lock can be reached. In the next update, the row Fingerprint or screen lock lets the fingerprint or the screen lock of the phone open the app too. It shows only when the phone has a screen lock, and the passcode always works.</dd>
      <dt>Weekly summary (Pro)</dt><dd>This row is in the group Lock, alerts and backup. One time each week, a notification shows what the firewall stopped. It also shows which tracker companies your apps tried to reach.</dd>
      <dt>Rule changes</dt><dd>This row is under History and backup. It lists what you changed in the rules, newest first, by day: an app that you set to another mode, a preset, what new apps start as, a domain rule and a restored backup. Tap a line to see what it did. Undo puts it back, also days later and after a restart. Undo leaves alone each rule that you changed again later. Search finds a change by the name of an app or a domain. The list keeps the last 300 changes for at most 90 days, only on this phone. It does not list switches such as Tracker blocking or Encrypted lookups. Clear the list empties it, and your rules stay.</dd>
      <dt>Backup and restore</dt><dd>This row is under History and backup. It saves the mode of each app, your domain rules and the tracker lists that you downloaded. It also saves your tracker and encryption settings and your own DNS address (Pro). The file is plain JSON. It does not include your passcode, your activity or your counters. Restore it on this phone or on another phone. In the next update, Export rules as a text file writes the same rules as plain lines that you can read, with no logs, no counters and no own DNS address, and Restore reads that file too. A part that the file leaves out stays as it is on the phone.</dd>
      <dt>Privacy</dt><dd>This row opens its own page. The page shows the promises of Firewall: no ads, no tracking, no analytics, no account, no AI. Then it shows each permission that Firewall asks for, and why. Firewall does not ask for location, contacts, camera or microphone.</dd>
      <dt>Add to Quick Settings</dt><dd>This row is on the Widgets and tiles page. Android asks you to confirm. Then the Firewall tile turns the firewall on or off from the swipe down panel. Under its name, the tile shows its state. Two more tiles, Watch only and Kill switch (Pro), are on the same page. In No VPN mode, the tile does not touch the VPN place of another app. Before Android 13, the page shows the manual procedure: Swipe down two times, tap the pencil and move Firewall into your tiles.</dd>
      <dt>Add the controls widget</dt><dd>This row is on the Widgets and tiles page. It adds a Firewall controls widget with keys for Protection, Watch only and the Kill switch. Watch only and the Kill switch are part of Pro.</dd>
      <dt>Add the Stopped today widget</dt><dd>This row is on the Widgets and tiles page. The widget lists the apps that Firewall stopped most today.</dd>
      <dt>Add the widget</dt><dd>This row is on the Widgets and tiles page. It puts the Firewall status widget on your home screen. The widget shows a ring for the share of lookups that Firewall stopped today, with the count in the ring. It has one key to turn the firewall on or off. If your launcher cannot add it from here, touch and hold an empty area on the home screen. Then tap Widgets and pick Firewall.</dd>
      <dt>About Firewall</dt><dd>This is the last row. It opens its own page with the version and the credits.</dd>
      <dt>Self check</dt><dd><p>This is the first row in Help and feedback. It has one row for each thing that can stop Firewall. The rows are: if it runs (or Watch only, or No VPN mode), the VPN permission, another VPN that holds the slot, notifications, battery saving, the tracker lists, encrypted lookups, Private DNS and the Kill switch. The tracker lists row also shows the age of the newest downloaded list. Each row has a tick, a ban sign or an info sign.</p><p>It sends only one test lookup of example.com to your own DNS over HTTPS provider. It does this only if encrypted lookups are on and Tor does not carry them. Copy result puts the rows on the clipboard for a support email. The result has no domain, no app name and no address that you looked up.</p></dd>
      <dt>Help and feedback</dt><dd>This row opens its own page. The page has Self check, links to this guide and to the form where you report a bug or ask for a feature, and Share debug bundle. The bundle is free. It holds versions, settings, counters and recent events, with no domains and no app names.</dd>
      <dt>Pro and Insider</dt><dd><p>This is one page with the Pro row, the Insider plate and the Pro tour. If Firewall helps you, you can support it.</p><p>Insider is an optional subscription, 0.99 a month through Google Play. It pays for bug fixes and new tracker lists. Insiders get Automation, Open doors, No VPN mode and Insights. They get new features before all other users. Each new feature opens to all users on a set date.</p><p>We read their bug reports and ideas first. They get an Insider mark in About with their date.</p><p>Automation and Open doors were part of Pro and moved to Insider in 1.77. No VPN mode moved in 1.78. Apart from those three, no free or Pro feature moves to Insider. After you subscribe, the row says thank you and opens Google Play. You can cancel there at any time.</p><p>Insider Lifetime is a second way to get Insider. It is one payment of 29.99 on Google Play. It unlocks Insider and Pro for good. It is not a subscription, so there is nothing to cancel.</p></dd>
      <dt>About</dt><dd>This page shows your version. It also tells you that Firewall has no server of its own.</dd>
    </dl>
    <h2>Always on</h2>
    <p>Firewall starts again after a reboot and after an app update. The Quick Settings tile switches it from the notification shade, and it obeys App Lock. The protection notification has the buttons Turn off, Watch only, Resume blocking and Open. It hides host names on the lock screen. The Firewall status widget shows if protection is on and what Firewall stopped today.</p>
    <p>Firewall does not tell you that it protects you when it does not. If Private DNS sends lookups directly to its provider, Home, the notification and the widget show Not filtering. Tap to fix it. If Android stops the firewall and it cannot start again, the switch goes off. A Firewall stopped notice asks you to turn it on again.</p>
    <h2>Requests from other apps</h2>
    <p>Netglow, our network scanner, has no VPN of its own, so it asks Firewall. Any app can ask Firewall to block an app. Firewall shows its own dialog first. Nothing changes until you say yes. A request can only block. It cannot allow an app again.</p>
    <p>To change it back, open Apps. While the firewall runs, Netglow can read the connection log, but it cannot change it. No other app can read the log. Firewall identifies Netglow by its name and its Google Play signature.</p>
    <h2>Languages and big screens</h2>
    <p>Firewall speaks English, German, Spanish, French, Hindi, Indonesian, Japanese, Korean, Brazilian Portuguese, Russian and Turkish. It follows the phone. You can also pick a language for Firewall only, in Settings, Language in the app. Android's settings, Apps, Firewall, Language also works.</p>
    <p>Through Google Play, Firewall also speaks Czech, Dutch, Greek, Hungarian, Italian, Polish, Romanian, Swedish, Thai, Ukrainian, Vietnamese and Simplified Chinese. Greek, Cyrillic, Vietnamese and other accented letters show in the own fonts of the app. On a tablet, it uses two columns.</p>
    <h2>Firewall Pro</h2>
    <p>Pro is one payment on Google Play. There is no subscription and no account. Pro stays with your Google account. If you used Firewall before Pro was available, you get Pro free.</p>
    </article>'''

FAQ = '''    <p class="kicker">Questions</p>
    <h1>Questions and fixes</h1>
    <article>
    <h2>Does Firewall cover my work profile?</h2>
    <p>In VPN mode, Firewall does not cover a work profile or another user on the phone. Self check and the Apps legend tell you when one exists.</p>
    <h2>Can I block Google Play services?</h2>
    <p>Yes, since 1.148. Open Google Play services on the Apps tab, choose Blocked and confirm the warning. Most apps then get no notifications and cannot sign in until you allow it again. If its row says Kept open, choose Blocked on its page once more.</p>
    <h2>Does Firewall block Wi-Fi calling?</h2>
    <p>No. Firewall protects the Wi-Fi calling and VoLTE parts of Qualcomm, Samsung and MediaTek phones, so calls keep working.</p>
    <h2>An app or a site stopped working</h2>
    <p>Open Activity and find its lookups that show as stopped. If you blocked the app itself, tap the entry and pick Allow. You can also tap Allow on the notice. If the app is not blocked, pick always allow for that name. You can also set the app to Filtered or Not filtered on the Apps tab. If a tracker list blocked a name that the app needs, add an allow rule in Rules, on the Your domain rules tab.</p>
    <p>Did it work before you changed something? Open Settings, History and backup, Rule changes, tap the change and tap Undo.</p>
    <h2>I blocked an app, but it still works</h2>
    <p>Close the app and open it again. An app that runs already can keep the connections that it opened before. A firewall that works on names cannot stop an app that connects directly to an address without a name lookup. With Pro, the Kill switch also stops these apps. It needs Android 13 or newer, and a connection on this phone or with Shizuku.</p>
    <h2>It says lookups are stopped</h2>
    <p>Home says Lookups are stopped. Your DNS provider does not answer. You turned on Encrypted only, so Firewall refuses lookups instead of sending them in plain text. The notification says the same.</p>
    <ol><li>Wait a moment. It ends on its own when the provider answers again.</li><li>Check that the provider works, on its site or on another network.</li><li>Tap Fix on Home and pick another provider.</li><li>Or turn Encrypted only off under Settings, Protection, DNS, Encrypted lookups. Firewall then uses the plain DNS of the network when the provider fails.</li></ol>
    <h2>It says Private DNS is in the way</h2>
    <p>If you set Private DNS to a provider, Android sends each lookup directly to that provider. Then the firewall does not see the lookups. Tap the warning. Firewall can set Private DNS to Automatic while it runs. When you turn Firewall off, it puts your setting back.</p>
    <p>You can also set it to Automatic or Off yourself, under Network and internet. Turn on DNS over HTTPS in Firewall to keep lookups encrypted.</p>
    <h2>The firewall turned itself off</h2>
    <p>Android allows one VPN at a time. If you start another VPN app, Firewall stops. After you stop the other app, switch Firewall on again. If Android stopped Firewall, a Firewall stopped notice tells you. Tap the notice to turn the firewall on again.</p>
    <h2>Home says Not filtering</h2>
    <p>You set Private DNS to a provider, so lookups go past the firewall. Tap the warning. Let Firewall move Private DNS aside while it runs.</p>
    <h2>I am uninstalling Firewall</h2>
    <p>Turn the firewall off first, so that it puts your Private DNS setting back. If you uninstall it while it runs, set Private DNS back yourself under Network and internet.</p>
    <h2>Another app asked me to block an app</h2>
    <p>Apps such as Netglow can ask Firewall to block an app. Firewall asks you in its own dialog. A request cannot unblock an app. If you say no, nothing changes.</p>
    <h2>Do I still need Shizuku?</h2>
    <p>No. Shizuku is now one of three ways to connect. On Android 12 and newer, Firewall can pair wireless debugging itself, with no second app. On Android 10 and 11, it connects after you run adb tcpip 5555 from a computer.</p>
    <p>Root also works, if the phone has root. Pick one way under Settings, How Firewall blocks, Kill switch. The Kill switch needs Android 13 or newer and Pro. No VPN mode (Insider) uses the same connection.</p>
    <h2>Does it drain the battery?</h2>
    <p>Very little. Only the names that your phone looks up go through the app. Your traffic does not go through it.</p>
    <h2>The data cap shows no data used</h2>
    <p>Firewall needs Usage access to read the data counts of Android. Open the page of the app and tap the cap row. Follow the button to Usage access. Then turn Firewall on in that list. Caps count only mobile data.</p>
    <h2>I bought Pro on another phone</h2>
    <p>Sign in to Google Play with the same account and open Firewall. Pro comes back automatically.</p>

    <h2>What is Insider?</h2>
    <p>Insider is an optional subscription, 0.99 USD or EUR a month, for users who want to help more. It pays for bug fixes and new tracker lists. Insiders get Automation, Open doors and No VPN mode. They get new features before all other users. Each new feature opens to all users on a set date. We read their bug reports and ideas first.</p>
    <p>Insiders get an Insider mark in About with their date. Automation and Open doors were part of Pro and moved to Insider in 1.77. No VPN mode moved in 1.78. Apart from those three, no free or Pro feature moves to Insider. Find it in Settings, on the Pro and Insider page. You can cancel at any time in Google Play.</p>
    <p>Insider Lifetime is the one time option: one payment of 29.99 on Google Play. It unlocks Insider and Pro for good. It is not a subscription.</p>
    <h2>Does Firewall send my data anywhere?</h2>
    <p>No. There is no account, no analytics and no server of ours. Lookups that you allow go to the DNS provider that you chose, as they do without the app. Read the <a href="privacy.html">privacy policy</a>.</p>
    </article>'''

COOKBOOK = '''    <p class="kicker">Cookbook</p>
    <h1>Short recipes</h1>
    <p>Each recipe needs only some taps. Each recipe starts from the bar at the bottom: Home, Apps, Activity and Rules. Settings is the gear at the top right.</p>
    <article>
    <h2>Stop trackers, keep the app working</h2>
    <ol><li>Open Apps and tap the app.</li><li>Pick Filtered.</li><li>Close the app and open it again.</li></ol>
    <p>The app works as before. Activity shows each tracker that the app tried to reach.</p>
    <h2>Use NextDNS or Control D</h2>
    <p>This needs Pro.</p>
    <ol><li>Open Settings, then DNS, then Encrypted lookups.</li><li>Tap DNS provider and pick Your own address.</li><li>Paste the Private DNS hostname, or the DNS over HTTPS address, from the site of the provider.</li><li>Tap Test and save.</li><li>Optional: turn on Encrypted only, so lookups never go out unencrypted.</li></ol>
    <p>Keep Private DNS in Android on Off or Automatic.</p>
    <h2>Keep an app off mobile data</h2>
    <ol><li>Open Apps and tap the app.</li><li>Under Can connect on, tap Mobile data to block it there.</li></ol>
    <p>The list then shows Wi-Fi only for that app. Mobile data includes roaming.</p>
    <h2>Block a site in every app</h2>
    <ol><li>Open Rules, then the Your domain rules tab.</li><li>Add the domain to the block list, for example example.com.</li></ol>
    <p>The rule covers www.example.com and all other names under it. It applies to every app set to Filtered.</p>
    <h2>Undo a rule from yesterday</h2>
    <ol><li>Open Settings, History and backup, Rule changes.</li><li>Find the line, for example Gmail, Blocked.</li><li>Tap the line, then tap Undo.</li></ol>
    <h2>Safe search for a child's phone</h2>
    <ol><li>Open Settings, DNS, Encrypted lookups.</li><li>Turn on Forced SafeSearch.</li><li>In the browser, turn off its own Secure DNS.</li><li>Turn on App Lock in Settings, so that nobody can change the setting.</li></ol>
    <h2>Quiet nights</h2>
    <ol><li>Open Settings, Screen off.</li><li>Turn on Block with screen off.</li><li>Under Stay online, add the apps that can send you messages, for example your messenger.</li></ol>
    <p>It starts one minute after the screen goes off. Calls, messages and Google Play services continue to work.</p>
    <h2>A daily mobile data cap (Pro)</h2>
    <ol><li>Open Apps and tap the app.</li><li>Tap Daily mobile data cap and pick an amount.</li><li>When Firewall asks, allow Usage access.</li></ol>
    <h2>Cut an app off completely (Pro)</h2>
    <ol><li>Set the app to Blocked.</li><li>Open Settings, How Firewall blocks, and turn on the Kill switch under Normal.</li><li>Pick how to connect: Pair on this phone, Shizuku or root.</li><li>Follow the steps.</li></ol>
    <p>It needs Android 13 or newer. After a restart, connect again. Use the Pair on this phone recipes below, or open Shizuku and tap Start.</p>
    <h2>Pair on this phone, Android 12 or newer</h2>
    <ol><li>Tap the gear at the top right of Home, then How Firewall blocks, then Kill switch.</li><li>Pick Pair on this phone. Four steps tick themselves: Developer options on, On Wi-Fi, Tap the pairing code, Connected.</li><li>Open Wireless debugging and tap Pair device with pairing code.</li><li>Open the notification of Firewall and tap the six digits on its number keys. Prefer a keyboard? Tap Use the keyboard.</li></ol>
    <p>You do not need a second app. After a restart, turn Wireless debugging on again.</p>
    <h2>Connect on this phone, Android 10 and 11</h2>
    <ol><li>Tap the gear at the top right of Home, then How Firewall blocks, then Kill switch, and pick Connect on this phone.</li><li>Turn Developer options and USB debugging on.</li><li>Plug the phone into a computer and run adb tcpip 5555.</li><li>When Android asks to allow USB debugging, tick Always allow from this computer and tap Allow.</li></ol>
    <p>When the phone connects, the row shows Ready. After each restart, run adb tcpip 5555 again.</p>
    <h2>Send lookups through Tor (Pro)</h2>
    <ol><li>Install Orbot.</li><li>Open its Settings, General. Turn on Power User Mode and Start Orbot on Boot.</li><li>Tap Connect in Orbot and wait for Connected.</li><li>In Orbot 17.9, Connect first asks to set alarms and to run in the background. Allow both.</li><li>In Firewall, turn on Encrypted lookups.</li><li>Open Settings, DNS, DNS rules and turn on Send encrypted lookups through Tor.</li></ol>
    <p>The Pro tour, on the Pro and Insider page in Settings, checks each step for you.</p>
    <h2>Your rules on a new phone</h2>
    <ol><li>On the old phone, open Settings, History and backup, Backup and restore, and save a backup.</li><li>Copy the file to the new phone.</li><li>On the new phone, open Settings, History and backup, Backup and restore, Restore from file. The text file from Export rules as a text file works the same way (next update).</li></ol>
    <p>The backup does not include your passcode and your activity.</p>
    <h2>Get Insider Lifetime</h2>
    <ol><li>Open Settings, then Pro and Insider.</li><li>Tap Insider Lifetime.</li><li>Google Play shows the price, 29.99. Confirm in Google Play.</li></ol>
    <p>It is one payment, not a subscription. It unlocks Insider and Pro for good, so there is nothing to cancel.</p>
    <h2>Support Firewall monthly</h2>
    <ol><li>Open Settings, then Pro and Insider.</li><li>Tap Insider.</li><li>Google Play shows the price and how to cancel. Confirm in Google Play.</li></ol>
    <p>This is optional. Insiders get Automation, Open doors and No VPN mode. They get new features first, and we read their requests first. To manage or cancel the subscription, tap the row again.</p>
    </article>'''

RUNBOOK = '''    <p class="kicker">Runbook</p>
    <h1>When something goes wrong</h1>
    <p>This page shows the problem that you see, its cause, and the taps that fix it. You can find more answers in the <a href="faq.html">questions</a>.</p>
    <article>
    <h2>A work profile or another user is not covered</h2>
    <p>In VPN mode, Android does not send the lookups of a work profile or another user through Firewall.</p>
    <ol><li>Open Self check or the Apps legend. It says when a profile or user is not covered.</li><li>Set the rules in the profile or user that you want to filter.</li></ol>
    <h2>An app or a site stopped working</h2>
    <p>Firewall stopped something that the app needs: the app itself, a tracker list, or one of your rules.</p>
    <ol><li>Open Activity and find its lookups marked as stopped.</li><li>Tap one and pick Always allow, or Allow for a blocked app.</li><li>If the app still does not work, set it to Not filtered on the Apps tab.</li><li>Close the app and open it again.</li></ol>
    <p>If it worked before you changed a rule, open Settings, History and backup, Rule changes, and undo that change.</p>
    <h2>Firewall turned itself off</h2>
    <p>Android allows one VPN at a time, so another VPN app stops Firewall. Some phones also stop apps in the background to save battery.</p>
    <ol><li>Switch Firewall on again from Home or the Quick Settings tile.</li><li>Open Android settings, Apps, Firewall, Battery and pick Unrestricted.</li><li>Open Network and internet, VPN, Firewall and turn on Always on VPN.</li></ol>
    <h2>Nothing shows in Activity, or Home says Not filtering</h2>
    <p>If you set Private DNS to a provider, Android sends lookups directly to that provider. Firewall does not see them.</p>
    <ol><li>Tap the Private DNS warning on Home.</li><li>Let Firewall set it to Automatic while it runs. You can also set it yourself under Network and internet.</li></ol>
    <h2>Lookups are stopped</h2>
    <p>Encrypted only is on and your DNS provider does not answer. Firewall refuses lookups so that none go out in plain text.</p>
    <ol><li>Wait a moment. It ends on its own when the provider answers again.</li><li>Check that the provider works, on its site or on another network.</li><li>Tap Fix on Home to open Encrypted lookups and pick another provider.</li><li>Or turn Encrypted only off. Firewall then uses the plain DNS of the network when the provider fails.</li></ol>
    <h2>A blocked app still gets online</h2>
    <p>The app had a connection already, or it connects directly to an address without a lookup.</p>
    <ol><li>Close the app and open it again.</li><li>With Pro, turn on the Kill switch. It needs Android 13 or newer, and a connection on this phone or with Shizuku.</li></ol>
    <h2>The Kill switch stopped after a restart</h2>
    <p>After each restart, you must connect again. Firewall reminds you. If you use Shizuku, open Shizuku and tap Start. If you paired on this phone (Android 12 or newer), turn Wireless debugging on again. On Android 10 and 11, run adb tcpip 5555 from a computer again.</p>
    <ol><li>Open Settings, How Firewall blocks, Kill switch and find the row for your way to connect.</li><li>Turn on each item that the row asks for, until it shows Ready.</li></ol>
    <p>Until then, Blocked works the usual way.</p>
    <h2>Firewall rejects the pairing code</h2>
    <p>The six digit code works only while the Pair device with pairing code box stays open on the phone. The code changes each time that the box opens.</p>
    <ol><li>Open Wireless debugging and tap Pair device with pairing code. Keep that box open.</li><li>Pull down the notification of Firewall. Tap the six digits that show now on its number keys. Prefer a keyboard? Tap Use the keyboard.</li><li>If Firewall still refuses the code, close the box and open it again to get a new code.</li><li>Tap the new code.</li></ol>
    <p>If the keyboard does not react in the notification, use the number keys in the notification. They need no keyboard.</p>
    <p>The phone must be on Wi-Fi. Any Wi-Fi works, with or without internet.</p>
    <h2>A pairing step is stuck after a restart</h2>
    <p>Wireless debugging switches off when the phone restarts. Then the steps wait again.</p>
    <ol><li>Open Settings, How Firewall blocks, Kill switch and tap Pair on this phone.</li><li>Turn Developer options and Wireless debugging on again.</li><li>Connect to Wi-Fi.</li><li>If the pairing step asks for a code, pair again. The last step ticks when the phone connects.</li></ol>
    <h2>Android 10 or 11 asks to allow USB debugging</h2>
    <p>This is the last step on Android 10 and 11. Android asks once for Firewall.</p>
    <ol><li>Tick Always allow from this computer, then tap Allow.</li><li>If no question shows, run adb tcpip 5555 from a computer again. Run it one time after each restart.</li></ol>
    <p>Firewall connects in a few seconds after you allow it. Then the row shows Ready.</p>
    <h2>The Tor row says Orbot is not running</h2>
    <p>If Start Orbot on Boot is off, Orbot stops when the phone restarts. If Refuse lookups if Tor is down is on, Firewall answers no name until Orbot comes back.</p>
    <ol><li>Open Orbot and tap Connect, then wait for Connected.</li><li>In Orbot, open Settings, General. Turn on Power User Mode and Start Orbot on Boot.</li><li>In Orbot 17.9, Connect first asks to set alarms and to run in the background. Allow both.</li><li>If Firewall stops when Orbot connects, Power User Mode is off. Orbot then uses the VPN slot.</li></ol>
    <h2>Data used or a cap shows nothing</h2>
    <p>Firewall reads the data counts of Android. For this, it needs Usage access.</p>
    <ol><li>Open the page of the app and tap Allow usage access.</li><li>In the Android list, turn Firewall on.</li></ol>
    <h2>A tracker list will not download</h2>
    <p>The server of the list is slow or not available. Or the phone does not have sufficient memory for very big lists.</p>
    <ol><li>Open Rules, on the Tracker lists tab, and tap Refresh on that list.</li><li>If it still fails, remove one of the biggest lists. The page shows the memory that each list uses.</li></ol>
    <h2>Forgot the App Lock passcode</h2>
    <p>The passcode stays only on the phone. Nobody can read it, and we cannot read it.</p>
    <ol><li>Open Android settings, Apps, Firewall, Storage and tap Clear storage.</li><li>Open Firewall and restore your last backup.</li></ol>
    <h2>Pro is missing on a new phone</h2>
    <ol><li>Sign in to Google Play with the account that bought it.</li><li>Open Firewall. Pro comes back automatically.</li></ol>
    <h2>The subscription will not start</h2>
    <p>Insider runs through the Google Play app. Some phones cannot reach it. The cause can be a copy of Firewall from outside Google Play, an old Play Store, or no account on the phone.</p>
    <ol><li>Open the Play Store one time and make sure that you are signed in.</li><li>Update Firewall and the Play Store.</li><li>Try the row again in Settings, on the Pro and Insider page.</li></ol>
    <p>Insider Lifetime is not a subscription. If it will not start, the same steps apply.</p>
    <p>To cancel, tap the same row. You can also open Play Store, your profile, Payments and subscriptions.</p>
    </article>'''

REPORT = f'''    <p class="kicker">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p>Did you find a problem, or do you have an idea? Tell us on GitHub. You need only a free GitHub account.</p>
    <div class="grid">
      <div class="card"><h3>Bug report</h3><p>Something does not work, looks incorrect or crashes.</p><p class="go"><a class="btn main" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></p></div>
      <div class="card"><h3>Feature request</h3><p>Tell us what you want Firewall to do.</p><p class="go"><a class="btn" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></p></div>
    </div>
    <p id="insider" hidden><b>Insider:</b> We read your request first. The title starts with [insider], so we see it easily.</p>
    <script>
    document.addEventListener('DOMContentLoaded',function(){{if(!/[?&]insider=1(&|$)/.test(location.search))return;
    var n=document.getElementById('insider');if(n)n.hidden=false;
    document.querySelectorAll('a[href*="/issues/new"]').forEach(function(a){{var t=/feature_request/.test(a.href)?'[insider] [idea] ':'[insider] [bug] ';a.href+='&title='+encodeURIComponent(t)}});
    document.querySelectorAll('a[href^="mailto:"]').forEach(function(a){{a.href+=(a.href.indexOf('?')<0?'?':'&')+'subject='+encodeURIComponent('Insider: ')}})}});
    </script>
    <article>
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your problem is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="faq.html">questions and fixes</a>.</li>
      <li>Put one problem in each report. Then we can fix it faster.</li>
    </ul>
    <h2>What helps</h2>
    <dl>
      <dt>App version</dt><dd>Open Firewall, Settings, About Firewall. The version is at the bottom.</dd>
      <dt>Phone model and Android version</dt><dd>Open Android settings, About phone.</dd>
      <dt>Which screen</dt><dd>Tell us the screen. For example: Home, Apps, Activity, a Rules tab such as Tracker lists or Your domain rules, a Settings page or the page of an app. It can also be the tile, the widget or a notification.</dd>
      <dt>The app and the domain</dt><dd>Tell us which app has the problem. From Activity, give the name that it looked up.</dd>
      <dt>Steps</dt><dd>Tell us what you did. Write one step on each line.</dd>
    </dl>
    <p>Issues on GitHub are public. Your activity log shows which sites you visit. Crop your screenshots and remove all private data.</p>
    <h2>Other ways</h2>
    <p>If you do not want to use GitHub, write to support@zanoski.com (<a href="mailto:support@zanoski.com">write an email</a>).</p>
    </article>'''

bad = 0
PARTS = pathlib.Path(__file__).parent / 'parts'
ALL = list(zip(PAGES,
        [HOME_DESC,
         'How to use Firewall: app modes, domain rules, tracker lists, encrypted lookups, activity, alerts, data caps and settings.',
         'Short Firewall recipes: stop trackers, keep an app off mobile data, safe search, quiet nights, data caps and more.',
         'What to do when something in Firewall goes wrong: a broken app, the VPN stops, Activity is empty, the Kill switch, Pro and the subscription.',
         'Answers to frequent questions about Firewall.', 'How to report a Firewall bug or ask for a feature.'],
        [INDEX, GUIDE, COOKBOOK, RUNBOOK, FAQ, REPORT]))
ALL += [((f, t), d, (PARTS / f).read_text().replace('{PLAY}', PLAY)) for f, t, d in EXTRA]
for (file, title), desc, body in ALL:
    html = shell(file, title, desc, body)
    text = re.sub(r'<[^>]+>', ' ', html)
    for m in re.finditer(r'\s[-–—]\s|–|—', text):
        bad += 1; print(file, 'dash near', text[max(0, m.start() - 30):m.end() + 30].replace('\n', ' '))
    (ROOT / file).write_text(html)
    print('built', file)
pages = [f for f, _ in PAGES] + [f for f, _, _ in EXTRA]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE if f == "index.html" else SITE + f}</loc></url>\n' for f in pages) + '</urlset>\n'
(ROOT / 'sitemap.xml').write_text(sm)
sys.exit(1 if bad else 0)
