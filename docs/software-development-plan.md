Software Development Plan Updates
Team: Team #2
Project: Personalized Doubles Partner Coordination
Team Members: Aadi Biyani, Nishaant Shah, Liam He, Logan Hanson
Course: ECE 49595 SD I
Semester: Fall 2026
1. Project Overview
Our project will help pickleball players find doubles partners whose movement capabilities and court coverage complement their own. Players will complete individual drills using an installed mobile application that validates camera placement, records footage, and uploads videos for automatic analysis. The system will generate coverage profiles and recommend potential partners using measured capabilities alongside factors such as location, skill level, and play preferences.
2. Scope
2.1 In Scope
SYS-01: Player Accounts and Profiles
Description: Support account registration, authentication, persistent player profiles containing reviewed assessment results, player strengths, preferred court side, self-reported play style, and manual skill rating. Our application should distinguish measured attributes from self-reported information and retain each rating’s source and date.
Justification: Persistent identities connect recordings to the correct player and allow registered users to participate in partner recommendations.

SYS-02: Guided Drill Recording
Description: Record one assessed player performing one versioned drill per clip. Show the starting mark, target zones, feed method and prescribed or reactive stage. Require all four court corners, the net and the player in view before recording. End capture at the limit configured for that drill version. Both human and machine feeds are supported.
Justification: Consistent recording conditions and drill instructions are necessary to produce useful, comparable measurements. 

SYS-03: Video Upload and Background Processing
Description: Securely upload recordings, schedule server-side analysis, and communicate processing progress or failures. Passing setup checks reduces recording problems but does not guarantee that every attempt can be analyzed. Support retries without creating duplicate sessions or scored attempts, and retain the processing version associated with each result.
Justification: Background processing supports computationally demanding video analysis while keeping the application responsive.

SYS-04: Court, Player, and Ball Analysis
Description: Estimate court geometry and player movement, track ball events, and classify attempts as successful, unsuccessful, invalid feeds, or uncertain. Detect camera movement and exclude affected segments until back to acceptable position.
Justification: Automatic analysis provides the measurements needed to assess coverage without requiring users to label every attempt.

SYS-05: Coverage Profiles and Results
Description: Show movement, return success, scored sample counts and excluded attempts by drill region and stage. Mark insufficient data explicitly. Players can inspect the evidence and flag a disputed classification for review.
Justification: Players need understandable results, and the matching engine needs consistent measurements with known limitations.

SYS-06: Partner Recommendations
Description: Recommend registered players with compatible, published assessments who have enabled matching. Apply the requester’s hard filters, then rank eligible partners by complementary coverage and the configured profile factors. A player can use matching independently of a team roster.
Justification: Finding suitable partners is the project’s primary user-facing outcome.

SYS-07: Explainable Comparisons and Recommendation History
Description: Show the court regions each candidate helps cover, the main score contributions and any important gaps or uncertainty. Save the profile and scoring versions used for each comparison. Compare coverage-based and ratings-only rankings on the same eligible pool. Captains may compare pairs among players who shared the relevant summary with them.
Justification: Players and authorized captains need to understand a pair recommendation and whether coverage adds information beyond the players’ ratings.

SYS-08: Data Access, Consent, and Retention
Description: Require recording and assessment consent. Keep footage private and limit captain access to the team summaries players authorize. Players choose whether to publish a matching profile and may withdraw it. Raw recordings and evidence clips have a proposed 30-day default retention period, with separate consent for research retention. Honor owner requests for media removal under FR-16.
Justification: The system handles identifiable recordings and assessments that may affect team-selection decisions. Defined permissions and retention controls support responsible participation and data management.
2.2 Under Evaluation
SYS-UE-01: Personalized Positioning Recommendations
Description: Suggest starting positions and court responsibilities for a recommended partnership.
Issue / Uncertainty: Individual drill measurements may not adequately represent two players reacting together during a match.
Evaluation Plan: At the April 16 feature freeze, compare suggested positions with observed coverage gaps in paired drills. Ask the captain whether the guidance is actionable. Advance only if it reduces uncovered target regions relative to the pair’s usual setup in repeated trials and the captain finds the guidance usable. Otherwise defer.

SYS-UE-02: Automatic Skill and Play-Style Inference
Description: Infer skill level and playing style directly from footage.
Issue / Uncertainty: Short movement drills may not capture shot selection, consistency, or tactical preferences.
Evaluation Plan: By April 9, compare inferred skill bands and play styles with independent player and coach labels on held-out players. Compare agreement with a most-common-label baseline and check agreement between the human reviewers. Retain self-reported fields unless the labels are reproducible and inference beats the baseline for both attributes.

