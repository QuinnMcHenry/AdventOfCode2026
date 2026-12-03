#include <iostream>
#include <fstream>
#include <string>
#include <vector>
#include <queue>
#include <utility>
#include <unordered_map>

using namespace std;

int main() {
    int top3[3], bot3[3] = {};

    ifstream file("numbers.txt");
    
    if (!file.is_open()) {
        cerr << "Could not open file.\n";
    }
    vector<int> numbers {};
    string line;
    while (getline(file, line)) {
        numbers.push_back(stoi(line));  // use static_cast<int>() 
    }

    unordered_map<int, int> m {};
    for (int num : numbers) { // get frequencies
        m[num] = (m[num] == 0) ? 1 : m[num] + 1; 
    }
    priority_queue<pair<int,int>> maxheap;
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> minheap; // have to specify all 3 args to change 3rd default

    for (const auto& [num, count] : m) {
        maxheap.emplace(count, num);
        minheap.emplace(count, num);
    }

    int i {0};
    cout << "top 3:     bot 3:\n";
    int top_prod {1}, bot_prod {1};
    while (i < 3) {
        top3[i] = maxheap.top().second;
        top_prod *= top3[i];
        cout << top3[i];
        bot3[i] = minheap.top().second;
        bot_prod *= bot3[i];
        cout << "      " << bot3[i] << "\n";
        maxheap.pop();
        minheap.pop();
        i++;            
    }

    cout << "Top prod: " << top_prod << "\n";
    cout << "Bot prod: " << bot_prod << "\n";
}
