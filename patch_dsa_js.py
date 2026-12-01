js_content = """
// ==========================================
// DSA TRACKER LOGIC
// ==========================================

const dsaProblems = [
  // 1. ARRAY
  { id: 1, topic: "Array", title: "Two Sum", difficulty: "Easy", status: "Not Attempted" },
  { id: 2, topic: "Array", title: "Maximum Subarray", difficulty: "Medium", status: "Not Attempted" },
  { id: 3, topic: "Array", title: "Product of Array Except Self", difficulty: "Medium", status: "Not Attempted" },
  { id: 4, topic: "Array", title: "Merge Intervals", difficulty: "Medium", status: "Not Attempted" },
  { id: 5, topic: "Array", title: "Trapping Rain Water", difficulty: "Hard", status: "Not Attempted" },
  // 2. STRING
  { id: 6, topic: "String", title: "Valid Anagram", difficulty: "Easy", status: "Not Attempted" },
  { id: 7, topic: "String", title: "Longest Substring Without Repeating Characters", difficulty: "Medium", status: "Not Attempted" },
  { id: 8, topic: "String", title: "Valid Palindrome", difficulty: "Easy", status: "Not Attempted" },
  { id: 9, topic: "String", title: "Longest Palindromic Substring", difficulty: "Medium", status: "Not Attempted" },
  { id: 10, topic: "String", title: "String to Integer (atoi)", difficulty: "Medium", status: "Not Attempted" }, // Fallback for 5th
  // 3. STACK
  { id: 11, topic: "Stack", title: "Valid Parentheses", difficulty: "Easy", status: "Not Attempted" },
  { id: 12, topic: "Stack", title: "Min Stack", difficulty: "Medium", status: "Not Attempted" },
  { id: 13, topic: "Stack", title: "Next Greater Element", difficulty: "Medium", status: "Not Attempted" },
  { id: 14, topic: "Stack", title: "Evaluate Reverse Polish Notation", difficulty: "Medium", status: "Not Attempted" },
  { id: 15, topic: "Stack", title: "Largest Rectangle in Histogram", difficulty: "Hard", status: "Not Attempted" },
  // 4. QUEUE
  { id: 16, topic: "Queue", title: "Implement Queue Using Array", difficulty: "Easy", status: "Not Attempted" },
  { id: 17, topic: "Queue", title: "Implement Circular Queue", difficulty: "Medium", status: "Not Attempted" },
  { id: 18, topic: "Queue", title: "Queue Using Two Stacks", difficulty: "Medium", status: "Not Attempted" },
  { id: 19, topic: "Queue", title: "First Non-Repeating Character in a Stream", difficulty: "Medium", status: "Not Attempted" },
  { id: 20, topic: "Queue", title: "Design Circular Deque", difficulty: "Medium", status: "Not Attempted" }, // Fallback for 5th
  // 5. LINKED LIST
  { id: 21, topic: "Linked List", title: "Reverse Linked List", difficulty: "Easy", status: "Not Attempted" },
  { id: 22, topic: "Linked List", title: "Detect Cycle in Linked List", difficulty: "Easy", status: "Not Attempted" },
  { id: 23, topic: "Linked List", title: "Find Middle of Linked List", difficulty: "Easy", status: "Not Attempted" },
  { id: 24, topic: "Linked List", title: "Merge Two Sorted Linked Lists", difficulty: "Easy", status: "Not Attempted" },
  { id: 25, topic: "Linked List", title: "Remove Nth Node From End", difficulty: "Medium", status: "Not Attempted" },
  // 6. TREE
  { id: 26, topic: "Tree", title: "Binary Tree Preorder Traversal", difficulty: "Easy", status: "Not Attempted" },
  { id: 27, topic: "Tree", title: "Binary Tree Inorder Traversal", difficulty: "Easy", status: "Not Attempted" },
  { id: 28, topic: "Tree", title: "Binary Tree Level Order Traversal", difficulty: "Medium", status: "Not Attempted" },
  { id: 29, topic: "Tree", title: "Maximum Depth of Binary Tree", difficulty: "Easy", status: "Not Attempted" },
  { id: 30, topic: "Tree", title: "Validate Binary Search Tree", difficulty: "Medium", status: "Not Attempted" },
  // 7. GRAPH
  { id: 31, topic: "Graph", title: "Number of Islands", difficulty: "Medium", status: "Not Attempted" },
  { id: 32, topic: "Graph", title: "Clone Graph", difficulty: "Medium", status: "Not Attempted" },
  { id: 33, topic: "Graph", title: "BFS Traversal of Graph", difficulty: "Easy", status: "Not Attempted" },
  { id: 34, topic: "Graph", title: "DFS Traversal of Graph", difficulty: "Easy", status: "Not Attempted" },
  { id: 35, topic: "Graph", title: "Detect Cycle in Undirected Graph", difficulty: "Medium", status: "Not Attempted" },
  // 8. BINARY SEARCH
  { id: 36, topic: "Binary Search", title: "Binary Search", difficulty: "Easy", status: "Not Attempted" },
  { id: 37, topic: "Binary Search", title: "Search in Rotated Sorted Array", difficulty: "Medium", status: "Not Attempted" },
  { id: 38, topic: "Binary Search", title: "Find First and Last Position", difficulty: "Medium", status: "Not Attempted" },
  { id: 39, topic: "Binary Search", title: "Find Minimum in Rotated Sorted Array", difficulty: "Medium", status: "Not Attempted" },
  { id: 40, topic: "Binary Search", title: "Median of Two Sorted Arrays", difficulty: "Hard", status: "Not Attempted" } // Fallback for 5th
];

const topics = [
  { name: "Array", solved: 0, total: 5 },
  { name: "String", solved: 0, total: 5 },
  { name: "Stack", solved: 0, total: 5 },
  { name: "Queue", solved: 0, total: 5 },
  { name: "Linked List", solved: 0, total: 5 },
  { name: "Tree", solved: 0, total: 5 },
  { name: "Graph", solved: 0, total: 5 },
  { name: "Binary Search", solved: 0, total: 5 }
];

function renderDSAHeatmap() {
  const container = document.getElementById('dsa-heatmap-grid');
  if (!container) return;
  
  let html = '';
  topics.forEach(t => {
    const percent = Math.round((t.solved / t.total) * 100);
    html += `
      <div class="dsa-topic-card">
        <div class="dsa-topic-header">
          <span class="dsa-topic-name">${t.name}</span>
          <span class="dsa-topic-percent ${percent > 0 ? 'active' : ''}">${percent}%</span>
        </div>
        <div class="dsa-topic-progress-text">${t.solved}/${t.total} solved</div>
        <div class="dsa-progress-bar-bg">
          <div class="dsa-progress-bar-fill" style="width: ${percent}%;"></div>
        </div>
      </div>
    `;
  });
  container.innerHTML = html;
}

function renderDSAList() {
  const container = document.getElementById('dsa-problem-grid');
  if (!container) return;
  
  const searchInput = document.getElementById('dsa-search-input');
  const query = searchInput ? searchInput.value.toLowerCase().trim() : '';
  
  const topicFilter = document.getElementById('dsa-topic-filter').value;
  const diffFilter = document.getElementById('dsa-difficulty-filter').value;
  const statusFilter = document.getElementById('dsa-status-filter').value;
  
  const filtered = dsaProblems.filter(q => {
    const matchesSearch = !query || q.title.toLowerCase().includes(query) || q.topic.toLowerCase().includes(query);
    const matchesTopic = (topicFilter === 'All' || q.topic === topicFilter);
    const matchesDiff = (diffFilter === 'All' || q.difficulty === diffFilter);
    const matchesStatus = (statusFilter === 'All' || q.status === statusFilter);
    return matchesSearch && matchesTopic && matchesDiff && matchesStatus;
  });
  
  const countLabel = document.getElementById('dsa-showing-count');
  if (countLabel) countLabel.innerText = filtered.length;
  
  if (filtered.length === 0) {
    container.innerHTML = `
      <div style="grid-column: 1 / -1; text-align:center; padding: 40px 20px; color: #94a3b8;">
        <div style="font-size: 32px; margin-bottom: 8px;">🔍</div>
        <div style="font-size: 15px; font-weight: 600; color: #f1f5f9;">No problems found</div>
        <p style="font-size: 12px; margin-top: 4px;">Try adjusting your filters.</p>
      </div>
    `;
    return;
  }
  
  let html = '';
  filtered.forEach(q => {
    let diffClass = '';
    if (q.difficulty === 'Easy') diffClass = 'diff-easy';
    if (q.difficulty === 'Medium') diffClass = 'diff-medium';
    if (q.difficulty === 'Hard') diffClass = 'diff-hard';
    
    html += `
      <div class="dsa-problem-card">
        <div class="dsa-problem-header">
          <div class="dsa-problem-diff ${diffClass}">
            <div class="diff-indicator"></div>
            ${q.difficulty}
          </div>
        </div>
        <h3 class="dsa-problem-title">${q.title}</h3>
        <div class="dsa-problem-tags">
          <span class="dsa-tag">${q.topic}</span>
        </div>
        <button class="btn-start-solving" onclick="showToast('Loading IDE for ${q.title}...')">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="13 2 13 9 22 9"/>
            <path d="M13 2L3 14h9l-1 8 10-12h-8z"/>
          </svg>
          Start Solving
        </button>
      </div>
    `;
  });
  container.innerHTML = html;
}

window.filterDSAList = function() {
  renderDSAList();
};

// Hook into existing navigateTo to initialize screen
const originalNavigateTo = navigateTo;
window.navigateTo = function(targetScreenId, isBack = false) {
  originalNavigateTo(targetScreenId, isBack);
  if (targetScreenId === 'screen-dsa') {
    renderDSAHeatmap();
    renderDSAList();
  }
};
"""

with open("app.js", "a", encoding="utf-8") as f:
    f.write("\n" + js_content)

print("Appended DSA javascript logic to app.js")