SYS-UE-03: Expanded Device and Recording Support
Description: Support additional phone models, camera placements, lighting conditions, and court environments beyond the initial validated configuration.
Issue / Uncertainty: Ball visibility and tracking accuracy may vary substantially across devices and environments.
Evaluation Plan: By March 12, run the same accepted and rejected setup cases and labeled clips on each proposed configuration. Add a configuration only if it passes the camera gate, response-time, position and scoring tests in FR-04, NFR-02, FR-08 and FR-09. An untested configuration stays outside the supported list.

SYS-UE-04. Full roster and lineup optimization

The MVP explains pairs, including pairs an authorized captain can view. At the April 16 freeze, reconsider automatic four-player lineups only if a captain supplies roster and eligibility rules, players authorize the required sharing, and a test roster produces the known legal lineups. Otherwise defer the feature.

SYS-UE-05. Deletion of an entire assessment

Removing raw footage and withdrawing a profile are separate MVP controls. By March 12, review the broader request to erase a session’s derived data with pilot players. Before enabling it, demonstrate on two sessions that the affected history is handled as disclosed, the remaining profile is recomputed, stale recommendations are invalidated, and the other session stays available. Until then, label the existing control “Delete video” and explain what it removes.
2.3 Out of Scope
SYS-OOS-01: Full-Match Analysis and Live Officiating
Description: Analyze unrestricted four-player matches, provide live tactical coaching, or make official line calls.
Justification: The MVP focuses on controlled individual drills. Full-match analysis introduces additional tracking, occlusion, and timing challenges.

SYS-OOS-02: Offline Video Analysis
Description: Perform the complete analysis and matching workflow without an internet connection.
Justification: The baseline architecture relies on server-side processing and a shared player database.

SYS-OOS-03: Scheduling and Social Features
Description: Provide in-app messaging, contact exchange, court reservations, payments or tournament management. Users may opt into matching without sharing private contact details.
Justification: These features do not establish the feasibility or usefulness of coverage-based partner matching.
2.4 Assumptions
- A-01: Participating players and feeders will receive instructions and attempt to follow the prescribed setup and drill protocol. The system must still detect supported setup violations, invalid feeds, and uncertain observations.
- A-02: Recordings will use a stationary phone with sufficient visibility of the player, net, and relevant court boundaries.
- A-03: The team will have access to a court, consenting participants, and recordings from both human-fed and machine-fed drills.
- A-04: Users will provide reasonably accurate location, skill, and play-preference information.
- A-05: Feed difficulty varies, especially with a human feeder. For each target, define an observable valid-feed rule in the drill instructions. An observable feed into the net or outside the allowed area is invalid. If an obstruction hides the decisive event, mark the attempt uncertain. Two reviewers independently label clips from both feed methods. Compare the model with their adjudicated labels and report invalid-feed errors separately for each method (FR-09).
- A-06: Two equally rated players can cover different parts of the court. Taking the stronger partner’s measured value in each region estimates what the pair might cover together. Overlap, communication and movement during play can change that result. Test the calculation against known pairs (FR-14), then test its usefulness in controlled paired drills against a ratings-only ranking (D-05).
2.5 Constraints
- C-01: Development must fit within the two-semester senior design schedule and the team’s available time.
- C-02: The project is software-focused and will use existing phones and sporting equipment rather than custom hardware.
- C-03: The MVP will use one stationary phone camera per drill recording.
- C-04: Internet access is required for uploading recordings, retrieving analysis, and receiving recommendations.
- C-05: Processing capacity is limited by available computing resources and the approved cloud budget.
- C-06: The initial mobile application will support a validated subset of iPhone models and recording configurations. At the February 5 capture pilot, compare usable attempts, completion time and exclusions across both feed methods. Choose the shortest drill window that provides the required samples across regions and stages. Record the chosen maximum in the drill version before field use.
2.6 MoSCoW priorities for the spring release
Must have: Record one standardized drill, verify the camera setup and player identity, recover uploads, score only supported observations, and publish a private, versioned result. Return up to five eligible, explainable matches. Enforce consent, profile visibility and media deletion. Covers FR-01–FR-17 and NFR-01–NFR-04.

Should have: Meet the first-time usability target (NFR-07) and automate regression checks on pull requests (NFR-08). Manual verification of the core workflow remains part of every integration milestone.

Could have: Positioning guidance, inferred attributes, additional capture setups, full-team lineup optimization and whole-assessment deletion may enter scope only at the decision points in §2.2.

