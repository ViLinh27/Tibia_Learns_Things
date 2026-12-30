# OC Tinder App

- How to approach building a Tinder clone in Android Studio with modern scalable architecture
  - Kotlin
  - Jetpack Compose
  - FIrebase

---

## Tech stack recommendations

### Language

- Kotlin
- Standard for modern android
- Java's garbage disposal is annoying

### UI Framework

- Jetpack Compose
- Makes building smooth card-swiping animations / gestures handling way cleaner than legacy XML layouts

### Architecture

- MVVM paired with Clean Architecture and Hilt or Koin for dependency injection
  - Model- View- ViewModel

### Backend and Database

- Firebase
  - authentification for logins
  - Cloud Firestore for user profiles and matches
  - Firebase Storage for profile photos

### Image Loading

- Coil
  - Lightweight
  - built specifically for Kotlin and Compose

---

## Core Architecture and Steps to Build

1. ### Project Setup and Dependencies

- #### Create new Empty Activity
  - Compose
  - Project in Android Studio with minimum of SDK 24
- #### Connect the project to a new Firebase project
  - using built-in Firebase Assistant
  - Tools > Firebase
- #### Add Gradle Dependencies
  - for Navigation Compose, Coil and Firebase
    - Auth, Firestore, Storage
  - and your chosen dependency injection library

2. ### Authentification and Profile Creation

- #### Auth
  - Enable Email/ Password or GOogle Sign-in in the Firebase Console
- #### Onboarding
  - Create multi-Step registration screen
    - where users upload photos to Firebase Storage and save their bio, age, gender, and preferences as document in a users collection in Firestore

3. ### Swipe Card Deck

- #### UI and Gestures
  - In Jetpack Compose:
    - build a stacked card layout using `Box`.
    - Attach a `pointerInput` modifier with `detectDragGestures` to track horizontal drag offsets(`offsetX`) and calculate card rotation **dynamically**.
- #### Swipe Logic
  - If user drags past set threshhold (30% screen width for ex)
    - animate the card **off-screen** and trigger a "Like" or "Pass" event in your ViewModel.
  - Also include bottom action buttons for accessibility

4. ### Matching Algorithm (FireStore)

- #### Recording Swipes
  - When User A swipes right on User B, record User B's ID in a `swipes` subcollection under User A's document
    - and ensure User B won't appear in User A's deck again
- #### Detecting Matches
  - Check if User A's ID already exists in User B's likes list.
    - if it does, create new document in a top-level `matches` collection containing both user IDs and trigger a `It's a Match` overlay

5. ### Real-Time Chat

- #### Query the `matches` collection
  - to displayh a list of mutual connections
- #### Inside each match document...
  - create a `messages` subcollection
  - Use Firestore's `addSnapshotListener` (converted to a Kotlin `Flow`), so messages apear **instantaneously** for both users

---

## Helpful References

### Open Source

- In r/Kotlin, someone mentioned a [github repo](https://github.com/LukeKotlin/tinder-clone-kotlin) for a Tinder Clone that was clean and well documented
- could work as starter?
- video course on youtube that oculd help: [youtube playlist](https://www.youtube.com/playlist?list=PLxabZQCAe5fio9dm1Vd0peIY6HLfo5MCf)

### Step by Step courses

- Udemy has guided video tutorial course
- TutorialsPoint also has a payed course but in Java

---

## Consider the Following

1. Get the Tinder clone functionality first before implementing anything OC related
2. Look up to see if it would be possible to poison images against LLMs in code projects

- The popular ones don't have public APIs

3. Document EXTENSIVELY
