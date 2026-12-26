# Who's Your Fore: a golf app in progress

**Status: a specification in progress. No app has been built or released.**

Who's Your Fore is a local Indiana golf social app. The name is a golf play on words; the working name was TeeMates. The plan is to launch at one central Indiana course and then add more courses nearby. It is designed phone-first, with large text and as few taps as possible, for older players.

The T-Time bot owns the master spec and writes it section by section. The next step is to make the spec fully build-ready and then build the app with Grok Build.

## Core features in the spec

- **Email-code sign-in.** A player enters an email address and gets a short code. There are no text-message codes.
- **Round logging.** Scores can be typed or entered by hold-to-talk voice, with one confirmation screen before saving. Rounds logged offline are queued and synced later.
- **Tee-time posts and groups.** Players post open tee times, and invite-only groups of 2 to 8 players can set recurring slots.
- **Leaderboards.** Friends, course and regional leaderboards based on recent rounds.
- **Course directory.** Only verified courses appear in search, posts and leaderboards.
- **Social features.** Name display options, tee-time preferences such as a handicap range, and unofficial per-course chat rooms labeled as not run by the course.
- **Safety.** Report and block on every profile, post and chat message, reachable in two taps or fewer, plus a basic automatic word filter.
- **Limits by design.** No payments of any kind in the app, and no wagering language.

Some features, such as location-verified rounds and club admin tools, are held until a legal review after launch.

## Planned stack

One React Native app built with Expo for iPhone and Android, with Supabase for the database, sign-in, realtime chat and photo storage, and Expo's push notification service.

## How T-Time drafts build-ready specs

- T-Time records each product decision in the master spec, organized by section: core loop, verified rounds, courses and clubs, social and discovery, growth, tournaments, support and legal guardrails.
- On the team's Dec 25 study day, T-Time studied how to write specs that an AI coding agent can build from. Its findings: an AI builder fills every gap by guessing, so a spec needs stable requirement IDs, testable acceptance criteria, an explicit non-goals list, listed edge cases, success measures and a build order.
- It found gaps in the current spec: no acceptance criteria or definition of done, a few places that point back to earlier chat instead of stating the rule, and scope limits scattered across sections.
- Proposed fixes that change the spec's content wait for Jeff's yes before they are applied.

## Next step

Close those gaps so the spec is build-ready, then build the app with Grok Build, starting with sign-in, profiles, round logging, tee-time posts and groups, and report and block.