Won’t have this release: Full-match analysis or officiating, offline analysis, contact exchange, messaging and scheduling (§2.3).
3. Software Requirements
Numerical thresholds are initial acceptance targets and will be reviewed after pilot testing. Changes will be documented with their rationale and affected requirements.
3.1 Functional Requirements
FR-01: Account Registration and Authentication
System Requirement: SYS-01
Statement: When a user completes registration and authenticates successfully, the system shall establish a session associated with a unique player account.
Rationale: Recordings and results must belong to an identifiable user.
Test Method: Verify registration, sign-in, sign-out, duplicate registration and invalid credentials. Confirm that an expired session cannot reopen a private resource. NFR-03 separately verifies which records an authenticated user may access.
Supporting Context: Authentication will use a managed identity provider; private application data requires an authenticated session.
Trace: SYS-01: Player Accounts and Profiles
Priority: Must Have

FR-02: Player Profile Management
System Requirement: SYS-01
Statement: When an authenticated player submits valid profile changes, the system shall save those changes and display them when the profile is reopened.
Rationale: Matching requires current player information and preferences.
Test Method: Update each supported field, reload the application, and verify persistence. Confirm that invalid values are rejected without overwriting valid data.
Supporting Context: Initial fields include display name, approximate location, handedness, self-reported skill, play preferences, and matching preferences.
Trace: SYS-01: Player Accounts and Profiles
Priority: Must Have

FR-03: Versioned Drill Instructions
System Requirement: SYS-02
Statement: When a player selects a supported drill, the system shall display the instructions associated with that drill’s current version.
Rationale: Comparable measurements depend on consistent procedures.
Test Method: Open each drill in both feed modes. Check the starting position, stages, target regions, valid-feed rule and stopping condition against its version. In a test version with a short time limit, verify that recording ends at the configured time and the session retains its drill version.
Supporting Context: Drill definitions will distinguish prescribed and reactive stages and specify human-feeder or ball-machine instructions.
Trace: SYS-02: Guided Drill Recording
Priority: Must Have

FR-04: Camera Validation and Recording Gate
System Requirement: SYS-02
Statement: While any required camera-setup check fails, the system shall disable recording and display a red status with corrective guidance; while all checks pass, the system shall display a green status and enable recording.
Rationale: If the camera is at an angle where the player or court is out of frame, then the results of the measured drills will be unreliable and difficult to normalize.
Test Method: Run at least 10 accepted and 10 rejected setups. Hide each of the four corners in turn, then vary net visibility, player visibility, stability and image quality. Verify the recording control and corrective text in every case. Bump the phone during a recording and verify that affected frames are excluded until calibration recovers.
Supporting Context: Use a stationary mount. Green with text means all checks pass. Red with text identifies the correction the player needs to make. Continue monitoring the view during the drill.
Trace: SYS-02: Guided Drill Recording
Priority: Must Have

FR-05: Drill Recording and Session Metadata
System Requirement: SYS-02
Statement: When a player completes a recording, the system shall save the video with its player ID, session ID, drill version, feed method, and capture timestamps.
Rationale: Analysis must interpret each recording using the correct drill conditions, and associate it with the correct player.
Test Method: Complete five recordings and verify that each playable file is associated with the correct metadata and a distinct session ID.
Supporting Context: Each recording assesses one player, although a feeder may also appear in the footage.
Trace: SYS-02: Guided Drill Recording
Priority: Must Have

FR-06:  Upload and Analysis Status
System Requirement: SYS-03
Statement: When a valid recording finishes uploading, the system shall submit it for analysis and expose the session’s current processing status to the player.
Rationale: Users need confirmation that their recording was received and is progressing.
Test Method: Process five valid recordings and verify the expected progression through uploaded, queued, processing, and completed states. Confirm that an incomplete upload does not enter analysis.
Supporting Context: Failed sessions should have an explicit failed status and an understandable explanation.
Trace: SYS-03: Video Upload and Background Processing
Priority: Must Have

FR-07: Failed Upload Recovery
System Requirement: SYS-03
Statement: If an upload fails, then the system shall retain the local recording and allow the player to retry uploading it under the same session ID.
Rationale: Temporary connectivity problems should not require repeating a drill.
Test Method: Interrupt uploads at three different progress points. Restore connectivity and verify that all three recordings upload successfully without creating additional sessions.
Supporting Context: On a failure we will restart uploading after a failure, we are not required to resume from the byte of the video where the upload previously failed.
Trace: SYS-03: Video Upload and Background Processing
Priority: Must Have

