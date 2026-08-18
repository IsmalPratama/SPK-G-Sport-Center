// Logika Algoritma Decision Tree (Rule-based)
// Rule:
// A (Sangat Baik) : >= 90
// B (Baik) : >= 80 && < 90
// C (Perlu Peningkatan) : < 80

class DecisionTree {
    static classify(skorTotal) {
        let kategori = '';
        if (skorTotal >= 100) {
            kategori = 'A';
        } else if (skorTotal >= 90) {
            kategori = 'B';
        } else if (skorTotal >= 80) {
            kategori = 'C';
        } else {
            kategori = 'D'; // Untuk nilai di bawah 80%
        }
        
        return kategori;
    }
}

module.exports = DecisionTree;
