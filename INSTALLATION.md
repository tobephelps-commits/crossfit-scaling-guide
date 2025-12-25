# Installation and Build Guide

This guide provides detailed instructions for installing, running, and building the CrossFit Scaling Guide mobile application.

## Table of Contents
1. [Development Setup](#development-setup)
2. [Running the App](#running-the-app)
3. [Building for Production](#building-for-production)
4. [Troubleshooting](#troubleshooting)

## Development Setup

### Prerequisites

Before you begin, ensure you have the following installed:

#### Required Software
- **Node.js** (v14 or higher): [Download here](https://nodejs.org/)
- **npm** (comes with Node.js) or **yarn**
- **Git**: [Download here](https://git-scm.com/)

#### For iOS Development (Mac only)
- **Xcode** (latest version from Mac App Store)
- **Xcode Command Line Tools**:
  ```bash
  xcode-select --install
  ```
- **CocoaPods**:
  ```bash
  sudo gem install cocoapods
  ```

#### For Android Development
- **Android Studio**: [Download here](https://developer.android.com/studio)
- **Android SDK** (installed via Android Studio)
- **Java Development Kit (JDK)** 11 or higher

#### Mobile Testing
- **Expo Go App**:
  - iOS: [Download from App Store](https://apps.apple.com/app/expo-go/id982107779)
  - Android: [Download from Play Store](https://play.google.com/store/apps/details?id=host.exp.exponent)

### Step-by-Step Installation

1. **Navigate to the project directory**
   ```bash
   cd crossfit-scaling-app
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```
   
   Or with yarn:
   ```bash
   yarn install
   ```

3. **Verify installation**
   ```bash
   npm start
   ```
   
   You should see the Expo DevTools open in your browser.

## Running the App

### Method 1: Using Expo Go (Recommended for Testing)

This is the easiest way to test the app on your physical device.

1. **Start the development server**
   ```bash
   npm start
   ```

2. **Scan the QR code**
   - **iOS**: Open the Camera app and scan the QR code
   - **Android**: Open the Expo Go app and scan the QR code

3. **The app will load on your device**

### Method 2: Using iOS Simulator (Mac only)

1. **Start the development server**
   ```bash
   npm start
   ```

2. **Press `i` in the terminal** or click "Run on iOS simulator" in Expo DevTools

3. **The iOS Simulator will launch** with the app

### Method 3: Using Android Emulator

1. **Start Android Studio and launch an emulator**
   - Open Android Studio
   - Go to AVD Manager
   - Start an Android Virtual Device

2. **Start the development server**
   ```bash
   npm start
   ```

3. **Press `a` in the terminal** or click "Run on Android device/emulator" in Expo DevTools

### Method 4: Web Browser (Limited Testing)

```bash
npm start
# Press 'w' in the terminal
```

**Note**: Web version is for testing only. Some features may not work as expected.

## Building for Production

### Option 1: Using EAS Build (Recommended)

EAS (Expo Application Services) is the modern way to build Expo apps.

#### Setup EAS

1. **Install EAS CLI**
   ```bash
   npm install -g eas-cli
   ```

2. **Login to Expo**
   ```bash
   eas login
   ```

3. **Configure EAS**
   ```bash
   eas build:configure
   ```

#### Build for Android

**APK (for testing/distribution)**
```bash
eas build --platform android --profile preview
```

**AAB (for Google Play Store)**
```bash
eas build --platform android --profile production
```

#### Build for iOS

**Development Build**
```bash
eas build --platform ios --profile development
```

**Production Build (requires Apple Developer account)**
```bash
eas build --platform ios --profile production
```

### Option 2: Using Classic Expo Build

#### Android APK
```bash
expo build:android -t apk
```

#### Android App Bundle (for Play Store)
```bash
expo build:android -t app-bundle
```

#### iOS (requires Apple Developer account)
```bash
expo build:ios
```

### Option 3: Ejecting to React Native CLI (Advanced)

If you need full control over native code:

```bash
expo eject
```

**Warning**: This is irreversible and requires knowledge of native iOS/Android development.

## Distribution

### Android

#### Google Play Store
1. Build AAB using EAS or Expo build
2. Create a Google Play Developer account ($25 one-time fee)
3. Upload AAB to Play Console
4. Fill in store listing details
5. Submit for review

#### Direct APK Distribution
1. Build APK using EAS or Expo build
2. Download the APK file
3. Share the APK file directly with users
4. Users must enable "Install from Unknown Sources" on their device

### iOS

#### App Store
1. Build IPA using EAS or Expo build
2. Have an Apple Developer account ($99/year)
3. Upload to App Store Connect
4. Fill in app information
5. Submit for review

#### TestFlight (Beta Testing)
1. Build IPA using EAS
2. Upload to App Store Connect
3. Add beta testers
4. Distribute via TestFlight

## Troubleshooting

### Common Issues

#### "Metro bundler error"
```bash
# Clear cache and restart
npm start -- --clear
```

#### "Module not found"
```bash
# Reinstall dependencies
rm -rf node_modules
npm install
```

#### iOS Simulator not opening
```bash
# Reset simulator
xcrun simctl erase all
```

#### Android emulator issues
- Ensure Android Studio is properly installed
- Check that ANDROID_HOME environment variable is set
- Verify emulator is running before starting Expo

#### "Expo Go app not connecting"
- Ensure phone and computer are on the same WiFi network
- Try using tunnel mode: `npm start -- --tunnel`
- Disable firewall temporarily

### Build Issues

#### EAS Build fails
```bash
# Check build logs
eas build:list

# View specific build
eas build:view [build-id]
```

#### Out of memory during build
- Close other applications
- Increase Node memory: `export NODE_OPTIONS=--max_old_space_size=4096`

### Performance Issues

#### Slow app performance
- Enable production mode
- Optimize images
- Remove console.log statements
- Use React DevTools Profiler

## Environment Variables

Create a `.env` file if needed:

```bash
API_URL=https://your-api.com
ENVIRONMENT=production
```

## Testing

### Run on multiple devices
```bash
# iOS
npm run ios

# Android
npm run android

# Web
npm run web
```

### Debug mode
```bash
# Enable remote debugging
npm start
# Shake device or press Cmd+D (iOS) / Cmd+M (Android)
# Select "Debug Remote JS"
```

## Additional Resources

- [Expo Documentation](https://docs.expo.dev/)
- [React Native Documentation](https://reactnative.dev/)
- [EAS Build Documentation](https://docs.expo.dev/build/introduction/)
- [React Navigation Documentation](https://reactnavigation.org/)

## Support

If you encounter issues not covered here:
1. Check the [Expo Forums](https://forums.expo.dev/)
2. Search [Stack Overflow](https://stackoverflow.com/questions/tagged/expo)
3. Review [GitHub Issues](https://github.com/expo/expo/issues)

---

**Happy Building! 🚀**