FR-08: Court-Coordinate Movement Estimates
System Requirement: SYS-04
Statement: After calibration, the system shall report the selected player’s timestamped ground position in court coordinates. Mean position error shall be at most 0.30 m on the reference set.
Rationale: Projecting the selected player’s foot position onto the court makes measurements comparable across camera angles. Following a feeder would assign coverage to the wrong player.
Test Method: Use at least 30 measured ground positions across at least three accepted setups. Select the assessed player on a preview frame. Compare the same foot reference in the estimate and label using Euclidean distance in meters. Require mean error ≤0.30 m. Report maximum and 95th-percentile error, missing references and identity switches. Use 30 preselected, visible reference points and require an estimate for each. A missing point fails that run. Keep the failed run in the report if the test is repeated.
Supporting Context: Include a feeder crossing the player and a temporary obstruction. Leave a gap when the selected track is lost. Verify no feeder positions enter the player’s profile. The legacy RVTM calls this accuracy check NFR-06.
Trace: SYS-04: Court, Player, and Ball Analysis
Priority: Must Have

FR-09: Automatic Attempt Classification
System Requirement: SYS-04
Statement: For each detected attempt, the system shall record its time, supporting evidence and one outcome: successful return, unsuccessful return, invalid feed or uncertain. On held-out video, it shall achieve macro F1 ≥0.85 for successes and failures and score at least 80% of reference-valid attempts.
Rationale: To properly assess a player’s coverage, we need to know both movement information and evidence that the player returned the ball successfully.
Test Method: Use at least 100 valid-feed attempts from at least five players, with ≥40 successes, ≥40 failures and both feed methods. Also include known invalid feeds and obscured events. Two reviewers label independently and reconcile disagreements before viewing predictions. Match detections to labeled attempts by session and event time using a tolerance fixed before testing. Compare known net feeds and out-of-zone feeds against the expected invalid label and obscured examples against the expected uncertain label. Report false acceptance of bad feeds, confusion counts, misses, extras, macro F1 and retention by feed method.
Supporting Context: A valid feed followed by a clearly missed return counts as unsuccessful. An observable feed violation is invalid. Missing evidence for the decision is uncertain. Count missed or wrongly excluded valid attempts against retention. Hold out players and sessions from tuning. The legacy RVTM calls this quality check NFR-05.
Trace: SYS-04: Court, Player, and Ball Analysis
Priority: Must Have

FR-10: Exclusion of Unusable Attempts
System Requirement: SYS-05
Statement: If an attempt is classified as uncertain or an invalid feed, then the system shall exclude it from scored-attempt counts and derived coverage metrics while retaining its exclusion reason.
Rationale: Scoring a bad feed or an obscured return would change the player’s profile for reasons unrelated to their movement. A player can flag an attempt for review while preserving the measured label.
Test Method: Use six successes, two failures, one invalid feed and one uncertain attempt. Expect eight scored attempts, 75% success and two exclusions. With only exclusions, expect zero scored and success unavailable. Flag a scored attempt and verify that its stored label, counts and active profile stay the same.
Supporting Context: Confidently observed failures remain in the denominator. Excluded attempts remain available for auditing.
Trace: SYS-05: Coverage Profiles and Results
Priority: Must Have

FR-11: Coverage Profile Generation
System Requirement: SYS-05
Statement: For each required court region and drill stage, the system shall show the scored attempt count and summarize movement and return success. If the count is below the configured minimum, it shall mark that region and stage as having insufficient data.
Rationale: The matching engine needs structured measurements that distinguish strengths, weaknesses, and missing evidence.
Test Method: With a test minimum of five, give one zone four successful returns, one failure and one invalid feed. Expect five scored attempts, 80% return success and one exclusion. Give a second zone four successes only. Expect four scored and an insufficient-data label. For timed movement, compare a labeled one-second trip between marks two meters apart with the reported 2 m/s average speed.
Supporting Context: The initial proposed minimum is five scored attempts per required region and stage, subject to pilot review. Comparisons use compatible drill versions and timing definitions.
Trace: SYS-05: Coverage Profiles and Results
Priority: Must Have

FR-12: Results and Supporting Evidence
System Requirement: SYS-05
Statement: When a player opens a completed session, the system shall display its coverage visualization, scored and excluded attempt counts, measurement limitations, and associated attempt evidence.
Rationale: Results must be understandable and traceable to the recording.
Test Method: For five completed sessions, compare counts with stored results and open the timestamped evidence. After one clip expires or is removed, verify that its attempt displays “Video unavailable” and the remaining summary still opens.
Supporting Context: Insufficient-data regions must appear distinctly from measured low-performance regions.
Trace: SYS-05: Coverage Profiles and Results
Priority: Must Have

