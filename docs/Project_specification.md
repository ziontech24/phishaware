# PhishAware — Project Specification

## 1. Project Overview

PhishAware is an accessibility-first, privacy-conscious phishing detection tool designed to help people identify potentially malicious URLs and suspicious messages.

Users can submit a URL or paste a suspicious SMS, email, or chat message for analysis. The system examines available evidence, explains suspicious indicators in simple language, and recommends practical steps to help users stay safe.

PhishAware is designed for people with different abilities, technical backgrounds, and levels of digital literacy. Its main purpose is to make phishing detection and security guidance understandable and accessible to everyone.

Rather than functioning as a separate learning website, PhishAware provides brief, relevant security explanations as part of each analysis result. These explanations help users understand why something may be dangerous and recognize similar warning signs in future messages.

**Core principle: Detect suspicious content, explain the evidence, and guide users toward safer decisions.**

## 2. Problem Statement

Phishing attacks often use deceptive links, impersonation, urgency, threats, and requests for sensitive information to manipulate people into taking unsafe actions.

Although security tools can help identify suspicious content, their results may be difficult for non-technical users to understand. Some tools also provide limited practical guidance or fail to adequately consider accessibility and privacy.

PhishAware addresses these challenges by combining:

* Analysis of suspicious URLs and messages.
* Evidence-based detection with understandable explanations.
* Clear and practical safety recommendations.
* Accessible interaction for people with different abilities.
* Privacy-conscious processing of submitted information.

The goal is not only to flag potential threats but also to help users understand the warning signs and make more informed security decisions.

## 3. Project Objectives

PhishAware aims to:

1. Analyze URLs for potentially suspicious or dangerous characteristics.
2. Analyze pasted SMS messages, emails, and chat messages for phishing indicators.
3. Explain detected indicators in plain, understandable language.
4. Recommend appropriate actions based on the available evidence.
5. Provide a brief, relevant reminder that helps users recognize similar phishing attempts in the future.
6. Support keyboard navigation, screen readers, and other accessibility needs.
7. Minimize the collection, exposure, and retention of user-submitted information.
8. Communicate detection uncertainty and limitations honestly.
9. Establish a foundation for future English and Amharic language support.
10. Provide a maintainable, tested, and documented application that demonstrates practical web development and cybersecurity skills.

## 4. Target Users

PhishAware is intended for:

* General internet users.
* Students and educators.
* People with limited cybersecurity knowledge.
* People who need simple, direct security explanations.
* Blind and visually impaired users.
* Deaf and hard-of-hearing users.
* People who benefit from accessible interfaces and clear instructions.
* Anyone who wants to assess a suspicious link or message before acting on it.

The application must not assume that users have advanced technical knowledge.

Its explanations should use everyday language, avoid unnecessary technical terms, and provide practical guidance without blaming or embarrassing users who may have encountered a phishing attempt.

## 5. Core Features

### 5.1 URL Analysis

Users can submit a URL for analysis.

The detection engine will examine available characteristics, such as:

* Unusual or misleading domain names.
* Lookalike domains and possible impersonation.
* Suspicious use of subdomains.
* Unusual URL structures or encoding.
* Potentially deceptive URL patterns.
* Other indicators supported by the implemented detection rules.

The system will explain which characteristics were observed and why they may be suspicious.

The initial implementation will analyze the submitted URL without automatically opening or navigating to the destination.

A suspicious characteristic alone does not prove that a website is malicious. Results must reflect the strength and limitations of the available evidence.

### 5.2 Message Analysis

Users can paste suspicious SMS messages, emails, or chat messages.

The system will examine the text for potential phishing and social-engineering indicators, including:

* Urgent demands for immediate action.
* Threats involving accounts, payments, or access to services.
* Requests for passwords, verification codes, financial information, or other sensitive data.
* Attempts to impersonate a trusted person, company, or institution.
* Suspicious links or mismatches between a claimed organization and a provided URL.
* Unusual requests to send money or bypass normal procedures.
* Other suspicious language patterns supported by the detection rules.

The system will explain the specific indicators found rather than simply labeling a message as malicious.

Where appropriate, users should be able to assess a message even when it contains no URL.

The presence of an individual indicator does not automatically prove that a message is fraudulent. The assessment should consider the available evidence and communicate uncertainty.

### 5.3 Explainable Analysis Results

