+++
title = 'Privacy policy'
description = 'How StokeRanker handles information in the app, the web app, and this website.'
effective = '30 December 2026'
+++

StokeRanker is an independent, non-commercial surf forecasting project run by Robert (Rob) McLeay (“we” below). This policy covers the iPhone and iPad app, the Apple Watch app, the StokeRanker web app, and stokeranker.com. Privacy questions: [privacy@stokeranker.com](mailto:privacy@stokeranker.com).

## In short

- No accounts, no advertising, and no third-party analytics in the iPhone, iPad, Watch, or web app. This website (stokeranker.com) uses Google Tag Manager and Google Analytics to measure visits.
- The app and the web app send us an anonymous count once a day: a random ID they made for themselves, the breaks you follow, which break forecasts you opened, and (in the app) the kinds of board you ride if you said. It tells us how many people use StokeRanker and which wave maps to draw ahead of time.
- Reading forecasts in the app doesn't ask for your photos, camera, or contacts, and sends nothing that identifies you. If you let the app use your location to find the breaks near you, your exact position stays on your device. From version 1.2, the app also sends us the region you’re in, such as Coffs Coast.
- From version 1.2, your starred breaks are kept on our server too, under a random ID for your phone, with no name or email.
- Secret Spots are optional. If you add one, our server keeps its name and exact position under a random identifier for your device, so we can forecast it. It stays secret unless someone else already knows the place and adds it themselves, and even then we don’t tell them about you. [More about Secret Spots](#secret-spots).
- Surf alerts and SurfClock are off unless you turn them on. While you use them, our server keeps your settings and, if you allow notifications, the token Apple gives the app for reaching your device. [More about alerts and SurfClock](#surf-alerts-and-surfclock).
- Recorded and imported surfs, tracks, rides, and journal entries sync through your private iCloud. Workouts go to Apple Health only if you allow it. Tracks and motion logs are never sent to our server; shared waves ratings are described below.
- Our servers see your IP address when you connect, like any website, and may keep it in logs for running and securing the service.
- What you choose to send through the app or the web app (feedback, spot checks, and photos) is stored so we can check and improve the forecasts. These submissions are separate from your private iCloud journal.
- We never sell information or share it for advertising.

## The iPhone and iPad app

**What it sends.** The app downloads forecasts, break details, and wave maps from the StokeRanker server. Each request says which surfer profile, scoring model, and forecast you chose, which breaks to include (the breaks in your area plus your starred breaks), and for a break page or map, which break and hour. That describes a forecast, not you, though the list of breaks shows roughly which stretch of coast you surf. If you have Secret Spots, requests that include them also carry the random identifier for your device, so the server knows which spots to send.

**What our server receives.** As with any internet service, the server and the hosting in front of it receive your IP address, the time, the address requested, and basic client information. These may be kept in access and error logs to run, secure, and troubleshoot the service. They aren't used for advertising, profiling, or tracking.

**Apple Maps.** The Map tab uses Apple’s MapKit, so Apple receives the requests needed to show the map, under [Apple’s privacy policy](https://www.apple.com/legal/privacy/). The map doesn’t show your location.

**Your phone’s random ID.** Our server gives the app a random ID, which the app keeps in your phone’s keychain. What you share or set up is stored under it, such as ratings, spot checks, and Secret Spots, along with basic client information and when the app last used it. From version 1.2, that also includes your starred breaks, your region, your alert and SurfClock settings, and whether you were here early. The ID isn’t made from your name, email, or Apple Account, and it’s separate from the one in the daily usage count.

**Starred breaks.** From version 1.2, the breaks you star are kept on our server as well as on your device, with the time of each change, so features that depend on them work. They show roughly which stretch of coast you surf.

**Your region.** From version 1.2, if you’ve let the app use your location, it works out on your phone which region you’re in and sends us only the region’s name. It does this when you open the app, at most once a day, and never in the background. We use it to improve performance and to offer more breaks and features for local surfers. We keep it for 30 days under your phone’s random ID, then only as a count of phones in each region. We may remember for longer that you’re a local. To stop sending it, turn off location for StokeRanker in Settings.

**When you first downloaded the app.** From version 1.2, so we know who was here early, the app may send our server Apple’s signed record of your download. It says when the app was first downloaded with your Apple Account and which version that was, but not your name or email. Our server checks it and keeps only the result, under your phone’s random ID.

**Daily usage count.** Once a day, and again when you open more break forecasts that day, the app sends our server an anonymous count: a random ID the app made for itself, the app version, the breaks you follow, and how many times you opened each break’s forecast that day, with the model and forecast you used, and the kinds of board you ticked under Settings → Your boards (types such as shortboard or mid-length, never a board’s name or size). We store only a scrambled (hashed) copy of the ID. It isn’t linked to spot checks, shared ratings, or any Apple identifier. We use it to see how many people use StokeRanker and which wave maps are worth drawing ahead of time. Secret Spots aren’t kept in this count. There is no setting to turn it off.

**On your device.** The app remembers your choice of surfer, model, and forecast, and keeps the last forecast it downloaded so it can still show one offline. These stay on your device; your choices may be included in your device backups. Deleting the app removes them from the device.

When you choose your area, you can search for a town or let the app use your location. If you use your location, the app asks for it while you’re using it, rounds it to about a kilometre, and keeps it on your device to pick the breaks within the distance you chose. This position is never sent to our server; only the resulting list of breaks is and, from version 1.2, your region, as described above. A pin you drop for a [Secret Spot](#secret-spots) is different: that is sent. Your starred breaks are included in that list. You can turn location off in Settings at any time.

**Widgets.** Home Screen and Lock Screen widgets show the forecast for your breaks. The app passes them a small copy of the forecast it already downloaded, kept on your device, and widgets refresh it from our server with the same kind of forecast request the app makes.

The app can send waves ratings as spot checks, as described below, and feedback from **Something look wrong?** on a break, stored as described for the web app. It does not upload motion logs to our server, and it uploads photos only when an invited observer adds them to a spot check.

**Spot checks from the app.** Spot checks are invite-only. On a phone with an invite code, a spot check sends what you enter (the break, time, ratings, measurements, and notes), what the app was showing for that break and hour, and, if you allow location, **where you stood when you sent it**, to within a few metres. Photos taken in the form carry the camera’s heading and tilt at the shutter as well as their usual metadata; photos chosen from your library keep their own metadata. Checks and photos wait on the phone until there’s signal. They are stored and shared within the trial as described for the web app below.

## Surfs and the Apple Watch

Recording a surf on the Apple Watch is optional. You can also import surf history yourself and add spots and boards to your journal.

**What the Watch records.** While you record, the Watch app uses its location to draw your track and count your rides, and wrist motion and air pressure to help tell how rides start. It asks for location and Motion & Fitness access the first time. You can turn either off in Settings at any time.

**Where surfs are kept.** The Watch sends each surf, its track, and its motion log straight to the StokeRanker app on your paired iPhone. They are kept there in your surf journal, with the break, board, ratings, spots, and boards you add, in the app’s own storage on the device, encrypted until you first unlock the phone after a restart. Recorded surfs, imported surf history, journal entries, spots, and boards sync between your iPhone and iPad through your private iCloud database when iCloud is available. Apple hosts this data under your Apple Account and it counts against your iCloud storage, under [Apple’s privacy policy](https://www.apple.com/legal/privacy/). We cannot browse or delete your private iCloud journal. Full motion logs stay on the phone; only snippets around rides sync. The original files you import are read on the device; the imported recordings become part of the synced journal. Local data may also be included in your device backups.

**Apple Health.** If you allow it, each surf is saved to Apple Health as a surfing workout with its route, and the Watch reads your heart rate and energy (active and resting) during the surf. Apple Health keeps that under [Apple’s privacy policy](https://www.apple.com/legal/privacy/); we never receive it. You can change these permissions in the Health app.

**Maps of your surfs.** Surf maps and thumbnails use Apple’s MapKit, so Apple receives the map requests for the area of each surf, as with the Map tab.

**The forecast beside a surf.** To show the forecast beside a surf, the app asks the StokeRanker server for the forecast at that break and time, with your surfer profile, model, and forecast choices, like any other forecast request. Your track, motion, and heart rate are never sent to our server. Only the journal fields described under Shared ratings below are sent when you share ratings. Like any request, it reaches our server with your IP address and may appear in its logs, so those logs can show that a device asked about a given break and time.

**Shared ratings.** Settings → Surf journal → Share ratings is on by default. When you rate the waves at a confirmed StokeRanker break, the app sends the break, the time halfway through the surf, your waves rating, and the set size you entered to our server as a spot check. Existing eligible ratings may be sent when sharing starts. Ratings at your own spots, including Secret Spots, and ratings merely imported from another app are not sent. Submissions are linked to a random identifier for your device and an identifier for the surf, with no name or StokeRanker account. We use them to check and improve forecasts. While sharing is enabled, changing or clearing a rating, or deleting its surf, queues an update or removal on the server; it takes effect when the request succeeds. Turning sharing off stops new submissions but does not erase earlier ones. Shared ratings are deidentified: we do not know which ratings belong to you, so we cannot identify them for deletion in response to a request. An invite code marks ratings for use in model checks; it does not control whether the server stores them.

**Medals.** Medals are worked out on your device from your surf journal and a small log of the forecasts, widgets, and spot checks you’ve opened or sent. That log stays on your device and is never sent to our server.

**Sharing a card.** If you share a surf, a medal, or your Scoreboard, the app makes an image and hands it to the share sheet. Where it goes from there is up to you.

**Deleting surfs.** Deleting a surf hides it from the journal but retains its data, including its track, on your devices and in iCloud. Deleting the app removes its local journal, not the iCloud copy or submissions already stored on our server. Workouts saved to Apple Health stay there until you delete them in the Health app. See [How do I delete all my stored data?](/help/#how-do-i-delete-all-my-stored-data) for the separate steps.

## Surf alerts and SurfClock

Surf alerts tell you when good surf is coming, and SurfClock sets an alarm only if the morning’s surf is good enough. Both are optional and off until you turn them on, where the app offers them. The app asks to send notifications, or to set alarms, only when you turn on something that needs it.

**What we keep.** Under the random identifier for your device, our server keeps:

- your alert and SurfClock settings, including which breaks to watch, your alarm time, and which mornings you want
- your time zone, and your choice of surfer, model, and forecast
- the token Apple gives the app for sending notifications to your device, if you allow them
- a record of each notification sent: when, and the break, hour, and score it was about, with a scrambled (hashed) copy of the token
- for SurfClock, each morning’s best break and score, and whether you said yes or no, for about a week.

If you choose your starred breaks, we use the copy of your stars on our server. If you choose all your breaks, the app sends the list of breaks in your area. That shows roughly which stretch of coast you surf. Neither feature sends us your location. We use all this only to decide what to send you and when, and to avoid sending it twice.

**What Apple sees.** Notifications reach you through Apple’s push service, so Apple handles them under [Apple’s privacy policy](https://www.apple.com/legal/privacy/). They say which break, when, and how good it looks. For a Secret Spot they say “one of your Secret Spots” and carry its random ID, never its name.

**On your device.** The alarm itself is set on your device, which also keeps your SurfClock settings and latest answer. Alarms, and notifications the app makes itself, can show a Secret Spot’s name on your screen.

**Turning them off.** You can turn either off in the app at any time. Once both are off, the app has our server delete the token. Your settings and the record of notifications sent stay under your device’s random identifier, with no automatic expiry yet. If your app has **Settings → Delete my account**, that deletes them all. Deleting the app alone doesn’t.

## Secret Spots

Secret Spots are private breaks you can add for yourself, where the app or web app offers them. They’re optional: if you don’t add one, none of this applies.

**What we keep.** When you add a spot, we store its name, the exact position of your pin, and the way it faces and the kind of break if you give them. We also store what we work out from those, such as its forecast and maps. It’s all kept under a random identifier for your device. We use it to work out the forecasts, rankings, and maps we show you, and any surf alerts or SurfClock alarms you turn on.

**Who can see them.** Your spots are shown to you on your own devices, and we don’t publish them or list them for anyone else. Someone who already knows the place can add it for themselves. We can’t do anything about that, but we won’t tell them you’ve added it too. Rob, who runs the server, promises to do his best to keep your spots secret from everyone else, and from himself. He can see their names and positions in the database, though, and if something’s busted he’ll have to have a look to fix it. Names can also appear in your widgets and on your watch face, where people near you could read them.

**Your other devices.** Once you have a spot, the app keeps a random key in your iCloud. Your devices show it to our server so they can share one list, and each can see, change, and delete the spots. Anyone using the same iCloud account can too. We store only a scrambled (hashed) copy of the key. The app doesn’t put your spots’ names or pins in iCloud.

**If someone else adds the same place.** Someone who adds a spot within about 100 m of yours may get the same map as you. It’s worked out from the pin that was added first and marks the take-off there, so they could see that position. It doesn’t show a name, whose pin it was, or that anyone else has added the place. We can’t hide you in the water, though: if you’re famous, try a long wettie and a hat.

**Maps and photos.** In the app, you place your pin on Apple’s map, so Apple can tell which area you looked at. In the web app, your browser loads that map’s pictures from the NSW Government’s imagery service, which receives your IP address and the area you looked at. To draw a spot’s map, our server asks the NSW or Queensland Government’s imagery service for an aerial photo of roughly 1.4 km around it, without the spot’s name or anything about you.

**Counts, ratings, and logs.** Secret Spots aren’t kept in our usage counts, and ratings you give surfs there aren’t sent to us. We don’t write a spot’s name or position in our logs. Logs can show a spot’s random ID alongside your IP address.

**Your surfs.** Surfs are matched to your Secret Spots on your device. Your journal, which syncs through your private iCloud, records the spot’s random ID and how far away you were, beside the surf’s own track.

**On your devices.** For widgets and Apple Watch complications, your devices keep the names and scores of your spots, and the identifier used to fetch them. Forecast pages kept on Android can include your spots too.

**In the web app.** Spots you add after opening an invite link belong to that browser, through the device cookie described below. If you clear the cookie, you lose access to them, but they stay on our server. Delete them before you clear it.

**Changing and deleting them.** You can edit or delete a spot at any time in Secret Spots. Deleting one removes the spot, with its name, position, and forecasts, from our database straight away. If you use SurfClock, its record of recent mornings can still name the spot for about a week. Its map and aerial photo go too, unless a spot beside it shares them. In that case the map stays until the last of those spots is deleted, along with the position it was drawn from, with no name or link to you. Moving a pin works the same way for the old position. Working files used to draw a map are cleared later, and copies in backups disappear as those backups are replaced.

Deleting the app doesn’t delete your spots from our server, so delete them in the app first. If you’ve already removed it, installing it again with the same iCloud account should bring them back so you can delete them. If your app has **Settings → Delete my account**, that deletes your spots too, from every device that shares them.

## The web app

**Invite links and your device.** Anyone can read the forecasts in the web app and send feedback, without an invite. Spot checks and photos are invite-only. Opening a spot-check invite link stores a random device identifier in an essential cookie for up to two years. The server keeps a matching device record: any name you give it, browser information, and when it was first and last seen. This links your submissions to your device without a username or password.

**Which breaks to show.** If you choose to see only starred breaks or those near you, the web app keeps that choice in a preference cookie on your device for up to a year. The cookie holds the choice, the names of your starred breaks and, for Near me, the names of the breaks within the distance you picked, and your browser sends it with each forecast page so the server can draw the shorter list. For Near me the browser asks for your location; the page works out which breaks are nearby itself and keeps your approximate position (rounded to about a kilometre) in the browser’s storage. This position is never sent to us, though the list of nearby breaks shows roughly which stretch of coast you’re on. Clearing the site’s data in your browser removes all of it.

**Forecasts kept on Android.** In Android browsers, and in the app you install from them, StokeRanker keeps copies of the forecast pages you open, so they still work without a signal. They stay on your device, aren’t shown once they’re 48 hours old, and go when you clear the site’s data.

**Daily usage count.** The web app sends the same anonymous daily count as the app, from a random ID kept in your browser’s storage, and says whether you opened it in a browser or as the installed Android app. Private windows and browsers that block site data send nothing, and clearing the site’s data removes the ID.

**Feedback on a forecast.** If you send feedback, we store the reasons and comments you give, the forecast it was about (break, time, surfer profile, model, forecast, and score shown), the time and browser information, and your device record if you have one. Your IP address is used briefly to limit repeated submissions. Please don’t put personal or sensitive details in comments.

**Spot checks and photos.** If you submit a spot check, we store what you enter: the break, time, ratings, measurements, and notes. Photos are stored as uploaded, including their metadata, which can include **precise location, camera direction, altitude, and when the photo was taken**. Marks you draw on photos are stored too. Other invited users can see and mark spot-check photos, so treat them as shared within the trial. Please don’t upload images of identifiable people without their permission.

You can read forecasts without sending anything, decline location and camera permissions, or remove location data from photos before uploading. Turning a permission off stops future access; it doesn’t delete what you’ve already sent.

We use feedback, spot checks, and photos only to check the forecasts, measure where waves break, and improve the models.

## Email

If you email us, we receive your address and whatever you write, and use them to reply, arrange access, and handle requests.

## Who else handles information

Only the hosting and email providers needed to run the service and answer messages, for those purposes alone, plus Apple for maps, iCloud, Health, and notifications as described above, Google for website analytics on stokeranker.com, and the government imagery services described under [Secret Spots](#secret-spots). We may disclose information if the law requires it. The weather and wave data behind the forecasts is fetched by our server; nothing you send is passed to those weather and wave data providers.

## Keeping and deleting information

Feedback, spot checks (including shared surf ratings), photos, and marks are kept while they’re useful for checking and improving the forecasts; there is no automatic expiry yet. Daily usage counts are kept as one row per install per day, with no automatic expiry yet. Logs, email, and backups are kept on their own schedules.

Secret Spots are kept until you delete them, even if you delete the app or clear your browser’s data; there is no automatic expiry yet. We usually can’t tell from an email which spots are yours, so please delete them yourself. See [Secret Spots](#secret-spots) for what deleting removes. For alerts and SurfClock, see [Turning them off](#surf-alerts-and-surfclock).

**Settings → Delete my account**, from version 1.2 of the app, deletes what our server keeps under your phone’s random ID, including your starred breaks, region, alert and SurfClock settings, and Secret Spots. There’s no sign-up: “account” here just means what’s kept under that ID. It covers your other devices that share your Secret Spots too. Ratings, spot checks, photos, and forecast reports you’ve sent are kept, but without the ID or where you stood. Photos keep their own metadata, which can include where they were taken. The surfs on your devices and in iCloud aren’t touched. Until you do this, those records stay on our server even if you delete the app, except for the time limits given above.

Shared ratings are deidentified: we do not know which ratings belong to you, so we cannot identify them for deletion in response to a request. Turning off sharing does not erase previous submissions. While sharing is enabled, the app can request removal of a rating using the identifiers held on the submitting device, as described above. You can delete your own web spot checks from the browser that sent them. Clearing browser data does not delete server records and may prevent the web app from recognising earlier submissions. Copies in backups disappear as those backups are replaced. See [How do I delete all my stored data?](/help/#how-do-i-delete-all-my-stored-data) for removing device, iCloud, and Health copies.

## This website

stokeranker.com uses Google Tag Manager and Google Analytics to measure visits, page views, and how people find the site. Google Analytics uses cookies and sends browser and usage information (such as pages visited, referrer, and approximate region) to Google under [Google’s privacy policy](https://policies.google.com/privacy). You can block or clear these cookies in your browser or use [Google’s opt-out browser add-on](https://tools.google.com/dlpage/gaoptout). The iPhone, iPad, Watch, and web apps do not use Google Analytics or Google Tag Manager. The hosting may also keep standard access logs, including IP addresses and pages requested, for delivery and security. Email links only open your email app.

## Children

StokeRanker isn’t aimed at children. If you think a child has sent us personal information, email [privacy@stokeranker.com](mailto:privacy@stokeranker.com) so we can investigate.

## Changes

Updates will be posted here with a new effective date, and this policy will be updated before any new feature changes how personal information is handled.