FR-13: Candidate Eligibility and Filtering
System Requirement: SYS-06
Statement: When a player requests matches, the system shall select other registered players who have enabled discovery, published a usable compatible assessment, and meet the requester’s hard filters.
Rationale: Recommendations must be based on usable assessments and relevant preferences.
Test Method: Seed a requester, an eligible player, an unpublished profile, a withdrawn profile, an incomplete assessment and a player outside the distance filter. Verify the exact returned set. For an incomplete requester, show which drill data are missing. For a ready requester with an empty eligible pool, show “No eligible partners” and offer to review the filters. Neither case produces a ranked suggestion.
Supporting Context: Registration and a completed drill make a player eligible to publish. The player controls discoverability. Hard filters define eligibility and are applied before ranking.
Trace: SYS-06: Partner Recommendations
Priority: Must Have

FR-14: Ranked and Explained Recommendations
System Requirement: SYS-06, SYS-07
Statement: Return up to five eligible candidates in descending compatibility order. For each pair, show the court regions the partner covers well, any shared gaps and the factors that determined the score.
Rationale: Players need to understand why a proposed partner may suit them.
Test Method: Before running the scorer, hand-score at least 10 synthetic candidate sets in a separate worksheet. Apply hard filters first. For each eligible pair take the larger coverage value in each zone, average the zones, apply the frozen factor weights and sort using the documented tie rule. Compare candidate IDs, order, component values and explanation with the expected sheet. Include a tie, zero candidates, fewer than five and more than five.
Supporting Context: Example fixture on a 0–1 scale: Alex covers left/right at 0.8/0.3. Sam at 0.5/0.9 raises combined coverage to (0.8 + 0.9)/2 = 0.85. Pat at 0.8/0.3 leaves it at 0.55. With test weights of 0.60 coverage, 0.25 skill fit and 0.15 side preference, and both fit values fixed at 1, expect Sam 0.91 and Pat 0.73. The explanation should identify the right-side gain. These weights test the arithmetic and may differ from deployment weights.
Trace: SYS-06 Partner Recommendations and SYS-07 Explainable Comparisons and Recommendation History
Priority: Must Have

FR-15: Assessment Updates and Version History
System Requirement: SYS-05, SYS-06, SYS-07
Statement: When a new compatible assessment meets the sample minimum, the system shall save a new profile version. Future matches shall use the latest version the player has published. Earlier comparisons shall retain the versions used when they were generated.
Rationale: Recommendations should reflect current capabilities while preserving the evidence behind earlier results.
Test Method: Publish version 1 and save a match. Complete a qualifying second assessment. Verify that it becomes available for review and that matching switches to version 2 after publication. Reopen the first comparison and check its original profile and scoring versions. Run a failed and an insufficient assessment and verify that neither replaces the published version.
Supporting Context: Media expiration removes access to the clip. The assessment summary and its version remain available under the player’s permissions. Withdrawing a profile removes it from future searches (FR-17).
Trace: SYS-05 Coverage Profiles and Results, SYS-06 Partner Recommendations, and SYS-07 Explainable Comparisons and Recommendation History
Priority: Must Have

FR-16. Recording expiration and owner-requested video deletion

System requirements and priority — SYS-08 and SYS-05. Must have.

Behavior — An authenticated player can delete a session’s video. Remove its raw recording, evidence clips and copies in the evaluation set, including copies retained for research. A media-only request preserves the derived counts and profile versions. Show “Video unavailable” for the affected attempts. The proposed default is 30 days after upload unless the player separately consents to research retention. The proposed removal window is 24 hours from expiry or request. Confirm both windows with participants before the first field pilot.

Verification — Use a test clock and media aged 29, 30 and 31 days, with and without research consent. Check the expiration boundary and removal deadline. Repeat the cleanup and confirm no further changes. Request deletion for five sessions, including a research-consented session. Verify removal, unchanged scores, rejection of another player’s request, and continued access to an unrelated session.

FR-17. Consent and matching visibility

System requirements and priority — SYS-01, SYS-06 and SYS-08. Must have.

Behavior — Record the player’s consent before accepting drill footage for assessment. Keep a player’s profile out of other users’ suggestions until the player reviews it and enables discovery. Withdrawing discovery excludes the profile from subsequent matches. A shared summary grants no access to the underlying recording.

