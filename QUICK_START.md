# Quick Start Guide - CrossFit Scaling App

## 🚀 Your App is Ready!

The CrossFit Scaling Guide application has been successfully created and is now running!

## 📱 Access Your App

### Development Server
Your Expo development server is running at:
**https://8081-2291fc9f-608e-41b5-a9e1-135b13703add.proxy.daytona.works**

### Testing Options

#### Option 1: Test on Your Phone (Recommended)
1. **Install Expo Go** on your phone:
   - iOS: [App Store](https://apps.apple.com/app/expo-go/id982107779)
   - Android: [Play Store](https://play.google.com/store/apps/details?id=host.exp.exponent)

2. **Open Expo Go** and scan the QR code from the terminal

3. **The app will load** on your device

#### Option 2: Test in Browser (Limited)
1. Visit the development server URL above
2. Click on "Open in browser" or press 'w' in the terminal
3. Note: Some features may not work in browser

#### Option 3: iOS Simulator (Mac only)
```bash
# In the terminal, press 'i'
# Or run:
npm run ios
```

#### Option 4: Android Emulator
```bash
# Start Android emulator first, then press 'a' in terminal
# Or run:
npm run android
```

## 📋 What's Included

### ✅ Complete Features
- **25+ CrossFit Movements** with detailed descriptions
- **100+ Scaling Options** across all movements
- **7 Physical Limitation Categories**:
  - Mobility Issues
  - Injury/Recovery
  - Strength Limitations
  - Limited Equipment
  - Pregnancy
  - Beginner
  - Senior Athlete
- **4 Movement Categories**:
  - Gymnastics (Pull-ups, Push-ups, Handstand Push-ups, etc.)
  - Weightlifting (Deadlifts, Squats, Cleans, Snatches, etc.)
  - Cardio (Running, Rowing, Assault Bike, etc.)
  - Mixed Modal (Wall Balls, Kettlebell Swings, etc.)
- **Smart Filtering System**
- **Search Functionality**
- **Favorites Management**
- **Offline Support**

### 📱 App Screens
1. **Movements** - Browse and search all movements
2. **Filters** - Customize by category and limitation
3. **Favorites** - Quick access to saved movements
4. **About** - App information and usage guide

## 🎯 Next Steps

### For Development
```bash
# The server is already running. To restart:
npm start

# To run on specific platform:
npm run ios      # iOS simulator
npm run android  # Android emulator
npm run web      # Web browser
```

### For Building Production Apps

#### Android APK
```bash
# Install EAS CLI
npm install -g eas-cli

# Login to Expo
eas login

# Configure and build
eas build:configure
eas build --platform android --profile preview
```

#### iOS App
```bash
# Requires Apple Developer account
eas build --platform ios
```

See **INSTALLATION.md** for detailed build instructions.

## 📖 Documentation

- **README.md** - Complete project overview
- **INSTALLATION.md** - Detailed installation and build guide
- **USER_GUIDE.md** - Comprehensive user manual
- **QUICK_START.md** - This file

## 🎨 Customization

### Add More Movements
Edit `data/movements.js` to add new movements:
```javascript
{
  id: 26,
  name: 'Your Movement',
  category: 'gymnastics',
  description: 'Description here',
  equipment: ['Equipment'],
  musclesWorked: ['Muscles'],
  scalings: [...]
}
```

### Modify Colors
Edit the StyleSheet in each screen file to change colors:
- Primary: `#2c3e50` (Dark blue)
- Accent: `#e74c3c` (Red)
- Success: `#2ecc71` (Green)
- Warning: `#f39c12` (Orange)

## 🔧 Troubleshooting

### Server won't start
```bash
# Clear cache
npm start -- --clear
```

### Module not found
```bash
# Reinstall dependencies
rm -rf node_modules
npm install
```

### Can't connect on phone
- Ensure phone and computer are on same WiFi
- Try tunnel mode: `npm start -- --tunnel`

## 📊 Project Structure

```
crossfit-scaling-app/
├── App.js                    # Main app with navigation
├── data/
│   └── movements.js          # Movement database (25+ movements)
├── screens/
│   ├── MovementsScreen.js    # Main movements list
│   ├── FiltersScreen.js      # Filter interface
│   ├── FavoritesScreen.js    # Saved favorites
│   └── AboutScreen.js        # App info
└── Documentation files
```

## 🎓 Learning Resources

- [Expo Documentation](https://docs.expo.dev/)
- [React Native Docs](https://reactnative.dev/)
- [React Navigation](https://reactnavigation.org/)

## 💡 Tips

1. **Test on real device** for best experience
2. **Use filters** to find relevant movements quickly
3. **Save favorites** for frequently used scalings
4. **Read USER_GUIDE.md** for detailed usage instructions
5. **Check INSTALLATION.md** for build instructions

## 🆘 Need Help?

1. Check the documentation files
2. Review error messages in terminal
3. Visit [Expo Forums](https://forums.expo.dev/)
4. Search [Stack Overflow](https://stackoverflow.com/questions/tagged/expo)

## ✨ Features Highlights

### For Athletes
- Find appropriate scalings for any limitation
- Progress safely toward full movements
- Build personalized workout library
- Works completely offline

### For Coaches
- Quick reference during classes
- Program for different ability levels
- Show athletes proper progressions
- Accommodate injuries and limitations

### For Home Workouts
- Filter by "Limited Equipment"
- Many bodyweight-only options
- No gym membership needed
- Train anywhere, anytime

## 🎉 You're All Set!

Your CrossFit Scaling Guide app is ready to use. Start exploring movements, apply filters, and find the perfect scalings for your needs!

**Happy Training! 💪**

---

**Development Server**: https://8081-2291fc9f-608e-41b5-a9e1-135b13703add.proxy.daytona.works
**Status**: ✅ Running
**Platform**: React Native with Expo
**Compatibility**: iOS 13+, Android 5.0+