Every completed analysis should provide a clear result that helps users understand the potential risk and decide what to do next.

Possible result categories are:

* **Potentially malicious:** The available evidence contains strong indicators of malicious or deceptive activity.
* **Suspicious:** One or more warning signs were detected, but the evidence is not sufficient for a stronger conclusion.
* **No obvious threat detected:** The implemented checks did not identify clear warning signs. This does not guarantee that the content is safe.
* **Unable to determine:** The system could not produce a sufficiently reliable assessment from the available information.

Results should include the following elements where applicable:

1. **Assessment:** A clear summary of the analysis.
2. **Evidence:** The specific URL characteristics or message content that triggered concern.
3. **Plain-language explanation:** Why each finding may indicate a threat.
4. **Recommended action:** Practical steps the user can take.
5. **Future warning sign:** A brief reminder that helps the user recognize a similar tactic in the future.
6. **Limitations:** Relevant uncertainty or missing evidence that could affect the assessment.

For example, if a message threatens to suspend an account unless the recipient clicks a link immediately, the result might explain:

* **What was detected:** The message uses urgency and threatens account suspension.
* **Why it matters:** Scammers may pressure people into acting before they have time to verify a request.
* **What to do:** Do not click the link or provide personal information. Visit the organization's official website independently or contact it through a trusted channel.
* **Remember for next time:** Messages that combine urgent threats with unexpected links deserve extra caution.

The application must not claim certainty when the evidence does not justify it. A numerical risk score may be considered later, but it must not replace understandable evidence and practical recommendations.

### 5.4 Accessible User Interface

Accessibility will be considered throughout design, implementation, and testing.

The interface should include:

* Semantic HTML and meaningful page structure.
* Keyboard-accessible controls and navigation.
* Screen-reader-compatible labels and instructions.
* Clear input labels and helpful validation messages.
* Sufficient text and interface contrast.
* Visible keyboard focus indicators.
* Accessible announcements when analysis results appear.
* Text-based warnings and explanations.
* Error messages that explain how to correct a problem.
* Responsive layouts for different screen sizes.

Important information must not be communicated through color, sound, or visual indicators alone.

The project will use WCAG 2.2 Level AA as its accessibility target. Conformance will not be claimed until appropriate evaluation and testing have been completed.

### 5.5 Privacy-Conscious Processing

PhishAware will minimize the collection and retention of submitted information.

The initial release should:

* Avoid unnecessary accounts and personal-data collection.
* Avoid storing submitted messages and URLs unless storage is necessary and explicitly designed.
* Avoid logging raw user-submitted content unnecessarily.
* Validate submitted data before processing.
* Protect configuration values and secrets.
* Clearly disclose external services that receive submitted information.
* Avoid transmitting submitted content to third parties without appropriate disclosure.
* Handle errors without exposing sensitive information.
* Document relevant processing and retention practices.

Privacy protections must be reflected in the implementation, not merely described in the documentation.

### 5.6 Contextual Security Guidance

PhishAware will include short, relevant security explanations as part of its detection results.

The purpose is to help users understand the warning signs behind a particular assessment and recognize similar tactics in the future.

Examples include explaining why unexpected verification-code requests, urgent payment demands, misleading domains, or threats about account suspension can be suspicious.

This feature is part of the detection and protection workflow. **The initial product will not be a separate cybersecurity learning website, online course platform, or quiz application.**

The guidance should be concise, understandable, and directly related to the evidence identified during analysis.

### 5.7 Language Support

The initial version will use English for its interface, analysis results, and security explanations.

Amharic support is planned for a future release.

Language expansion will require appropriate translations and testing to ensure that warnings, explanations, and recommendations remain accurate and understandable.

## 6. Technology Stack

### 6.1 Frontend

* **React:** Build the user interface using reusable components.
* **JavaScript:** Implement frontend behavior and application logic.
* **Vite:** Support development and production builds.
* **CSS:** Create a responsive and accessible visual design.

### 6.2 Backend

* **Python:** Implement the analysis logic and supporting services.
* **FastAPI:** Provide the backend API.
* **Pydantic:** Validate API request and response data.
* **Pytest:** Test backend functionality.

### 6.3 Development and Version Control

* Git for version control.
* GitHub for repository hosting and collaboration.
* Visual Studio Code for development.
* GitHub Actions for automated testing in a later milestone.