Verification — With two players and a captain, attempt capture without consent, then grant it. Check candidate lists before publication, after publication and after withdrawal. Verify a captain sees only authorized team summaries and that shared profiles and recommendation responses contain no footage links or private contact details.
3.2 Non-Functional Requirements
Reference setup (proposed). Use the iPhone 17 selected in the V&V plan. At the February 5 pilot, record its installed iOS version and build, app build and camera settings, then pin them for repeat runs. For the controlled benchmark, use clips up to 60 seconds, 1080p/60 fps and 50 MB, with 20 Mbps sustained upload, one active job and a warm worker. Proposed worker: four vCPUs, 16 GiB RAM, CPU-only, Ubuntu 24.04 LTS. Log actual CPU, OS image, model version and container digest. Record GPU runs separately. The 60-second clip defines a benchmark input; the production drill limit is set under C-06.

NFR-01: Analysis Turnaround Time
System Requirement: SYS-03, SYS-05
Statement: Under the controlled reference setup, the engineering target is a result visible within 60 seconds of stopping capture in at least 18 of 20 runs. For on-court release validation, measure upload separately and use the V&V target from upload acceptance to publication: median ≤5 minutes and 90th percentile ≤10 minutes.
Rationale: PB Vision reports about 30 minutes of processing for most uploaded videos, depending on length and server load \(5\). Our benchmark uses a short drill. At 20 Mbps, transferring 50 MB alone takes about 20 seconds before overhead, leaving at most 40 seconds for the rest of a one-minute run. The pilot must establish whether that budget is realistic.
Test Method: Time 20 repeat runs from recording stop to visible result. Count failures as misses. Log upload, queue wait, inference, publication and retrieval separately. At the March 12 pilot, report controlled and field timings separately, including sample counts, failures, median and 90th percentile. Document any change to the target before acceptance testing.
Supporting Context: The one-minute figure is a design target for the controlled setup. Publish observed timings with the tested clip lengths, device, software, worker and connection.
Trace: SYS-03: Video Upload and Background Processing; SYS-05 — Coverage Profiles and Results
Priority: Must Have

NFR-02: Camera Feedback Responsiveness
System Requirement: SYS-02
Statement: While camera setup is active, the system shall update its visible setup status within one second of a relevant scene change in at least 95% of tested cases.
Rationale: Delayed feedback makes camera placement confusing.
Test Method: Introduce 20 controlled changes, including camera movement and loss of required visibility. At least 19 status updates must meet the limit.
Supporting Context: Tests run on each supported phone configuration and measure from the visible scene change to the displayed response.
Trace: SYS-02: Guided Drill Recording
Priority: Must Have

NFR-03: Access Control
System Requirement: SYS-01, SYS-03, SYS-05, SYS-08
Statement: If a request lacks valid authorization for a private recording or assessment, then the system shall deny access to that resource.
Rationale: Uploaded footage and individual assessment records must not be exposed through predictable identifiers or public storage.
Test Method: Run an access matrix using synthetic accounts: signed-out user, owner, unrelated player, authorized captain and captain after access is revoked. Test private recordings, assessment details and shared summaries, including expired sessions and expired media URLs. On the same iPhone, sign out as the owner and sign in as the other player. Reopen the results and verify that cached screens expose none of the owner’s private data. Require every authorized case to succeed and every unauthorized case to return no private content.
Supporting Context: Video storage remains private, transport uses HTTPS, and temporary media URLs expire. Matching responses expose only designated profile fields, not another player’s private footage.
Trace: SYS-01 Player Accounts and Profiles, SYS-03 Video Upload and Background Processing, SYS-05 Coverage Profiles and Results, and SYS-08 Data Access, Consent, and Retention
Priority: Must Have

NFR-04: Duplicate-Processing Reliability
System Requirement: SYS-03, SYS-05
Statement: If an analysis job is retried or delivered more than once, then the system shall publish at most one completed result set for the same session ID and analysis version.
Rationale: Retries must not inflate attempt counts or corrupt profiles.
Test Method: Repeat job submission 10 times and interrupt workers during five additional runs. After recovery, verify one consistent published result set per session and version.
Supporting Context: Multiple execution attempts are acceptable; duplicate published results are not. Partial outputs must not become visible as completed profiles.
Trace: SYS-03: Video Upload and Background Processing; SYS-05 — Coverage Profiles and Results
Priority: Must Have

Traceability note. Outcome classification and court-position accuracy are acceptance criteria for FR-09 and FR-08, respectively. The existing verification matrix identifies those tests as NFR-05 and NFR-06. Those IDs are retained as aliases for the same tests.

