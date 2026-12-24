+++
title = 'Privacy policy'
description = 'How StokeRanker handles information in the app, the web app, and this website.'
effective = '11 December 2026'
+++

StokeRanker is an independent, non-commercial surf forecasting project run by Robert (Rob) McLeay (“we” below). This policy covers the iPhone and iPad app, the Apple Watch app, the StokeRanker web app, and stokeranker.com. Privacy questions: [privacy@stokeranker.com](mailto:privacy@stokeranker.com).

## In short

- No accounts, no advertising, and no third-party analytics in the iPhone, iPad, Watch, or web app. This website (stokeranker.com) uses Google Tag Manager and Google Analytics to measure visits.
- The app and the web app send us an anonymous count once a day: a random ID they made for themselves, the breaks you follow, which break forecasts you opened, and (in the app) the kinds of board you ride if you said. It tells us how many people use StokeRanker and which wave maps to draw ahead of time.
- Reading forecasts in the app doesn't ask for your photos, camera, or contacts, and sends nothing that identifies you. It asks for your location only if you choose to use it to pick your area, and that stays on your device.
- Recorded and imported surfs, tracks, rides, and journal entries sync through your private iCloud. Workouts go to Apple Health only if you allow it. Tracks and motion logs are never sent to our server; shared waves ratings are described below.
- Our servers see your IP address when you connect, like any website, and may keep it in logs for running and securing the service.
- What you choose to send through the app or the web app (feedback, spot checks, and photos) is stored so we can check and improve the forecasts. These submissions are separate from your private iCloud journal.
- We never sell information or share it for advertising.

## The iPhone and iPad app

**What it sends.** The app downloads forecasts, break details, and wave maps from the StokeRanker server. Each request says which surfer profile, scoring model, and forecast you chose, which breaks to include (the breaks in your area plus your starred breaks), and for a break page or map, which break and hour. That describes a forecast, not you, though the list of breaks shows roughly which stretch of coast you surf.

**What our server receives.** As with any internet service, the server and the hosting in front of it receive your IP address, the time, the address requested, and basic client information. These may be kept in access and error logs to run, secure, and troubleshoot the service. They aren't used for advertising, profiling, or tracking.

