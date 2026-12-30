import { APP_NAME } from '@caffemap/types';
import { StyleSheet, Text } from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

export default function HomeScreen() {
  return (
    <SafeAreaView style={styles.container}>
      <Text style={styles.title}>{APP_NAME}</Text>
      <Text>Encuentra tu lugar, quédate por el café.</Text>
      <Text style={styles.caption}>Base de desarrollo · 0.1 Fundamentos</Text>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', padding: 24, gap: 12, backgroundColor: '#fff' },
  title: { fontSize: 34, fontWeight: '700', color: '#171717' },
  caption: { color: '#666' },
});
