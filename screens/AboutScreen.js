import React from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  SafeAreaView,
  Linking,
  TouchableOpacity,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';

export default function AboutScreen() {
  return (
    <SafeAreaView style={styles.container}>
      <ScrollView style={styles.scrollView}>
        <View style={styles.header}>
          <Ionicons name="fitness" size={64} color="#e74c3c" />
          <Text style={styles.appName}>CrossFit Scaling Guide</Text>
          <Text style={styles.version}>Version 1.0.0</Text>
        </View>

        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="information-circle" size={24} color="#3498db" />
            <Text style={styles.sectionTitle}>About This App</Text>
          </View>
          <Text style={styles.sectionText}>
            CrossFit Scaling Guide is a comprehensive mobile application designed to help athletes
            of all levels find appropriate scaling options for CrossFit movements. Whether you're
            dealing with mobility issues, recovering from injury, or just starting your fitness
            journey, this app provides detailed alternatives and modifications for every movement.
          </Text>
        </View>

        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="star" size={24} color="#f39c12" />
            <Text style={styles.sectionTitle}>Features</Text>
          </View>
          <View style={styles.featureList}>
            <View style={styles.featureItem}>
              <Ionicons name="checkmark-circle" size={20} color="#2ecc71" />
              <Text style={styles.featureText}>
                Exhaustive list of CrossFit movements across all categories
              </Text>
            </View>
            <View style={styles.featureItem}>
              <Ionicons name="checkmark-circle" size={20} color="#2ecc71" />
              <Text style={styles.featureText}>
                Multiple scaling options for each movement
              </Text>
            </View>
            <View style={styles.featureItem}>
              <Ionicons name="checkmark-circle" size={20} color="#2ecc71" />
              <Text style={styles.featureText}>
                Filter by physical limitation type (mobility, injury, strength, etc.)
              </Text>
            </View>
            <View style={styles.featureItem}>
              <Ionicons name="checkmark-circle" size={20} color="#2ecc71" />
              <Text style={styles.featureText}>
                Filter by movement category (gymnastics, weightlifting, cardio)
              </Text>
            </View>
            <View style={styles.featureItem}>
              <Ionicons name="checkmark-circle" size={20} color="#2ecc71" />
              <Text style={styles.featureText}>
                Detailed descriptions and equipment requirements
              </Text>
            </View>
            <View style={styles.featureItem}>
              <Ionicons name="checkmark-circle" size={20} color="#2ecc71" />
              <Text style={styles.featureText}>
                Save your favorite movements for quick access
              </Text>
            </View>
            <View style={styles.featureItem}>
              <Ionicons name="checkmark-circle" size={20} color="#2ecc71" />
              <Text style={styles.featureText}>
                Search functionality to quickly find movements
              </Text>
            </View>
          </View>
        </View>

        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="people" size={24} color="#9b59b6" />
            <Text style={styles.sectionTitle}>Who Is This For?</Text>
          </View>
          <View style={styles.audienceList}>
            <View style={styles.audienceItem}>
              <Text style={styles.audienceTitle}>Beginners</Text>
              <Text style={styles.audienceText}>
                New to CrossFit? Find beginner-friendly alternatives to build strength and
                confidence.
              </Text>
            </View>
            <View style={styles.audienceItem}>
              <Text style={styles.audienceTitle}>Injured Athletes</Text>
              <Text style={styles.audienceText}>
                Recovering from injury? Discover safe modifications to keep training.
              </Text>
            </View>
            <View style={styles.audienceItem}>
              <Text style={styles.audienceTitle}>Mobility-Limited</Text>
              <Text style={styles.audienceText}>
                Struggling with flexibility? Find scalings that work with your range of motion.
              </Text>
            </View>
            <View style={styles.audienceItem}>
              <Text style={styles.audienceTitle}>Pregnant Athletes</Text>
              <Text style={styles.audienceText}>
                Expecting? Access safe modifications for continued training.
              </Text>
            </View>
            <View style={styles.audienceItem}>
              <Text style={styles.audienceTitle}>Senior Athletes</Text>
              <Text style={styles.audienceText}>
                Age is just a number! Find age-appropriate alternatives.
              </Text>
            </View>
            <View style={styles.audienceItem}>
              <Text style={styles.audienceTitle}>Limited Equipment</Text>
              <Text style={styles.audienceText}>
                Training at home? Discover equipment-free or minimal equipment options.
              </Text>
            </View>
          </View>
        </View>

        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="book" size={24} color="#e74c3c" />
            <Text style={styles.sectionTitle}>How to Use</Text>
          </View>
          <View style={styles.stepList}>
            <View style={styles.stepItem}>
              <View style={styles.stepNumber}>
                <Text style={styles.stepNumberText}>1</Text>
              </View>
              <View style={styles.stepContent}>
                <Text style={styles.stepTitle}>Browse Movements</Text>
                <Text style={styles.stepText}>
                  Explore the complete list of CrossFit movements in the Movements tab.
                </Text>
              </View>
            </View>
            <View style={styles.stepItem}>
              <View style={styles.stepNumber}>
                <Text style={styles.stepNumberText}>2</Text>
              </View>
              <View style={styles.stepContent}>
                <Text style={styles.stepTitle}>Apply Filters</Text>
                <Text style={styles.stepText}>
                  Use the Filters tab to narrow down movements by category or limitation type.
                </Text>
              </View>
            </View>
            <View style={styles.stepItem}>
              <View style={styles.stepNumber}>
                <Text style={styles.stepNumberText}>3</Text>
              </View>
              <View style={styles.stepContent}>
                <Text style={styles.stepTitle}>View Details</Text>
                <Text style={styles.stepText}>
                  Tap any movement to see detailed scaling options and instructions.
                </Text>
              </View>
            </View>
            <View style={styles.stepItem}>
              <View style={styles.stepNumber}>
                <Text style={styles.stepNumberText}>4</Text>
              </View>
              <View style={styles.stepContent}>
                <Text style={styles.stepTitle}>Save Favorites</Text>
                <Text style={styles.stepText}>
                  Tap the heart icon to save movements you use frequently.
                </Text>
              </View>
            </View>
          </View>
        </View>

        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="warning" size={24} color="#e67e22" />
            <Text style={styles.sectionTitle}>Important Disclaimer</Text>
          </View>
          <Text style={styles.disclaimerText}>
            This app provides general scaling suggestions and should not replace professional
            medical advice. Always consult with a qualified CrossFit coach or healthcare provider
            before attempting new exercises, especially if you have injuries or medical conditions.
            Listen to your body and scale appropriately for your individual needs and abilities.
          </Text>
        </View>

        <View style={styles.footer}>
          <Text style={styles.footerText}>
            Made with ❤️ for the CrossFit community
          </Text>
          <Text style={styles.footerSubtext}>
            © 2024 CrossFit Scaling Guide
          </Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#ecf0f1',
  },
  scrollView: {
    flex: 1,
  },
  header: {
    backgroundColor: '#2c3e50',
    padding: 32,
    alignItems: 'center',
  },
  appName: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#fff',
    marginTop: 16,
    textAlign: 'center',
  },
  version: {
    fontSize: 16,
    color: '#bdc3c7',
    marginTop: 8,
  },
  section: {
    backgroundColor: '#fff',
    margin: 16,
    padding: 20,
    borderRadius: 12,
    elevation: 2,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
  },
  sectionHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 12,
  },
  sectionTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#2c3e50',
    marginLeft: 12,
  },
  sectionText: {
    fontSize: 16,
    color: '#34495e',
    lineHeight: 24,
  },
  featureList: {
    marginTop: 8,
  },
  featureItem: {
    flexDirection: 'row',
    alignItems: 'flex-start',
    marginBottom: 12,
  },
  featureText: {
    fontSize: 15,
    color: '#34495e',
    marginLeft: 12,
    flex: 1,
    lineHeight: 22,
  },
  audienceList: {
    marginTop: 8,
  },
  audienceItem: {
    backgroundColor: '#f8f9fa',
    padding: 16,
    borderRadius: 8,
    marginBottom: 12,
    borderLeftWidth: 4,
    borderLeftColor: '#9b59b6',
  },
  audienceTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#2c3e50',
    marginBottom: 4,
  },
  audienceText: {
    fontSize: 14,
    color: '#7f8c8d',
    lineHeight: 20,
  },
  stepList: {
    marginTop: 8,
  },
  stepItem: {
    flexDirection: 'row',
    marginBottom: 20,
  },
  stepNumber: {
    width: 32,
    height: 32,
    borderRadius: 16,
    backgroundColor: '#e74c3c',
    alignItems: 'center',
    justifyContent: 'center',
    marginRight: 12,
  },
  stepNumberText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
  },
  stepContent: {
    flex: 1,
  },
  stepTitle: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#2c3e50',
    marginBottom: 4,
  },
  stepText: {
    fontSize: 14,
    color: '#7f8c8d',
    lineHeight: 20,
  },
  disclaimerText: {
    fontSize: 15,
    color: '#e67e22',
    lineHeight: 22,
    fontStyle: 'italic',
  },
  footer: {
    alignItems: 'center',
    padding: 32,
  },
  footerText: {
    fontSize: 16,
    color: '#7f8c8d',
    marginBottom: 8,
  },
  footerSubtext: {
    fontSize: 14,
    color: '#95a5a6',
  },
});