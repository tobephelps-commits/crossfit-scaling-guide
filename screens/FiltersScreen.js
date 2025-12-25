import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  ScrollView,
  SafeAreaView,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { limitationTypes, movementCategories } from '../data/movements';

export default function FiltersScreen() {
  const [selectedCategories, setSelectedCategories] = useState([]);
  const [selectedLimitations, setSelectedLimitations] = useState([]);

  useEffect(() => {
    loadFilters();
  }, []);

  const loadFilters = async () => {
    try {
      const filters = await AsyncStorage.getItem('activeFilters');
      if (filters) {
        const parsed = JSON.parse(filters);
        setSelectedCategories(parsed.categories || []);
        setSelectedLimitations(parsed.limitations || []);
      }
    } catch (error) {
      console.error('Error loading filters:', error);
    }
  };

  const saveFilters = async (categories, limitations) => {
    try {
      const filters = {
        categories,
        limitations,
      };
      await AsyncStorage.setItem('activeFilters', JSON.stringify(filters));
    } catch (error) {
      console.error('Error saving filters:', error);
    }
  };

  const toggleCategory = (categoryId) => {
    let newCategories;
    if (selectedCategories.includes(categoryId)) {
      newCategories = selectedCategories.filter(id => id !== categoryId);
    } else {
      newCategories = [...selectedCategories, categoryId];
    }
    setSelectedCategories(newCategories);
    saveFilters(newCategories, selectedLimitations);
  };

  const toggleLimitation = (limitationId) => {
    let newLimitations;
    if (selectedLimitations.includes(limitationId)) {
      newLimitations = selectedLimitations.filter(id => id !== limitationId);
    } else {
      newLimitations = [...selectedLimitations, limitationId];
    }
    setSelectedLimitations(newLimitations);
    saveFilters(selectedCategories, newLimitations);
  };

  const clearAllFilters = () => {
    setSelectedCategories([]);
    setSelectedLimitations([]);
    saveFilters([], []);
  };

  const getCategoryColor = (categoryId) => {
    switch (categoryId) {
      case 'gymnastics':
        return '#3498db';
      case 'weightlifting':
        return '#e74c3c';
      case 'cardio':
        return '#2ecc71';
      case 'mixed':
        return '#f39c12';
      default:
        return '#95a5a6';
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <ScrollView style={styles.scrollView}>
        <View style={styles.header}>
          <Text style={styles.headerTitle}>Filter Movements</Text>
          <Text style={styles.headerSubtitle}>
            Select categories and limitations to find the perfect scaling options
          </Text>
        </View>

        {(selectedCategories.length > 0 || selectedLimitations.length > 0) && (
          <TouchableOpacity style={styles.clearButton} onPress={clearAllFilters}>
            <Ionicons name="close-circle" size={20} color="#fff" />
            <Text style={styles.clearButtonText}>Clear All Filters</Text>
          </TouchableOpacity>
        )}

        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="fitness" size={24} color="#2c3e50" />
            <Text style={styles.sectionTitle}>Movement Categories</Text>
          </View>
          <Text style={styles.sectionDescription}>
            Filter by type of CrossFit movement
          </Text>
          <View style={styles.filterGrid}>
            {movementCategories.map((category) => (
              <TouchableOpacity
                key={category.id}
                style={[
                  styles.filterCard,
                  selectedCategories.includes(category.id) && styles.filterCardSelected,
                  { borderColor: getCategoryColor(category.id) },
                ]}
                onPress={() => toggleCategory(category.id)}
              >
                <Ionicons
                  name={category.icon}
                  size={32}
                  color={
                    selectedCategories.includes(category.id)
                      ? getCategoryColor(category.id)
                      : '#95a5a6'
                  }
                />
                <Text
                  style={[
                    styles.filterCardText,
                    selectedCategories.includes(category.id) && styles.filterCardTextSelected,
                  ]}
                >
                  {category.name}
                </Text>
                {selectedCategories.includes(category.id) && (
                  <View style={[styles.checkmark, { backgroundColor: getCategoryColor(category.id) }]}>
                    <Ionicons name="checkmark" size={16} color="#fff" />
                  </View>
                )}
              </TouchableOpacity>
            ))}
          </View>
        </View>

        <View style={styles.section}>
          <View style={styles.sectionHeader}>
            <Ionicons name="medical" size={24} color="#2c3e50" />
            <Text style={styles.sectionTitle}>Physical Limitations</Text>
          </View>
          <Text style={styles.sectionDescription}>
            Find scalings appropriate for your specific needs
          </Text>
          <View style={styles.filterList}>
            {limitationTypes.map((limitation) => (
              <TouchableOpacity
                key={limitation.id}
                style={[
                  styles.limitationCard,
                  selectedLimitations.includes(limitation.id) && styles.limitationCardSelected,
                ]}
                onPress={() => toggleLimitation(limitation.id)}
              >
                <View style={styles.limitationCardContent}>
                  <Ionicons
                    name={limitation.icon}
                    size={28}
                    color={
                      selectedLimitations.includes(limitation.id) ? '#e74c3c' : '#7f8c8d'
                    }
                  />
                  <Text
                    style={[
                      styles.limitationCardText,
                      selectedLimitations.includes(limitation.id) &&
                        styles.limitationCardTextSelected,
                    ]}
                  >
                    {limitation.name}
                  </Text>
                </View>
                <View
                  style={[
                    styles.checkbox,
                    selectedLimitations.includes(limitation.id) && styles.checkboxSelected,
                  ]}
                >
                  {selectedLimitations.includes(limitation.id) && (
                    <Ionicons name="checkmark" size={18} color="#fff" />
                  )}
                </View>
              </TouchableOpacity>
            ))}
          </View>
        </View>

        <View style={styles.infoSection}>
          <Ionicons name="information-circle" size={24} color="#3498db" />
          <Text style={styles.infoText}>
            Filters are automatically applied to the Movements tab. Select multiple options to
            see movements that match any of your criteria.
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
    padding: 20,
    paddingTop: 24,
  },
  headerTitle: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 8,
  },
  headerSubtitle: {
    fontSize: 16,
    color: '#bdc3c7',
    lineHeight: 22,
  },
  clearButton: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#e74c3c',
    margin: 16,
    padding: 12,
    borderRadius: 8,
  },
  clearButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: '600',
    marginLeft: 8,
  },
  section: {
    backgroundColor: '#fff',
    margin: 16,
    marginTop: 0,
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
    marginBottom: 8,
  },
  sectionTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#2c3e50',
    marginLeft: 12,
  },
  sectionDescription: {
    fontSize: 14,
    color: '#7f8c8d',
    marginBottom: 16,
    lineHeight: 20,
  },
  filterGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    marginHorizontal: -6,
  },
  filterCard: {
    width: '48%',
    backgroundColor: '#f8f9fa',
    borderRadius: 12,
    padding: 16,
    margin: '1%',
    alignItems: 'center',
    borderWidth: 2,
    borderColor: '#ecf0f1',
    position: 'relative',
  },
  filterCardSelected: {
    backgroundColor: '#fff',
    borderWidth: 2,
  },
  filterCardText: {
    fontSize: 14,
    fontWeight: '600',
    color: '#7f8c8d',
    marginTop: 8,
    textAlign: 'center',
  },
  filterCardTextSelected: {
    color: '#2c3e50',
  },
  checkmark: {
    position: 'absolute',
    top: 8,
    right: 8,
    width: 24,
    height: 24,
    borderRadius: 12,
    alignItems: 'center',
    justifyContent: 'center',
  },
  filterList: {
    marginTop: 8,
  },
  limitationCard: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    backgroundColor: '#f8f9fa',
    borderRadius: 12,
    padding: 16,
    marginBottom: 12,
    borderWidth: 2,
    borderColor: '#ecf0f1',
  },
  limitationCardSelected: {
    backgroundColor: '#fff',
    borderColor: '#e74c3c',
  },
  limitationCardContent: {
    flexDirection: 'row',
    alignItems: 'center',
    flex: 1,
  },
  limitationCardText: {
    fontSize: 16,
    fontWeight: '600',
    color: '#7f8c8d',
    marginLeft: 12,
    flex: 1,
  },
  limitationCardTextSelected: {
    color: '#2c3e50',
  },
  checkbox: {
    width: 28,
    height: 28,
    borderRadius: 14,
    borderWidth: 2,
    borderColor: '#bdc3c7',
    alignItems: 'center',
    justifyContent: 'center',
  },
  checkboxSelected: {
    backgroundColor: '#e74c3c',
    borderColor: '#e74c3c',
  },
  infoSection: {
    flexDirection: 'row',
    backgroundColor: '#e3f2fd',
    margin: 16,
    marginTop: 0,
    padding: 16,
    borderRadius: 12,
    alignItems: 'flex-start',
  },
  infoText: {
    flex: 1,
    fontSize: 14,
    color: '#1976d2',
    marginLeft: 12,
    lineHeight: 20,
  },
});