Additional detection libraries and threat-intelligence services may be evaluated when there is a clear technical need and their security, privacy, reliability, and cost implications have been considered.

## 7. Initial System Design

The initial application will contain three primary layers.

### 7.1 Frontend

The frontend will:

* Allow users to submit a URL or paste a suspicious message.
* Validate inputs where appropriate before submission.
* Send analysis requests to the backend.
* Display the assessment, evidence, explanations, and recommended actions.
* Provide accessible loading, success, and error states.

### 7.2 Backend API

The backend will:

* Receive and validate analysis requests.
* Apply input-size and format restrictions.
* Coordinate the appropriate detection process.
* Return structured and consistent analysis results.
* Handle errors safely.
* Avoid unnecessary retention of submitted content.

### 7.3 Detection and Explanation Engine

The detection engine will analyze submitted URLs and messages using locally implemented rules in the initial release.

It will identify supported indicators and produce structured findings.

An explanation component will translate those findings into plain-language descriptions and relevant safety recommendations. Explanations must correspond to observed evidence rather than inventing reasons for a classification.

The frontend and backend will communicate through a documented API contract.

External threat intelligence and machine-learning-assisted detection may be considered in later versions. Any additional method must be evaluated for reliability, privacy, and security before integration.

## 8. Privacy and Security Requirements

The implementation must follow these requirements:

* Do not automatically navigate to submitted URLs.
* Validate input on the backend, even when frontend validation is also provided.
* Apply reasonable input-size and processing limits.
* Avoid unnecessary storage of submitted messages, URLs, and other potentially sensitive information.
* Do not log raw submitted content unnecessarily.
* Never commit API keys, passwords, or other secrets to the repository.
* Disclose external data processing and sharing before introducing services that transmit user content.
* Handle malformed input and unexpected errors safely.
* Avoid returning internal implementation details or sensitive information in error responses.
* Communicate uncertainty and detection limitations honestly.
* Test detection rules against benign examples to reduce unnecessary false alarms.
* Document known limitations and relevant privacy decisions.
* Protect against server-side request forgery (SSRF) if external URL retrieval is introduced in the future.

Because the initial URL analysis will not automatically retrieve the submitted destination, external URL fetching and its associated SSRF risks are outside the initial detection workflow. Any later feature that retrieves URLs must introduce appropriate security controls before release.

## 9. Project Scope and Roadmap

### 9.1 Initial Release

The initial release will focus on delivering a reliable and usable URL and message analysis workflow.

It will include:

* URL analysis using local detection rules.
* Pasted-message analysis for SMS, email, and chat content.
* Structured analysis results.
* Evidence-based, plain-language explanations.
* Practical safety recommendations.
* Brief contextual reminders about detected phishing tactics.
* An accessible and responsive user interface.
* Privacy-conscious request processing.
* Backend input validation and defensive error handling.
* Automated tests for the main detection and API functionality.
* Documentation covering installation, usage, limitations, and privacy.

The priority is to implement these features properly before expanding the scope.

### 9.2 Future Enhancements

Potential future improvements include:

* Amharic interface and explanation support.
* Additional language support.
* External threat-intelligence integration.
* Machine-learning-assisted detection.
* Improved detection of new and evolving phishing techniques.
* Additional analysis methods supported by reliable evidence.

These improvements will be evaluated after the initial release is working reliably.

### 9.3 Future Feature: Voice-Message Phishing Analysis

**Priority:** Planned for a future major version; not included in the initial release.

#### Purpose

PhishAware may later support the analysis of potentially fraudulent voice messages.

The feature will examine the message's transcribed content and, when provided, relevant contextual information such as a phone number, URL, email address, or claimed organization.

Its purpose will be to identify observable indicators of phishing, impersonation, and social engineering—not to determine whether a speaker is honest based on their voice.

#### Proposed Workflow

1. Allow users to upload a supported voice-message audio file.
2. Validate the file format, size, and duration.
3. Convert the audio into text using a suitable speech-to-text system.
4. Display the transcript and allow users to correct recognition errors.
5. Analyze the transcript using the message-detection engine.
6. Optionally analyze related information, such as a caller's phone number, a URL, an email address, the claimed organization, or relevant message context.
7. Combine the available findings without treating unverified information as proof of identity.
8. Present the assessment, supporting evidence, plain-language explanations, and recommended safety actions.

