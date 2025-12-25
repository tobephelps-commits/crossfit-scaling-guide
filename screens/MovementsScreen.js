import React, { useState, useEffect } from 'react';
import {
  View,
  Text,
  FlatList,
  TouchableOpacity,
  StyleSheet,
  TextInput,
  Modal,
  ScrollView,
  SafeAreaView,
} from 'react-native';
import { Ionicons } from '@expo/vector-icons';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { movements, limitationTypes, movementCategories } from '../data/movements';

export default function MovementsScreen() {
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedMovement, setSelectedMovement] = useState(null);
  const [modalVisible, setModalVisible] = useState(false);
  const [favorites, setFavorites] = useState([]);
  const [activeFilters, setActiveFilters] = useState({
    categories: [],
    limitations: [],
  });

  useEffect(() => {
    loadFavorites();
    loadFilters();
  }, []);

  const loadFavorites = async () => {
    try {
      const favs = await AsyncStorage.getItem('favorites');
      if (favs) {
        setFavorites(JSON.parse(favs));
      }
    } catch (error) {
      console.error('Error loading favorites:', error);
    }
  };

  const loadFilters = async () => {
    try {
      const filters = await AsyncStorage.getItem('activeFilters');
      if (filters) {
        setActiveFilters(JSON.parse(filters));
      }
    } catch (error) {
      console.error('Error loading filters:', error);
    }
  };

  const toggleFavorite = async (movementId) => {
    try {
      let newFavorites;
      if (favorites.includes(movementId)) {
        newFavorites = favorites.filter(id => id !== movementId);
      } else {
        newFavorites = [...favorites, movementId];
      }
      setFavorites(newFavorites);
      await AsyncStorage.setItem('favorites', JSON.stringify(newFavorites));
    } catch (error) {
      console.error('Error toggling favorite:', error);
    }
  };

  const filterMovements = () => {
    let filtered = movements;

    // Filter by search query
    if (searchQuery) {
      filtered = filtered.filter(movement =>
        movement.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
        movement.description.toLowerCase().includes(searchQuery.toLowerCase())
      );
    }

    // Filter by category
    if (activeFilters.categories.length > 0) {
      filtered = filtered.filter(movement =>
        activeFilters.categories.includes(movement.category)
      );
    }

    // Filter by limitation
    if (activeFilters.limitations.length > 0) {
      filtered = filtered.filter(movement =>
        movement.scalings.some(scaling =>
          activeFilters.limitations.includes(scaling.limitation)
        )
      );
    }

    return filtered;
  };

  const getCategoryIcon = (category) => {
    switch (category) {
      case 'gymnastics':
        return 'body';
      case 'weightlifting':
        return 'barbell';
      case 'cardio':
        return 'heart';
      case 'mixed':
        return 'fitness';
      default:
        return 'fitness';
    }
  };

  const getCategoryColor = (category) => {
    switch (category) {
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

  const renderMovementCard = ({ item }) => (
    <TouchableOpacity
      style={styles.card}
      onPress={() => {
        setSelectedMovement(item);
        setModalVisible(true);
      }}
    >
      <View style={styles.cardHeader}>
        <View style={styles.cardTitleContainer}>
          <Ionicons
            name={getCategoryIcon(item.category)}
            size={24}
            color={getCategoryColor(item.category)}
            style={styles.categoryIcon}
          />
          <Text style={styles.cardTitle}>{item.name}</Text>
        </View>
        <TouchableOpacity onPress={() => toggleFavorite(item.id)}>
          <Ionicons
            name={favorites.includes(item.id) ? 'heart' : 'heart-outline'}
            size={24}
            color={favorites.includes(item.id) ? '#e74c3c' : '#95a5a6'}
          />
        </TouchableOpacity>
      </View>
      <Text style={styles.cardDescription}>{item.description}</Text>
      <View style={styles.cardFooter}>
        <View style={styles.badge}>
          <Text style={styles.badgeText}>
            {item.scalings.length} scaling options
          </Text>
        </View>
      </View>
    </TouchableOpacity>
  );

  const renderMovementDetail = () => {
    if (!selectedMovement) return null;

    return (
      <Modal
        animationType="slide"
        transparent={false}
        visible={modalVisible}
        onRequestClose={() => setModalVisible(false)}
      >
        <SafeAreaView style={styles.modalContainer}>
          <View style={styles.modalHeader}>
            <TouchableOpacity
              onPress={() => setModalVisible(false)}
              style={styles.closeButton}
            >
              <Ionicons name="close" size={28} color="#fff" />
            </TouchableOpacity>
            <Text style={styles.modalTitle}>{selectedMovement.name}</Text>
            <TouchableOpacity onPress={() => toggleFavorite(selectedMovement.id)}>
              <Ionicons
                name={favorites.includes(selectedMovement.id) ? 'heart' : 'heart-outline'}
                size={28}
                color={favorites.includes(selectedMovement.id) ? '#e74c3c' : '#fff'}
              />
            </TouchableOpacity>
          </View>

          <ScrollView style={styles.modalContent}>
            <View style={styles.detailSection}>
              <Text style={styles.sectionTitle}>Description</Text>
              <Text style={styles.detailText}>{selectedMovement.description}</Text>
            </View>

            <View style={styles.detailSection}>
              <Text style={styles.sectionTitle}>Equipment Needed</Text>
              <View style={styles.tagContainer}>
                {selectedMovement.equipment.map((item, index) => (
                  <View key={index} style={styles.tag}>
                    <Text style={styles.tagText}>{item}</Text>
                  </View>
                ))}
              </View>
            </View>

            <View style={styles.detailSection}>
              <Text style={styles.sectionTitle}>Muscles Worked</Text>
              <View style={styles.tagContainer}>
                {selectedMovement.musclesWorked.map((muscle, index) => (
                  <View key={index} style={[styles.tag, styles.muscleTag]}>
                    <Text style={styles.tagText}>{muscle}</Text>
                  </View>
                ))}
              </View>
            </View>

            <View style={styles.detailSection}>
              <Text style={styles.sectionTitle}>Scaling Options</Text>
              {selectedMovement.scalings.map((scaling, scalingIndex) => (
                <View key={scalingIndex} style={styles.scalingSection}>
                  <View style={styles.limitationHeader}>
                    <Ionicons
                      name={
                        limitationTypes.find(l => l.id === scaling.limitation)?.icon || 'fitness'
                      }
                      size={20}
                      color="#e74c3c"
                    />
                    <Text style={styles.limitationType}>
                      {limitationTypes.find(l => l.id === scaling.limitation)?.name ||
                        scaling.limitation}
                    </Text>
                  </View>
                  {scaling.options.map((option, optionIndex) => (
                    <View key={optionIndex} style={styles.scalingOption}>
                      <Text style={styles.optionName}>{option.name}</Text>
                      <Text style={styles.optionDescription}>{option.description}</Text>
                      <View style={styles.optionFooter}>
                        <View style={styles.difficultyBadge}>
                          <Text style={styles.difficultyText}>
                            {option.difficulty}
                          </Text>
                        </View>
                        {option.equipment && option.equipment.length > 0 && (
                          <Text style={styles.equipmentText}>
                            Equipment: {option.equipment.join(', ')}
                          </Text>
                        )}
                      </View>
                    </View>
                  ))}
                </View>
              ))}
            </View>
          </ScrollView>
        </SafeAreaView>
      </Modal>
    );
  };

  const filteredMovements = filterMovements();

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.searchContainer}>
        <Ionicons name="search" size={20} color="#95a5a6" style={styles.searchIcon} />
        <TextInput
          style={styles.searchInput}
          placeholder="Search movements..."
          value={searchQuery}
          onChangeText={setSearchQuery}
        />
        {searchQuery.length > 0 && (
          <TouchableOpacity onPress={() => setSearchQuery('')}>
            <Ionicons name="close-circle" size={20} color="#95a5a6" />
          </TouchableOpacity>
        )}
      </View>

      {(activeFilters.categories.length > 0 || activeFilters.limitations.length > 0) && (
        <View style={styles.activeFiltersContainer}>
          <Text style={styles.activeFiltersText}>
            Active filters: {activeFilters.categories.length + activeFilters.limitations.length}
          </Text>
        </View>
      )}

      <FlatList
        data={filteredMovements}
        renderItem={renderMovementCard}
        keyExtractor={item => item.id.toString()}
        contentContainerStyle={styles.listContainer}
        ListEmptyComponent={
          <View style={styles.emptyContainer}>
            <Ionicons name="search" size={64} color="#bdc3c7" />
            <Text style={styles.emptyText}>No movements found</Text>
            <Text style={styles.emptySubtext}>Try adjusting your search or filters</Text>
          </View>
        }
      />

      {renderMovementDetail()}
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#ecf0f1',
  },
  searchContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#fff',
    margin: 16,
    paddingHorizontal: 12,
    borderRadius: 8,
    elevation: 2,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
  },
  searchIcon: {
    marginRight: 8,
  },
  searchInput: {
    flex: 1,
    paddingVertical: 12,
    fontSize: 16,
  },
  activeFiltersContainer: {
    backgroundColor: '#3498db',
    paddingVertical: 8,
    paddingHorizontal: 16,
    marginHorizontal: 16,
    marginBottom: 8,
    borderRadius: 4,
  },
  activeFiltersText: {
    color: '#fff',
    fontSize: 14,
    fontWeight: '600',
  },
  listContainer: {
    padding: 16,
  },
  card: {
    backgroundColor: '#fff',
    borderRadius: 12,
    padding: 16,
    marginBottom: 16,
    elevation: 3,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
  },
  cardHeader: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    marginBottom: 8,
  },
  cardTitleContainer: {
    flexDirection: 'row',
    alignItems: 'center',
    flex: 1,
  },
  categoryIcon: {
    marginRight: 8,
  },
  cardTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#2c3e50',
    flex: 1,
  },
  cardDescription: {
    fontSize: 14,
    color: '#7f8c8d',
    marginBottom: 12,
  },
  cardFooter: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
  },
  badge: {
    backgroundColor: '#ecf0f1',
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 12,
  },
  badgeText: {
    fontSize: 12,
    color: '#7f8c8d',
    fontWeight: '600',
  },
  emptyContainer: {
    alignItems: 'center',
    justifyContent: 'center',
    paddingVertical: 64,
  },
  emptyText: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#7f8c8d',
    marginTop: 16,
  },
  emptySubtext: {
    fontSize: 14,
    color: '#95a5a6',
    marginTop: 8,
  },
  modalContainer: {
    flex: 1,
    backgroundColor: '#fff',
  },
  modalHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    backgroundColor: '#2c3e50',
    paddingHorizontal: 16,
    paddingVertical: 16,
  },
  closeButton: {
    padding: 4,
  },
  modalTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#fff',
    flex: 1,
    textAlign: 'center',
  },
  modalContent: {
    flex: 1,
    padding: 16,
  },
  detailSection: {
    marginBottom: 24,
  },
  sectionTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#2c3e50',
    marginBottom: 12,
  },
  detailText: {
    fontSize: 16,
    color: '#34495e',
    lineHeight: 24,
  },
  tagContainer: {
    flexDirection: 'row',
    flexWrap: 'wrap',
  },
  tag: {
    backgroundColor: '#3498db',
    paddingHorizontal: 12,
    paddingVertical: 6,
    borderRadius: 16,
    marginRight: 8,
    marginBottom: 8,
  },
  muscleTag: {
    backgroundColor: '#e74c3c',
  },
  tagText: {
    color: '#fff',
    fontSize: 14,
    fontWeight: '600',
  },
  scalingSection: {
    backgroundColor: '#f8f9fa',
    borderRadius: 8,
    padding: 16,
    marginBottom: 16,
  },
  limitationHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 12,
  },
  limitationType: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#e74c3c',
    marginLeft: 8,
  },
  scalingOption: {
    backgroundColor: '#fff',
    borderRadius: 8,
    padding: 12,
    marginBottom: 12,
    borderLeftWidth: 4,
    borderLeftColor: '#3498db',
  },
  optionName: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#2c3e50',
    marginBottom: 4,
  },
  optionDescription: {
    fontSize: 14,
    color: '#7f8c8d',
    marginBottom: 8,
    lineHeight: 20,
  },
  optionFooter: {
    flexDirection: 'row',
    alignItems: 'center',
    flexWrap: 'wrap',
  },
  difficultyBadge: {
    backgroundColor: '#2ecc71',
    paddingHorizontal: 8,
    paddingVertical: 4,
    borderRadius: 4,
    marginRight: 8,
  },
  difficultyText: {
    color: '#fff',
    fontSize: 12,
    fontWeight: '600',
    textTransform: 'capitalize',
  },
  equipmentText: {
    fontSize: 12,
    color: '#95a5a6',
    fontStyle: 'italic',
  },
});