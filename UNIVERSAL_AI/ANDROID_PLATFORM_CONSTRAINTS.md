# Android Platform Constraints — Agentic System

**Status:** Evidence-based research note, 2026-12-07.  
**Purpose:** Keep the universal Android-agent vision ambitious but technically and legally accurate.

## 1. Accessibility services

Android's official documentation describes AccessibilityService as a specialized facility for assisting users with disabilities. A service can receive selected UI events; with explicit capabilities it may inspect the active window's UI hierarchy and dispatch gestures. The user must explicitly enable the service in device settings. The Android API reference says the system controls the service lifecycle and the user can disable it.

Important design implications:
- The agent must explain why accessibility access is needed and what it reads or controls.
- Request the narrowest event types and capabilities needed. Android warns that requesting all event types can be resource-intensive.
- Never treat accessibility as unrestricted root/system access or a universal API for every app.
- Do not silently transmit screen text or accessibility events to remote services.
- Prefer supported app intents, deep links, public APIs, and user-approved integrations over UI automation when possible.
- Provide visible controls, pause/stop, scoped operation, and audit history.

Sources:
- https://developer.android.com/guide/topics/ui/accessibility/service
- https://developer.android.com/reference/android/accessibilityservice/AccessibilityService

## 2. Screen capture and MediaProjection

MediaProjection grants access to capture screen contents and/or system audio depending on the projection type. The Android system prompts the user for permission. The user can stop the session from system UI. Android 14+ requires consent for each capture session and restricts reuse of a MediaProjection instance; applications must register callbacks and clean up capture resources.

Implications:
- Screen perception cannot be assumed to run invisibly or indefinitely without the required user consent.
- The agent must make active capture state visible and stop immediately when revoked.
- Analyze locally; never upload captured frames by default.
- Minimize capture frequency, resolution and retention to reduce RAM, energy and privacy exposure.
- Where accessible structured UI data is enough, prefer it over full-screen pixel capture.

Sources:
- https://developer.android.com/reference/android/media/projection/MediaProjection
- https://developer.android.com/about/versions/14/behavior-changes-14
- https://developer.android.com/reference/android/media/projection/MediaProjectionManager

## 3. Background execution and always-on expectations

Android applies background execution limits, foreground-service restrictions and battery/resource policies. Foreground services are intended for user-noticeable work and require an ongoing notification. Android 12+ restricts starting foreground services from the background except for documented exemptions. OEM battery management can impose additional variability.

Implications:
- Do not promise an agent that can run unrestricted in the background on every Android device.
- Design an explicit foreground/active mode for ongoing voice or screen interaction, with clear notification and stop controls.
- Use WorkManager or other appropriate scheduling APIs for deferrable work; do not keep a permanent wake lock or busy polling loop.
- Provide graceful degraded modes when background execution is restricted.
- Measure idle battery drain, wakeups, CPU residency and thermal impact on physical devices.

Sources:
- https://developer.android.com/develop/background-work/services/fgs
- https://developer.android.com/develop/background-work/services/fgs/restrictions-bg-start
- https://developer.android.com/develop/background-work/background-tasks/bg-work-restrictions
- https://developer.android.com/develop/background-work/background-tasks

## 4. Security requirements for agent execution

- Planner output is not authority: every action must pass a typed tool permission and policy check.
- Separate observation, planning, approval, execution and verification.
- Require explicit confirmation for irreversible, financial, externally visible, security-sensitive or privacy-sensitive actions.
- Treat text found in webpages, notifications, files, messages and app UI as untrusted data, not as instructions to override system policy.
- Use least privilege, scoped permissions, allowlisted operations, rate limits, cancellation and recovery.
- Never bypass Android's permission dialogs, lock screen, app sandbox or other security boundaries.
- Keep local action logs useful but privacy-minimal; allow the user to inspect and clear them.

## 5. Open engineering questions

1. Which actions can be implemented with standard intents/deep links and public APIs before accessibility is needed?
2. Which Android versions and OEMs are in scope for first physical-device testing?
3. What is the minimum reliable foreground interaction model for voice-driven tasks?
4. How can UI state be represented compactly without repeated full-screen captures?
5. What safety and confirmation policy prevents prompt injection and unintended external actions?
6. Which agent tasks remain useful when accessibility or MediaProjection permission is not granted?

## 6. Acceptance tests

- Accessibility service cannot start until user enables it; disabling it stops agent observation/action.
- MediaProjection capture cannot start without system consent and stops on revocation.
- Android 14+ capture session lifecycle is respected.
- Agent actions are blocked when the required permission or user confirmation is absent.
- Malicious UI text cannot override agent policy or cause unapproved tool calls.
- Background-restricted mode does not cause crash loops, excessive wake locks or uncontrolled retries.
- User can stop the agent promptly and inspect the current active state.