The voice feature will reuse PhishAware's existing explainable-results approach rather than introducing a separate learning platform.

#### Validation Principles

* A phone number, email address, or URL must not be treated as proof of a person's identity.
* Caller ID may be spoofed, and legitimate accounts or communication channels may be compromised.
* Speech-recognition errors must be acknowledged, and users must be able to review the transcript.
* The system must distinguish observed evidence from assumptions.
* The absence of detected warning signs must not be presented as proof that a message is safe.
* Accents, emotions, speaking styles, and other voice characteristics must not be treated as reliable indicators of dishonesty.
* Results must communicate uncertainty and the limitations of the available evidence.

#### Accessibility and Privacy

The future feature should:

* Provide a readable transcript and accessible analysis results.
* Support keyboard navigation and screen-reader-compatible controls.
* Avoid relying exclusively on audio or visual indicators.
* Restrict accepted audio formats, file sizes, and recording durations.
* Avoid unnecessary retention of uploaded audio and transcripts.
* Disclose external speech-processing services and their data-handling implications before users submit recordings.
* Protect uploaded files during processing.
* Remove temporary audio data when processing is complete, subject to documented operational requirements.

#### Implementation Dependencies

Voice-message analysis will be considered after URL analysis, message analysis, explainable results, and the core accessibility and privacy requirements are functioning reliably.

Implementation will require a suitable speech-to-text solution, secure file handling, audio validation, privacy controls, and tests covering transcription errors, detection behavior, and accessibility.

The feature's usefulness will be evaluated by the quality of its evidence-based warnings and guidance—not by unsupported claims about a speaker's identity or intentions.

## 10. Limitations

PhishAware cannot guarantee that every phishing attempt will be detected.

Its results depend on the submitted content, available evidence, implemented detection rules, and any external intelligence sources introduced in the future.

In particular:

* New or carefully disguised phishing attempts may not be detected.
* Legitimate messages may sometimes be flagged as suspicious.
* Suspicious indicators do not always prove malicious intent.
* A result stating that no obvious threat was detected does not establish that a URL or message is safe.
* URL characteristics alone cannot establish the full safety of a destination.
* Contact information alone cannot establish the identity of a sender or caller.
* Accessibility and privacy goals require implementation and testing before claims of conformance or effectiveness can be made.

The application must communicate these limitations clearly and avoid creating a false sense of security.

## 11. Testing and Quality Assurance

Testing will be performed throughout development.

The project will include:

* Unit tests for URL and message detection rules.
* Tests using suspicious and benign examples.
* Backend request and response validation tests.
* Tests for malformed input, empty submissions, and oversized content.
* API error-handling tests.
* Frontend component and interaction tests.
* Integration tests for the frontend-backend analysis workflow.
* Keyboard-navigation checks.
* Relevant screen-reader and accessibility checks.
* Tests confirming that submitted content is not unnecessarily retained or logged.

Automated tests will be run locally and, when the CI workflow is introduced, through GitHub Actions.

Detection quality will be assessed using representative test cases. Any reported performance measurements must be supported by documented testing rather than assumptions.

## 12. Success Criteria

The initial release will be considered successful when:

1. Users can submit URLs and receive structured analysis results.
2. Users can paste suspicious messages and receive structured analysis results.
3. Results identify relevant indicators and explain them in understandable language.
4. Results provide practical safety recommendations and contextual reminders.
5. The system communicates uncertainty without guaranteeing safety.
6. Backend validation and defensive error handling are implemented and tested.
7. Core interactions can be completed using a keyboard.
8. Relevant screen-reader and accessibility checks have been performed.
9. Automated tests cover the main detection rules, API behavior, and critical user workflows.
10. Submitted content is processed according to documented privacy requirements.
11. Installation and usage instructions are available in the repository.
12. The application has a documented architecture, scope, limitations, and future roadmap.

## 13. Project Direction

PhishAware will prioritize reliable phishing detection, understandable explanations, practical safety guidance, accessibility, and privacy.

The initial goal is to build a working tool that helps people assess suspicious URLs and messages and understand the evidence behind the results.

Future features, including voice-message analysis and additional language support, will be introduced only after the core functionality is established and tested.

**PhishAware's defining approach is to help people understand a potential threat and choose a safer next step—not simply display a warning.**