**Apple Maps.** The Map tab uses Apple’s MapKit, so Apple receives the requests needed to show the map, under [Apple’s privacy policy](https://www.apple.com/legal/privacy/). The map doesn’t show your location.

**Daily usage count.** Once a day, and again when you open more break forecasts that day, the app sends our server an anonymous count: a random ID the app made for itself, the app version, the breaks you follow, and how many times you opened each break’s forecast that day, with the model and forecast you used, and the kinds of board you ticked under Settings → Your boards (types such as shortboard or mid-length, never a board’s name or size). We store only a scrambled (hashed) copy of the ID. It isn’t linked to spot checks, shared ratings, or any Apple identifier. We use it to see how many people use StokeRanker and which wave maps are worth drawing ahead of time. There is no setting to turn it off.

**On your device.** The app remembers your choice of surfer, model, and forecast, and keeps the last forecast it downloaded so it can still show one offline. These stay on your device; your choices may be included in your device backups. Deleting the app removes them from the device.

When you choose your area, you can search for a town or let the app use your location. If you use your location, the app asks for it while you’re using it, rounds it to about a kilometre, and keeps it on your device to pick the breaks within the distance you chose. Your position is never sent to our server; only the resulting list of breaks is, as described above. Your starred breaks are kept on the device and included in that list. You can turn location off in Settings at any time.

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

**Shared ratings.** Settings → Surf journal → Share ratings is on by default. When you rate the waves at a confirmed StokeRanker break, the app sends the break, the time halfway through the surf, your waves rating, and the set size you entered to our server as a spot check. Existing eligible ratings may be sent when sharing starts. Ratings at your own spots and ratings merely imported from another app are not sent. Submissions are linked to a random identifier for your device and an identifier for the surf, with no name or StokeRanker account. We use them to check and improve forecasts. While sharing is enabled, changing or clearing a rating, or deleting its surf, queues an update or removal on the server; it takes effect when the request succeeds. Turning sharing off stops new submissions but does not erase earlier ones. Shared ratings are deidentified: we do not know which ratings belong to you, so we cannot identify them for deletion in response to a request. An invite code marks ratings for use in model checks; it does not control whether the server stores them.

**Medals.** Medals are worked out on your device from your surf journal and a small log of the forecasts, widgets, and spot checks you’ve opened or sent. That log stays on your device and is never sent to our server.

**Sharing a card.** If you share a surf, a medal, or your Scoreboard, the app makes an image and hands it to the share sheet. Where it goes from there is up to you.

**Deleting surfs.** Deleting a surf hides it from the journal but retains its data, including its track, on your devices and in iCloud. Deleting the app removes its local journal, not the iCloud copy or submissions already stored on our server. Workouts saved to Apple Health stay there until you delete them in the Health app. See [How do I delete all my stored data?](/help/#how-do-i-delete-all-my-stored-data) for the separate steps.

## The web app

**Invite links and your device.** Anyone can read the forecasts in the web app and send feedback, without an invite. Spot checks and photos are invite-only. Opening a spot-check invite link stores a random device identifier in an essential cookie for up to two years. The server keeps a matching device record: any name you give it, browser information, and when it was first and last seen. This links your submissions to your device without a username or password.

**Which breaks to show.** If you choose to see only starred breaks or those near you, the web app keeps that choice in a preference cookie on your device for up to a year. The cookie holds the choice, the names of your starred breaks and, for Near me, the names of the breaks within the distance you picked, and your browser sends it with each forecast page so the server can draw the shorter list. For Near me the browser asks for your location; the page works out which breaks are nearby itself and keeps your approximate position (rounded to about a kilometre) in the browser’s storage. Your position is never sent to us, though the list of nearby breaks shows roughly which stretch of coast you’re on. Clearing the site’s data in your browser removes all of it.

**Forecasts kept on Android.** In Android browsers, and in the app you install from them, StokeRanker keeps copies of the forecast pages you open, so they still work without a signal. They stay on your device, aren’t shown once they’re 48 hours old, and go when you clear the site’s data.

**Daily usage count.** The web app sends the same anonymous daily count as the app, from a random ID kept in your browser’s storage, and says whether you opened it in a browser or as the installed Android app. Private windows and browsers that block site data send nothing, and clearing the site’s data removes the ID.

**Feedback on a forecast.** If you send feedback, we store the reasons and comments you give, the forecast it was about (break, time, surfer profile, model, forecast, and score shown), the time and browser information, and your device record if you have one. Your IP address is used briefly to limit repeated submissions. Please don’t put personal or sensitive details in comments.

**Spot checks and photos.** If you submit a spot check, we store what you enter: the break, time, ratings, measurements, and notes. Photos are stored as uploaded, including their metadata, which can include **precise location, camera direction, altitude, and when the photo was taken**. Marks you draw on photos are stored too. Other invited users can see and mark spot-check photos, so treat them as shared within the trial. Please don’t upload images of identifiable people without their permission.

You can read forecasts without sending anything, decline location and camera permissions, or remove location data from photos before uploading. Turning a permission off stops future access; it doesn’t delete what you’ve already sent.

We use feedback, spot checks, and photos only to check the forecasts, measure where waves break, and improve the models.

## Email

If you email us, we receive your address and whatever you write, and use them to reply, arrange access, and handle requests.

## Who else handles information

Only the hosting and email providers needed to run the service and answer messages, for those purposes alone, plus Apple for maps, iCloud, and Health as described above, and Google for website analytics on stokeranker.com. We may disclose information if the law requires it. The weather and wave data behind the forecasts is fetched by our server; nothing you send is passed to those data providers.

## Keeping and deleting information

Feedback, spot checks (including shared surf ratings), photos, and marks are kept while they’re useful for checking and improving the forecasts; there is no automatic expiry yet. Daily usage counts are kept as one row per install per day, with no automatic expiry yet. Logs, email, and backups are kept on their own schedules.

Shared ratings are deidentified: we do not know which ratings belong to you, so we cannot identify them for deletion in response to a request. Turning off sharing does not erase previous submissions. While sharing is enabled, the app can request removal of a rating using the identifiers held on the submitting device, as described above. You can delete your own web spot checks from the browser that sent them. Clearing browser data does not delete server records and may prevent the web app from recognising earlier submissions. Copies in backups disappear as those backups are replaced. See [How do I delete all my stored data?](/help/#how-do-i-delete-all-my-stored-data) for removing device, iCloud, and Health copies.

## This website

stokeranker.com uses Google Tag Manager and Google Analytics to measure visits, page views, and how people find the site. Google Analytics uses cookies and sends browser and usage information (such as pages visited, referrer, and approximate region) to Google under [Google’s privacy policy](https://policies.google.com/privacy). You can block or clear these cookies in your browser or use [Google’s opt-out browser add-on](https://tools.google.com/dlpage/gaoptout). The iPhone, iPad, Watch, and web apps do not use Google Analytics or Google Tag Manager. The hosting may also keep standard access logs, including IP addresses and pages requested, for delivery and security. Email links only open your email app.

## Children

StokeRanker isn’t aimed at children. If you think a child has sent us personal information, email [privacy@stokeranker.com](mailto:privacy@stokeranker.com) so we can investigate.

## Changes

Updates will be posted here with a new effective date, and this policy will be updated before any new feature changes how personal information is handled.