NFR-07: First-Time User Usability
System Requirement: SYS-02, SYS-05, SYS-06
Statement: When first-time participants follow the application’s instructions, at least four of five participants shall complete camera setup, one supported recording, and results review within 15 minutes without interface assistance from the development team.
Rationale: Players should be able to use the system outside a supervised demonstration.
Test Method: Conduct five observed usability sessions and record completion time, errors, and assistance requests.
Supporting Context: A feeder may help run the drill. The criterion concerns application use, and participants may consult the app’s instructions.
Trace: SYS-02: Guided Drill Recording; SYS-05: Coverage Profiles and Results; SYS-06: Partner Recommendations
Priority: Should Have

NFR-08: Automated Regression Checks
System Requirement: SYS-03, SYS-04, SYS-05, SYS-06
Statement: When a pull request changes application code, the development pipeline shall run the designated automated checks and report failure if any required check fails.
Rationale: Changes to scoring, storage, or ranking must not silently break established behavior.
Test Method: Submit one passing change and one change containing a deliberate regression. Verify the expected pipeline results and that required checks block merging the failing change.
Supporting Context: Checks include backend tests, scoring and matching fixtures, database validation, and mobile type checking. Hardware-dependent acceptance tests remain documented manual tests.
Trace: SYS-03: Video Upload and Background Processing; SYS-04: Court, Player, and Ball Analysis; SYS-05: Coverage Profiles and Results; SYS-06: Partner Recommendations
Priority: Should Have
4. Deliverables
D-01: Installed iOS Mobile Application
Description: A working iOS application that enables users to create accounts, sign in securely, and manage player profiles. The application will provide drill instructions and tutorials, guide users through camera placement and setup validation, and support video recording and upload. Users will be able to view court-coverage assessments and partner recommendations based on their profiles and analyzed drill performance.

Requirements Satisfied: FR-01–FR-05, FR-12, FR-17, NFR-02 and NFR-07.
D-02: Backend and Processing Infrastructure
Description: A deployed backend that provides application APIs, private storage for videos and player information, a video-processing queue, analysis workers, and persistent session records. The infrastructure will support authenticated uploads, processing-status updates, recovery from interrupted or failed processing, and access controls that restrict player data and recordings to authorized users.

Requirements Satisfied: FR-06, FR-07, FR-16, FR-17, NFR-01, NFR-03 and NFR-04.
D-03: Video Analysis and Court-Coverage Pipeline
Description: An integrated video-analysis pipeline that maps player movement into court coordinates, classifies drill attempts, and excludes unusable or uncertain observations from scored results. The pipeline will generate versioned court-coverage profiles containing performance measurements, confidence information, usable sample counts, and references to supporting video footage.

Requirements Satisfied: FR-08–FR-12 and FR-15. Position and classification tests retain their legacy matrix IDs.
D-04: Partner-Matching Module
Description: A configurable partner-matching module, integrated with the mobile application, that filters eligible players and ranks potential partners using complementary court coverage and relevant profile attributes. Each recommendation will include an explanation of the measurements and compatibility factors contributing to its ranking. Recommendations will reflect updated assessment profiles as new drill results become available.

Requirements Satisfied: FR-13–FR-15, FR-17 and NFR-07.
D-05: Evaluation and Reproducibility Package
Description: The package includes source code, setup instructions, consented evaluation footage, labels, tests and the verification matrix. Before tuning, an experienced player or captain independently identifies the preferred partner for each held-out case. Rank the same eligible candidates twice, using ratings alone and then ratings plus coverage, with identical filters and a fixed tie rule. For pools of four or more eligible candidates, report how often each method places the expert’s pick in its top three, with the numerator and denominator. Report first-choice agreement separately for smaller pools. The target is at least 70% agreement and an improvement over ratings alone. In paired drills, vary test order and compare successful returns and uncovered zones under equivalent feeds. Report ties, uncertainty or no gain if observed.

Requirements Satisfied: Verification evidence for FR-01–FR-17 and active NFR-01–NFR-04, NFR-07 and NFR-08. D-05 also delivers the automated checks in NFR-08.
4.1 Development methodology
We will use eight Scrum sprints and review our Kanban board each week. Each sprint ends with an integrated result that we can demonstrate and test (ex. Integration test where a recording survives a dropped connection and produces one result). We will consider a task complete when it passes unit, integration, and end to end tests and another team member reviews the change before approving the PR. Scrum benefits the nature of our project because we can incrementally deliver working features of our end product, while still being nimble enough to react to feedback and testing results as unexpected roadblocks come up.
4.2 Verification, validation and spring schedule
The [Verification and Validation Plan](./verification-and-validation-plan.pdf) sets out the field rounds, participant roles and acceptance tests. The Requirements Verification Traceability Matrix identifies the test cases for each covered requirement. For the revised SDP, map the existing position and label tests to FR-08 and FR-09 and include the media-retention and discoverability cases in FR-16 and FR-17.

