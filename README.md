# CrossFit Scaling Guide - Mobile Application

A comprehensive React Native mobile application for iOS and Android that provides an exhaustive list of CrossFit workout movement scalings and adaptations. Perfect for athletes of all levels, from beginners to those recovering from injuries.

## 🎯 Features

### Core Functionality
- **Exhaustive Movement Database**: 25+ CrossFit movements across all categories
- **Detailed Scaling Options**: Multiple alternatives for each movement
- **Smart Filtering System**: Filter by physical limitation and movement category
- **Search Functionality**: Quickly find specific movements
- **Favorites System**: Save frequently used movements for quick access
- **Offline Support**: All data stored locally, works without internet

### Movement Categories
- **Gymnastics**: Pull-ups, push-ups, handstand push-ups, muscle-ups, etc.
- **Weightlifting**: Deadlifts, squats, cleans, snatches, thrusters, etc.
- **Cardio**: Running, rowing, assault bike, etc.
- **Mixed Modal**: Wall balls, kettlebell swings, etc.

### Physical Limitation Filters
- **Mobility Issues**: Scalings for limited range of motion
- **Injury/Recovery**: Safe alternatives during rehabilitation
- **Strength Limitations**: Progressive options for building strength
- **Limited Equipment**: Home workout alternatives
- **Pregnancy**: Safe modifications for expecting athletes
- **Beginner**: Entry-level alternatives
- **Senior Athletes**: Age-appropriate modifications

## 📱 Screenshots

The app features:
- Clean, modern interface with intuitive navigation
- Color-coded movement categories
- Detailed movement cards with descriptions
- Comprehensive scaling options with difficulty levels
- Equipment requirements for each scaling
- Muscle groups worked

## 🚀 Getting Started

### Prerequisites
- Node.js (v14 or higher)
- npm or yarn
- Expo CLI (installed globally)
- iOS Simulator (for Mac) or Android Studio (for Android development)
- Expo Go app on your mobile device (for testing)

### Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd crossfit-scaling-app
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm start
   ```

4. **Run on your device or simulator**
   - **iOS**: Press `i` in the terminal or scan QR code with Camera app
   - **Android**: Press `a` in the terminal or scan QR code with Expo Go app
   - **Web**: Press `w` in the terminal (for testing only)

## 📦 Building for Production

### Android APK
```bash
# Install EAS CLI
npm install -g eas-cli

# Configure EAS
eas build:configure

# Build APK
eas build --platform android --profile preview
```

### iOS App
```bash
# Build for iOS (requires Apple Developer account)
eas build --platform ios
```

### Alternative: Expo Build Service
```bash
# For Android
expo build:android

# For iOS
expo build:ios
```

## 🏗️ Project Structure

```
crossfit-scaling-app/
├── App.js                      # Main app component with navigation
├── app.json                    # Expo configuration
├── package.json                # Dependencies
├── data/
│   └── movements.js            # Complete movement database
├── screens/
│   ├── MovementsScreen.js      # Main movements list and detail view
│   ├── FiltersScreen.js        # Filter selection interface
│   ├── FavoritesScreen.js      # Saved favorites list
│   └── AboutScreen.js          # App information and usage guide
└── assets/                     # App icons and images
```

## 🎨 Customization

### Adding New Movements

Edit `data/movements.js` to add new movements:

```javascript
{
  id: 26,
  name: 'New Movement',
  category: 'gymnastics', // or 'weightlifting', 'cardio', 'mixed'
  description: 'Movement description',
  equipment: ['Equipment needed'],
  musclesWorked: ['Muscle groups'],
  scalings: [
    {
      limitation: 'strength', // or 'mobility', 'injury', etc.
      options: [
        {
          name: 'Scaling Option Name',
          description: 'How to perform the scaling',
          equipment: ['Equipment needed'],
          difficulty: 'beginner', // or 'intermediate', 'advanced'
        }
      ]
    }
  ]
}
```

### Adding New Limitation Types

Edit the `limitationTypes` array in `data/movements.js`:

```javascript
{
  id: 'new_limitation',
  name: 'Display Name',
  icon: 'ionicon-name'
}
```

## 🛠️ Technologies Used

- **React Native**: Cross-platform mobile framework
- **Expo**: Development platform and build service
- **React Navigation**: Navigation library
- **AsyncStorage**: Local data persistence
- **Ionicons**: Icon library

## 📖 Usage Guide

### For Athletes

1. **Browse Movements**: Explore the complete list in the Movements tab
2. **Apply Filters**: Use the Filters tab to find movements for your specific needs
3. **View Details**: Tap any movement to see all scaling options
4. **Save Favorites**: Tap the heart icon to save movements you use frequently
5. **Search**: Use the search bar to quickly find specific movements

### For Coaches

This app is perfect for:
- Programming workouts for athletes with different abilities
- Finding appropriate scalings during class
- Teaching progression paths for complex movements
- Accommodating injuries and limitations

## 🔒 Privacy

- All data is stored locally on your device
- No user data is collected or transmitted
- No internet connection required after installation
- No account or login required

## ⚠️ Disclaimer

This app provides general scaling suggestions and should not replace professional medical advice. Always consult with a qualified CrossFit coach or healthcare provider before attempting new exercises, especially if you have injuries or medical conditions.

## 🤝 Contributing

To contribute to this project:
1. Add new movements to the database
2. Improve scaling descriptions
3. Add more limitation categories
4. Enhance UI/UX
5. Report bugs or suggest features

## 📄 License

This project is open source and available for personal and commercial use.

## 🆘 Support

For issues, questions, or suggestions:
- Check the About tab in the app for usage instructions
- Review this README for technical documentation
- Consult with a CrossFit coach for movement-specific questions

## 🎯 Future Enhancements

Potential features for future versions:
- Video demonstrations for each scaling
- Custom workout builder
- Progress tracking
- Community-submitted scalings
- Integration with workout tracking apps
- Multi-language support
- Dark mode

## 📱 Compatibility

- **iOS**: iOS 13.0 or higher
- **Android**: Android 5.0 (API 21) or higher
- **Tablets**: Fully supported on both platforms

---

**Made with ❤️ for the CrossFit community**