The joint spring Gantt chart shows the four workstreams and weekly tasks. Integration starts with sign-in to a stub result on January 22. The team reviews capture on February 5, upload recovery on March 12 and the full profile-to-match workflow on April 9. March 15–20 is spring break. Quiet Week includes user acceptance, regression retests and the deployed-system demo by April 30. May 3–7 is reserved for the report and handoff.
5. Standards
The team will use the following standards and guidance to structure development and evaluation. Compliance will be documented through project evidence; this plan does not claim formal certification.
5.1 ISO/IEC/IEEE 29148:2018 — Requirements Engineering
URL: https://www.iso.org/standard/72089.html

Applicability: This standard addresses requirements engineering and the information produced throughout that process. It applies to defining and maintaining the project’s scope, software requirements, and verification records \(1\).

Impact on Design and Code: Each requirement will have a unique identifier, rationale, verification method, and connection to a system capability. The team will use EARS syntax as its chosen writing method. EARS is not being presented as a requirement of this standard.

Compliance Plan: Review requirements for clarity, consistency, feasibility, and testability before each major milestone. Maintain traceability from requirements to implementation work and acceptance evidence.
5.2 ISO/IEC 25010:2023 — Product Quality Model
URL: https://www.iso.org/standard/78176.html

Applicability: This standard provides a model for specifying and evaluating software product quality. It applies to the project’s performance, reliability, security, interaction, and maintainability objectives \(2\).

Impact on Design and Code: Quality objectives will influence background processing, retry handling, access controls, understandable feedback, and separation of analysis from matching logic. The team will express selected objectives as measurable non-functional requirements.

Compliance Plan: Map relevant quality characteristics to the project’s tests and review the results at integration milestones. Record unmet targets and planned corrective actions. Corrective actions will be assessed after completion to confirm that they have addressed the deficiency.
5.3 NIST SP 800-218 — Secure Software Development Framework, Version 1.1
URL: https://csrc.nist.gov/pubs/sp/800/218/final

Applicability: This national guidance recommends secure development practices that can be incorporated into a software development lifecycle. It guides how the application manages user accounts, uploaded videos, and cloud resources \(3\).

Impact on Design and Code: The team will use managed authentication, private storage, server-side authorization, protected secrets, and dependency checks. Security-sensitive behavior will be tested alongside normal functionality, and peer review will be used to ensure sufficient security measures are taken.

Compliance Plan: Maintain a checklist of applicable practices and supporting evidence, including authorization tests and review records. Track and resolve identified vulnerabilities and release-blocking issues before demonstrations involving participant data.
6. References
\(1\) ISO, IEC, and IEEE, Systems and software engineering—Life cycle processes—Requirements engineering, ISO/IEC/IEEE 29148:2018, 2018. \(Online\). Available: https://www.iso.org/standard/72089.html. \(Accessed: Oct. 8, 2026\).

\(2\) ISO and IEC, Systems and software engineering—Systems and software Quality Requirements and Evaluation (SQuaRE)—Product quality model, ISO/IEC 25010:2023, 2023. \(Online\). Available: https://www.iso.org/standard/78176.html. \(Accessed: Oct. 8, 2026\).

\(3\) M. Souppaya, K. Scarfone, and D. Dodson, Secure Software Development Framework (SSDF) Version 1.1: Recommendations for Mitigating the Risk of Software Vulnerabilities, NIST SP 800-218, Feb. 2022. doi: 10.6028/NIST.SP.800-218. \(Online\). Available: https://csrc.nist.gov/pubs/sp/800/218/final. \(Accessed: Oct. 8, 2026\).

\(4\) A. Mavin, “EARS: Easy Approach to Requirements Syntax.” \(Online\). Available: https://alistairmavin.com/ears/. \(Accessed: Oct. 8, 2026\).

\(5\) PB Vision, “Video Uploads: Troubleshoot Upload & Processing Issues,” section “Video Is Taking Longer Than Expected.” Accessed December 8, 2026.
7. GenAI Statement
We used ChatGPT to draft our project discussions, suggest measurable acceptance criteria, and identify relevant standards and also to analyze our feedback and determine what to change and keep in our final SDP.
