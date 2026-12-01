/**
 * PrepRise AI Assistant - Client Controller (chatbot.js)
 * Production-grade Floating AI Assistant with Multi-LLM, RAG, Voice & Context Awareness.
 */

(function () {
  'use strict';

  // State Management
  const ChatState = {
    isOpen: false,
    isExpanded: false,
    isMinimized: false,
    isDrawerOpen: false,
    activeTab: 'history',
    currentConversationId: null,
    currentModelId: 'gemini-flash-lite-latest',
    language: localStorage.getItem('preprise_chat_lang') || 'en',
    attachedDoc: null,
    availableModels: [],
    isStreaming: false,
    abortController: null,
    attachedFile: null,
    isRecordingVoice: false,
    recognition: null,
    currentSpeechUtterance: null,
    speakingMsgId: null,
    messages: []
  };

  // Get current student user ID from PrepRise session
  function getUserId() {
    try {
      const stored = localStorage.getItem('preprise_user');
      if (stored) {
        const u = JSON.parse(stored);
        if (u && (u.email || u.id)) return u.email || u.id;
      }
    } catch (e) { }
    return 'student_user';
  }

  // Detect active PrepRise page context to provide context-aware AI hints
  function getAppContext() {
    try {
      const context = { screen: 'general' };
      const screens = document.querySelectorAll('[id^="screen-"]');
      let activeScreen = null;
      screens.forEach(s => {
        if (s.offsetParent !== null && !s.classList.contains('hidden') && s.style.display !== 'none') {
          activeScreen = s;
        }
      });

      if (activeScreen) {
        context.screen = activeScreen.id;
        // Check if DSA Workspace is active
        if (activeScreen.id === 'screen-dsa' || activeScreen.id.includes('dsa')) {
          const titleEl = document.querySelector('.dsa-problem-title, #dsa-problem-name, h2');
          if (titleEl) context.problem = titleEl.innerText.trim();
          const langSelect = document.getElementById('dsa-lang-select');
          if (langSelect) context.language = langSelect.value;
        }
        // Check if MCQ practice is active
        else if (activeScreen.id.includes('mcq')) {
          const qText = document.querySelector('.mcq-question-text, .question-card h3');
          if (qText) context.mcq_question = qText.innerText.trim();
        }
        // Check if Interview screen is active
        else if (activeScreen.id.includes('interview')) {
          const roleEl = document.getElementById('selected-role-name') || document.querySelector('.interview-role-badge');
          if (roleEl) context.interview_role = roleEl.innerText.trim();
        }
      }
      return context;
    } catch (e) {
      return { screen: 'general' };
    }
  }

  // Lightweight Markdown & Code Block Formatter
  function formatMarkdown(text) {
    if (!text) return '';
    let html = text;

    // Escape raw HTML tags except our custom wrappers
    html = html.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

    // Code blocks with syntax copy button
    html = html.replace(/```([a-zA-Z0-9_\-+]*)\n([\s\S]*?)```/g, function (match, lang, code) {
      const language = lang || 'code';
      const cleanCode = code.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
      const b64 = btoa(unescape(encodeURIComponent(cleanCode)));
      return `<pre><div class="code-header-bar"><span>${language}</span><button type="button" class="copy-code-btn" data-code="${b64}">📋 Copy Code</button></div><code>${code.trim()}</code></pre>`;
    });

    // Inline code
    html = html.replace(/`([^`]+)`/g, '<code>$1</code>');

    // Bold & Italics
    html = html.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    html = html.replace(/\*([^*]+)\*/g, '<em>$1</em>');

    // Unordered lists
    html = html.replace(/^\s*[-*]\s+(.+)$/gm, '<li>$1</li>');
    html = html.replace(/(<li>.*<\/li>)/s, '<ul>$1</ul>');

    // Numbered lists
    html = html.replace(/^\s*\d+\.\s+(.+)$/gm, '<li>$1</li>');

    // Line breaks into paragraphs
    const paragraphs = html.split(/\n{2,}/);
    html = paragraphs.map(p => {
      p = p.trim();
      if (!p) return '';
      if (p.startsWith('<pre>') || p.startsWith('<ul>') || p.startsWith('<ol>') || p.startsWith('<li>')) {
        return p;
      }
      return `<p>${p.replace(/\n/g, '<br>')}</p>`;
    }).join('');

    return html;
  }

  // Initialize Audio & Speech Recognition
  function initVoiceCapabilities() {
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRecognition) {
      const recognition = new SpeechRecognition();
      recognition.continuous = true;
      recognition.interimResults = true;
      recognition.lang = 'en-US';

      // Synchronize language with language selector
      const langSelect = document.getElementById('chat-language-select');
      if (langSelect) {
        if (langSelect.value === 'ta') recognition.lang = 'ta-IN';
        else if (langSelect.value === 'hi') recognition.lang = 'hi-IN';
        else recognition.lang = 'en-US';

        langSelect.addEventListener('change', function () {
          if (this.value === 'ta') recognition.lang = 'ta-IN';
          else if (this.value === 'hi') recognition.lang = 'hi-IN';
          else recognition.lang = 'en-US';
        });
      }

      recognition.onstart = function () {
        ChatState.isRecordingVoice = true;
        const micBtn = document.getElementById('chat-mic-btn');
        if (micBtn) {
          micBtn.classList.add('recording');
          micBtn.setAttribute('title', 'Listening in ' + (recognition.lang || 'multilingual') + '... Speak now (click to stop)');
        }
      };

      recognition.onresult = function (event) {
        let transcript = '';
        for (let i = 0; i < event.results.length; ++i) {
          transcript += event.results[i][0].transcript + ' ';
        }
        transcript = transcript.trim();
        const textarea = document.getElementById('chat-input-textarea');
        if (textarea && transcript) {
          textarea.value = transcript;
          autoResizeTextarea(textarea);

          // Auto-detect language from recognized script
          const sel = document.getElementById('chat-language-select');
          if (sel) {
            if (/[\u0B80-\u0BFF]/.test(transcript) && sel.value !== 'ta') {
              sel.value = 'ta';
              recognition.lang = 'ta-IN';
            } else if (/[\u0900-\u097F]/.test(transcript) && sel.value !== 'hi') {
              sel.value = 'hi';
              recognition.lang = 'hi-IN';
            }
          }
        }
      };

      recognition.onerror = function (event) {
        console.warn('Speech recognition status/error:', event.error);
        if (event.error === 'not-allowed') {
          alert('Microphone permission was denied. Please allow microphone access in your browser settings.');
        }
        stopVoiceRecording();
      };

      recognition.onend = function () {
        stopVoiceRecording();
      };

      ChatState.recognition = recognition;
    }
  }

  function toggleVoiceRecording() {
    if (!ChatState.recognition) {
      alert('Speech recognition is not supported in this browser. Please use Google Chrome or Edge.');
      return;
    }
    if (ChatState.isRecordingVoice) {
      ChatState.recognition.stop();
      stopVoiceRecording();
    } else {
      try {
        const langSelect = document.getElementById('chat-language-select');
        if (langSelect) {
          if (langSelect.value === 'ta') ChatState.recognition.lang = 'ta-IN';
          else if (langSelect.value === 'hi') ChatState.recognition.lang = 'hi-IN';
          else ChatState.recognition.lang = 'en-US';
        }
        ChatState.recognition.start();
      } catch (err) {
        console.warn('Speech recognition start note:', err);
      }
    }
  }

  function stopVoiceRecording() {
    ChatState.isRecordingVoice = false;
    const micBtn = document.getElementById('chat-mic-btn');
    if (micBtn) {
      micBtn.classList.remove('recording');
      micBtn.setAttribute('title', 'Voice Input (Click to speak)');
    }
  }

  // Text to Speech
  function speakMessage(text, msgId, btnEl) {
    if (!('speechSynthesis' in window)) {
      alert('Text-to-speech is not supported in this browser.');
      return;
    }

    if (ChatState.speakingMsgId === msgId) {
      window.speechSynthesis.cancel();
      ChatState.speakingMsgId = null;
      if (btnEl) btnEl.innerHTML = '🔊 Speak';
      return;
    }

    window.speechSynthesis.cancel();
    // Clean text of markdown symbols
    const cleanText = text.replace(/```[\s\S]*?```/g, 'Code block omitted.')
      .replace(/[*_#`]/g, '')
      .replace(/\[Doc:.*?\]/g, '');

    const utterance = new SpeechSynthesisUtterance(cleanText);
    utterance.rate = 1.0;
    utterance.pitch = 1.0;

    utterance.onstart = function () {
      ChatState.speakingMsgId = msgId;
      if (btnEl) btnEl.innerHTML = '⏹ Stop';
    };

    utterance.onend = function () {
      ChatState.speakingMsgId = null;
      if (btnEl) btnEl.innerHTML = '🔊 Speak';
    };

    utterance.onerror = function () {
      ChatState.speakingMsgId = null;
      if (btnEl) btnEl.innerHTML = '🔊 Speak';
    };

    ChatState.currentSpeechUtterance = utterance;
    window.speechSynthesis.speak(utterance);
  }

  // Auto-resize textarea
  function autoResizeTextarea(el) {
    el.style.height = 'auto';
    el.style.height = Math.min(el.scrollHeight, 120) + 'px';
  }

  // API Calls
  async function fetchModels() {
    try {
      const res = await fetch('/api/chat/models');
      const data = await res.json();
      if (data && data.models) {
        ChatState.availableModels = data.models;
        renderModelSelector();
      }
    } catch (e) {
      console.warn('Failed to load chat models:', e);
    }
  }

  function renderModelSelector() {
    const sel = document.getElementById('chat-model-select');
    if (!sel) return;
    sel.innerHTML = '';
    ChatState.availableModels.forEach(m => {
      const opt = document.createElement('option');
      opt.value = m.id;
      const configTag = m.configured ? ' (✓ Ready)' : ' (Needs Key in .env)';
      opt.textContent = `${m.name} - ${m.provider}${configTag}`;
      if (m.id === ChatState.currentModelId) opt.selected = true;
      sel.appendChild(opt);
    });

    sel.onchange = function () {
      ChatState.currentModelId = sel.value;
      const statusEl = document.getElementById('chat-header-model-name');
      const selModel = ChatState.availableModels.find(m => m.id === ChatState.currentModelId);
      if (statusEl && selModel) {
        statusEl.textContent = selModel.name;
      }
    };
  }

  async function loadConversations() {
    try {
      const userId = getUserId();
      const res = await fetch(`/api/chat/conversations?user_id=${encodeURIComponent(userId)}`);
      const data = await res.json();
      if (data && data.conversations) {
        renderConversationsList(data.conversations);
      }
    } catch (e) {
      console.warn('Failed to load conversations:', e);
    }
  }

  function renderConversationsList(convs) {
    const container = document.getElementById('chat-conversations-list');
    if (!container) return;
    container.innerHTML = '';

    if (convs.length === 0) {
      container.innerHTML = `<div style="text-align:center; padding:20px; font-size:12px; opacity:0.6;">No conversations yet. Start a new chat!</div>`;
      return;
    }

    convs.forEach(c => {
      const item = document.createElement('div');
      const isPinned = !!c.pinned;
      item.className = `conv-item ${c.id === ChatState.currentConversationId ? 'active' : ''} ${isPinned ? 'pinned' : ''}`;
      const updatedDate = new Date(c.updated_at * 1000).toLocaleDateString([], { month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' });
      
      item.innerHTML = `
        <div class="conv-info" style="flex:1; overflow:hidden; cursor:pointer; padding-right:6px;">
          <div class="conv-title" title="${c.title}" style="display:flex; align-items:center; gap:4px;">
            ${isPinned ? '<span title="Pinned Chat" style="font-size:11px;">📌</span>' : ''}
            <span class="conv-title-text" style="white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">${c.title}</span>
          </div>
          <div class="conv-meta">${c.message_count || 0} messages • ${updatedDate}</div>
        </div>
        <div class="conv-actions" style="display:flex; align-items:center; gap:3px;">
          <button type="button" class="conv-action-btn pin-btn" title="${isPinned ? 'Unpin Chat' : 'Pin to Top'}" style="font-size:12px; cursor:pointer;">${isPinned ? '📌' : '📍'}</button>
          <button type="button" class="conv-action-btn rename-btn" title="Rename Chat" style="font-size:12px; cursor:pointer;">✏️</button>
          <button type="button" class="conv-action-btn export-txt-btn" title="Export as TXT" style="font-size:10.5px; padding:3px 6px; background:rgba(148,163,184,0.18); border-radius:4px; font-weight:600; cursor:pointer;">TXT</button>
          <button type="button" class="conv-action-btn export-pdf-btn" title="Export as PDF" style="font-size:10.5px; padding:3px 6px; background:rgba(239,68,68,0.18); color:#ef4444; border-radius:4px; font-weight:700; cursor:pointer;">PDF</button>
          <button type="button" class="conv-action-btn delete-btn" title="Delete Chat" style="font-size:12px; color:#ef4444; cursor:pointer;">🗑</button>
        </div>
      `;

      // Direct, robust event listeners for each action
      const infoEl = item.querySelector('.conv-info');
      if (infoEl) {
        infoEl.onclick = (e) => {
          e.stopPropagation();
          switchConversation(c.id);
        };
      }

      const pinBtn = item.querySelector('.pin-btn');
      if (pinBtn) {
        pinBtn.onclick = (e) => {
          e.stopPropagation();
          e.preventDefault();
          togglePinConversation(c.id, !isPinned);
        };
      }

      const renameBtn = item.querySelector('.rename-btn');
      if (renameBtn) {
        renameBtn.onclick = (e) => {
          e.stopPropagation();
          e.preventDefault();
          promptRenameConversation(c.id, c.title, item);
        };
      }

      const txtBtn = item.querySelector('.export-txt-btn');
      if (txtBtn) {
        txtBtn.onclick = (e) => {
          e.stopPropagation();
          e.preventDefault();
          exportConversationFile(c.id, 'txt');
        };
      }

      const pdfBtn = item.querySelector('.export-pdf-btn');
      if (pdfBtn) {
        pdfBtn.onclick = (e) => {
          e.stopPropagation();
          e.preventDefault();
          exportConversationFile(c.id, 'pdf');
        };
      }

      const delBtn = item.querySelector('.delete-btn');
      if (delBtn) {
        delBtn.onclick = (e) => {
          e.stopPropagation();
          e.preventDefault();
          if (delBtn.dataset.confirming === 'true') {
            deleteConversation(c.id, true);
          } else {
            delBtn.dataset.confirming = 'true';
            delBtn.innerHTML = '<span style="font-size:11px; font-weight:700; color:#ef4444;">Delete?</span>';
            setTimeout(() => {
              delBtn.dataset.confirming = 'false';
              delBtn.innerHTML = '🗑';
            }, 4000);
          }
        };
      }

      // Default item fallback
      item.onclick = (e) => {
        if (!e.target.closest('.conv-actions')) {
          switchConversation(c.id);
        }
      };

      container.appendChild(item);
    });
  }

  async function togglePinConversation(convId, pinned) {
    try {
      const userId = getUserId();
      await fetch('/api/chat/conversations/pin', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ conversation_id: convId, user_id: userId, pinned: pinned })
      });
      loadConversations();
    } catch (e) {
      console.warn('Failed to pin conversation:', e);
    }
  }

  async function promptRenameConversation(convId, currentTitle, itemEl) {
    if (itemEl) {
      const titleSpan = itemEl.querySelector('.conv-title-text');
      if (titleSpan) {
        const input = document.createElement('input');
        input.type = 'text';
        input.value = currentTitle || '';
        input.style.cssText = 'background: rgba(168, 85, 247, 0.15); border: 1px solid #a855f7; border-radius: 4px; color: inherit; font-size: 12.5px; padding: 2px 6px; width: 100%; outline: none;';

        let saved = false;
        const saveRename = async () => {
          if (saved) return;
          saved = true;
          const val = input.value.trim();
          if (val && val !== currentTitle) {
            try {
              const userId = getUserId();
              await fetch('/api/chat/conversations/rename', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ conversation_id: convId, title: val, user_id: userId })
              });
            } catch (e) {
              console.warn('Failed to rename conversation:', e);
            }
          }
          loadConversations();
        };

        input.onkeydown = (e) => {
          if (e.key === 'Enter') {
            e.preventDefault();
            saveRename();
          } else if (e.key === 'Escape') {
            saved = true;
            loadConversations();
          }
        };
        input.onblur = saveRename;

        titleSpan.innerHTML = '';
        titleSpan.appendChild(input);
        input.focus();
        input.select();
        return;
      }
    }

    const newTitle = prompt('Enter new conversation title:', currentTitle || 'New Conversation');
    if (!newTitle || !newTitle.trim() || newTitle.trim() === currentTitle) return;

    try {
      const userId = getUserId();
      await fetch('/api/chat/conversations/rename', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ conversation_id: convId, title: newTitle.trim(), user_id: userId })
      });
      loadConversations();
    } catch (e) {
      console.warn('Failed to rename conversation:', e);
    }
  }

  function exportConversationFile(convId, format) {
    const userId = getUserId();
    const url = `/api/chat/export?conversation_id=${encodeURIComponent(convId)}&format=${encodeURIComponent(format)}&user_id=${encodeURIComponent(userId)}`;
    const a = document.createElement('a');
    a.href = url;
    a.download = '';
    a.style.display = 'none';
    document.body.appendChild(a);
    a.click();
    setTimeout(() => {
      if (document.body.contains(a)) {
        document.body.removeChild(a);
      }
    }, 500);
  }

  async function switchConversation(convId) {
    ChatState.currentConversationId = convId;
    ChatState.isDrawerOpen = false;
    document.getElementById('chat-drawer').classList.remove('open');
    document.getElementById('chat-history-toggle-btn').classList.remove('active');

    try {
      const userId = getUserId();
      const res = await fetch(`/api/chat/conversations/${convId}?user_id=${encodeURIComponent(userId)}`);
      const data = await res.json();
      if (data && data.conversation) {
        ChatState.messages = data.conversation.messages || [];
        renderMessages();
      }
    } catch (e) {
      console.warn('Failed to switch conversation:', e);
    }
  }

  async function startNewConversation() {
    ChatState.currentConversationId = null;
    ChatState.messages = [];
    ChatState.isDrawerOpen = false;
    document.getElementById('chat-drawer').classList.remove('open');
    document.getElementById('chat-history-toggle-btn').classList.remove('active');
    renderMessages();
  }

  async function deleteConversation(convId, skipConfirm = false) {
    if (!skipConfirm) {
      if (!confirm('Are you sure you want to permanently delete this conversation?')) return;
    }
    try {
      const userId = getUserId();
      await fetch(`/api/chat/conversations/delete`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ conversation_id: convId, user_id: userId })
      });
      if (ChatState.currentConversationId === convId) {
        startNewConversation();
      }
      loadConversations();
    } catch (e) {
      console.warn('Failed to delete conversation:', e);
    }
  }

  function exportConversation(convId) {
    exportConversationFile(convId, 'txt');
  }

  // Document Management (RAG)
  async function loadDocuments() {
    try {
      const userId = getUserId();
      const res = await fetch(`/api/chat/documents?user_id=${encodeURIComponent(userId)}`);
      const data = await res.json();
      if (data && data.documents) {
        renderDocumentsList(data.documents);
      }
    } catch (e) {
      console.warn('Failed to load documents:', e);
    }
  }

  function renderDocumentsList(docs) {
    const container = document.getElementById('chat-documents-list');
    const badge = document.getElementById('doc-count-badge');
    if (badge) {
      badge.textContent = `${docs.length} indexed`;
    }

    if (!container) return;
    container.innerHTML = '';

    if (docs.length === 0) {
      container.innerHTML = `<div style="text-align:center; padding:16px; font-size:12px; opacity:0.6;">No documents indexed yet. Upload PDFs, Word documents, code, or slides for smart Q&A!</div>`;
      return;
    }

    docs.forEach(d => {
      const item = document.createElement('div');
      item.className = 'doc-item';
      const sizeBytes = d.file_size || d.filesize || 0;
      const sizeKb = (sizeBytes / 1024).toFixed(1);
      const chunksCount = d.chunks_count || d.chunk_count || 1;

      item.innerHTML = `
        <div class="doc-info" style="flex:1; overflow:hidden;">
          <div class="doc-name" title="${d.filename}" style="font-weight:600; font-size:12.5px; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">📄 ${d.filename}</div>
          <div class="doc-meta" style="font-size:11px; opacity:0.75; margin-top:2px;">${chunksCount} chunks • ${sizeKb} KB • <span style="color:#10b981; font-weight:600;">Ready</span></div>
        </div>
        <button type="button" class="conv-action-btn delete-doc-btn" title="Delete Document" style="font-size:13px; color:#ef4444;">🗑</button>
      `;

      item.querySelector('.delete-doc-btn').onclick = function () {
        deleteDocument(d.id);
      };

      container.appendChild(item);
    });
  }

  async function deleteDocument(docId) {
    if (!confirm('Delete this document and all its indexed embeddings?')) return;
    try {
      const userId = getUserId();
      await fetch('/api/chat/documents/delete', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ doc_id: docId, user_id: userId })
      });
      loadDocuments();
    } catch (e) {
      console.warn('Failed to delete document:', e);
    }
  }

  // Upload Document Directly Linked to Chat
  async function uploadFile(file) {
    if (!file) return;
    const previewBar = document.getElementById('chat-attachment-preview-bar');
    const attachedFilename = document.getElementById('attached-filename');
    if (previewBar && attachedFilename) {
      previewBar.style.display = 'flex';
      attachedFilename.textContent = `Uploading ${file.name}...`;
    }

    const reader = new FileReader();
    reader.onload = async function (e) {
      try {
        const base64Data = e.target.result;
        const userId = getUserId();
        const res = await fetch('/api/chat/upload', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            filename: file.name,
            data: base64Data,
            user_id: userId,
            conversation_id: ChatState.currentConversationId
          })
        });
        const result = await res.json();
        if (result.status === 'success' && result.document) {
          ChatState.attachedDoc = result.document;
          if (attachedFilename) {
            const kb = Math.max(1, Math.round((result.document.file_size || 0) / 1024));
            attachedFilename.textContent = `📄 ${result.document.filename} (${kb} KB) • Attached to Chat`;
          }
        } else {
          if (previewBar) previewBar.style.display = 'none';
          alert('Upload failed: ' + (result.message || 'Error indexing document'));
        }
      } catch (err) {
        if (previewBar) previewBar.style.display = 'none';
        console.error('Upload error:', err);
      }
    };
    reader.readAsDataURL(file);
  }

  // Send Message & Stream Response
  async function sendMessage(textToSend) {
    const input = document.getElementById('chat-input-textarea');
    const text = (textToSend || (input ? input.value : '')).trim();

    if (!text && !ChatState.attachedDoc) return;

    if (input) {
      input.value = '';
      autoResizeTextarea(input);
    }

    // Capture attached document if present
    const currentDoc = ChatState.attachedDoc;
    ChatState.attachedDoc = null;
    const previewBar = document.getElementById('chat-attachment-preview-bar');
    if (previewBar) previewBar.style.display = 'none';

    // Add User Message to UI
    let displayContent = text;
    if (currentDoc && !text) {
      displayContent = `Please analyze the uploaded document: ${currentDoc.filename}`;
    }

    const userMsg = {
      id: 'msg_' + Date.now(),
      role: 'user',
      content: displayContent,
      timestamp: Date.now() / 1000
    };
    ChatState.messages.push(userMsg);
    renderMessages();

    // Prepare Streaming State
    ChatState.isStreaming = true;
    ChatState.abortController = new AbortController();
    toggleStreamingUI(true);

    // Placeholder AI Message
    const aiMsgId = 'msg_' + (Date.now() + 1);
    const aiMsg = {
      id: aiMsgId,
      role: 'assistant',
      content: '',
      model: ChatState.currentModelId,
      timestamp: Date.now() / 1000,
      citations: []
    };
    ChatState.messages.push(aiMsg);
    renderMessages();

    const payload = {
      message: displayContent,
      user_id: getUserId(),
      conversation_id: ChatState.currentConversationId,
      model_id: ChatState.currentModelId,
      app_context: getAppContext(),
      language: ChatState.language || 'en',
      selected_doc_ids: currentDoc ? [currentDoc.id] : undefined,
      stream: true
    };

    try {
      const response = await fetch('/api/chat/message', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
        signal: ChatState.abortController.signal
      });

      if (!response.body) {
        throw new Error('ReadableStream not supported.');
      }

      const reader = response.body.getReader();
      const decoder = new TextDecoder('utf-8');
      let buffer = '';

      while (true) {
        const { value, done } = await reader.read();
        if (done) break;

        buffer += decoder.decode(value, { stream: true });
        const blocks = buffer.split(/(?:\r?\n){2}/);
        buffer = blocks.pop() || '';

        for (const block of blocks) {
          const lines = block.split(/\r?\n/);
          for (let line of lines) {
            line = line.trim();
            if (line.startsWith('data:')) {
              const jsonStr = line.replace(/^data:\s*/, '').trim();
              if (!jsonStr) continue;
              try {
                const data = JSON.parse(jsonStr);
                if (data.event === 'start') {
                  if (data.conversation_id) ChatState.currentConversationId = data.conversation_id;
                } else if (data.event === 'chunk') {
                  aiMsg.content += data.delta;
                  updateAIMessageUI(aiMsgId, aiMsg.content);
                } else if (data.event === 'done') {
                  aiMsg.content = data.full_text || aiMsg.content;
                  aiMsg.citations = data.citations || [];
                  updateAIMessageUI(aiMsgId, aiMsg.content, aiMsg.citations);
                  if (data.suggestions && data.suggestions.length) {
                    renderSuggestions(data.suggestions);
                  }
                } else if (data.event === 'error') {
                  aiMsg.content += `\n\n⚠️ *${data.message}*`;
                  updateAIMessageUI(aiMsgId, aiMsg.content);
                }
              } catch (err) {
                console.warn('Error parsing event chunk:', err);
              }
            }
          }
        }
      }

      // If stream was empty or didn't yield text, trigger auto fallback to sync POST
      if (!aiMsg.content.trim()) {
        const fbRes = await fetch('/api/chat/message', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ ...payload, stream: false })
        });
        const fbData = await fbRes.json();
        if (fbData && fbData.text) {
          aiMsg.content = fbData.text;
          aiMsg.citations = fbData.citations || [];
          if (fbData.conversation_id) ChatState.currentConversationId = fbData.conversation_id;
          updateAIMessageUI(aiMsgId, aiMsg.content, aiMsg.citations);
          if (fbData.suggestions) renderSuggestions(fbData.suggestions);
        }
      }
    } catch (err) {
      if (err.name !== 'AbortError') {
        try {
          const fbRes = await fetch('/api/chat/message', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ ...payload, stream: false })
          });
          const fbData = await fbRes.json();
          if (fbData && fbData.text) {
            aiMsg.content = fbData.text;
            aiMsg.citations = fbData.citations || [];
            updateAIMessageUI(aiMsgId, aiMsg.content, aiMsg.citations);
          } else {
            aiMsg.content += `\n\n⚠️ *Unable to generate response. Please try again.*`;
            updateAIMessageUI(aiMsgId, aiMsg.content);
          }
        } catch (e2) {
          aiMsg.content += `\n\n⚠️ *Unable to generate response. Please try again.*`;
          updateAIMessageUI(aiMsgId, aiMsg.content);
        }
      }
    } finally {
      ChatState.isStreaming = false;
      ChatState.abortController = null;
      toggleStreamingUI(false);
      renderMessages();
      loadConversations();
    }
  }

  function stopStreaming() {
    if (ChatState.abortController) {
      ChatState.abortController.abort();
    }
  }

  function toggleStreamingUI(streaming) {
    const sendBtn = document.getElementById('chat-send-btn');
    const stopBtn = document.getElementById('chat-stop-btn');
    if (sendBtn && stopBtn) {
      if (streaming) {
        sendBtn.style.display = 'none';
        stopBtn.style.display = 'flex';
      } else {
        sendBtn.style.display = 'flex';
        stopBtn.style.display = 'none';
      }
    }
  }

  function updateAIMessageUI(msgId, content, citations) {
    const bubble = document.querySelector(`[data-msg-id="${msgId}"] .chat-msg-bubble-content`);
    if (bubble) {
      bubble.innerHTML = formatMarkdown(content);
    }
    if (citations && citations.length) {
      const citeBox = document.querySelector(`[data-msg-id="${msgId}"] .citation-box`);
      if (citeBox) {
        citeBox.style.display = 'block';
        citeBox.innerHTML = `
          <div class="citation-header">📚 Referenced Documents (${citations.length})</div>
          ${citations.map(c => `<div class="citation-item"><strong>${c.filename}</strong> (p. ${c.page || 1}) - Score: ${c.score}</div>`).join('')}
        `;
      }
    }
    const container = document.getElementById('chat-messages-container');
    if (container) container.scrollTop = container.scrollHeight;
  }

  // Render Messages
  function renderMessages() {
    const container = document.getElementById('chat-messages-container');
    if (!container) return;
    container.innerHTML = '';

    // If no messages, render welcome card
    if (ChatState.messages.length === 0) {
      const welcomeCard = document.createElement('div');
      welcomeCard.className = 'chat-welcome-card';
      welcomeCard.innerHTML = `
        <div class="welcome-title">✨ How can PrepRise AI assist your career today?</div>
        <div class="welcome-subtitle">Ask coding queries, analyze documents, solve DSA questions, or practice mock interview behavioral answers.</div>
        <div class="quick-prompt-chips">
          <button type="button" class="quick-chip" data-prompt="Explain the Two Sum algorithm in Python with O(n) hash map.">⚡ Two Sum Optimal</button>
          <button type="button" class="quick-chip" data-prompt="What are the top 5 questions asked in Google SDE interviews?">🎯 Top Google SDE Qs</button>
          <button type="button" class="quick-chip" data-prompt="Explain difference between process and thread in OS.">💻 Process vs Thread</button>
          <button type="button" class="quick-chip" data-prompt="How do I answer 'Tell me about yourself' for a fresher interview?">🎙 HR: Tell Me About Yourself</button>
        </div>
      `;

      welcomeCard.querySelectorAll('.quick-chip').forEach(btn => {
        btn.onclick = () => sendMessage(btn.getAttribute('data-prompt'));
      });

      container.appendChild(welcomeCard);
      return;
    }

    ChatState.messages.forEach(msg => {
      const row = document.createElement('div');
      row.className = `chat-msg-row ${msg.role === 'user' ? 'user' : 'ai'}`;
      row.setAttribute('data-msg-id', msg.id);

      if (msg.role === 'user') {
        row.innerHTML = `
          <div class="chat-msg-bubble">
            <div class="chat-msg-bubble-content">${formatMarkdown(msg.content)}</div>
            <div class="msg-actions-row" style="justify-content:flex-end; margin-top:4px;">
              <button type="button" class="msg-action-btn copy-msg-btn" title="Copy message" style="font-size:11px; opacity:0.85;">📋 Copy</button>
              <button type="button" class="msg-action-btn share-msg-btn" title="Share message" style="font-size:11px; opacity:0.85;">↗ Share</button>
            </div>
          </div>
        `;
        const copyBtn = row.querySelector('.copy-msg-btn');
        if (copyBtn) {
          copyBtn.onclick = function () {
            navigator.clipboard.writeText(msg.content);
            copyBtn.textContent = '✓ Copied!';
            setTimeout(() => { copyBtn.textContent = '📋 Copy'; }, 2000);
          };
        }
        const shareBtn = row.querySelector('.share-msg-btn');
        if (shareBtn) {
          shareBtn.onclick = function () {
            if (navigator.share) {
              navigator.share({ title: 'PrepRise Chat', text: msg.content }).catch(() => {});
            } else {
              navigator.clipboard.writeText(msg.content);
              shareBtn.textContent = '✓ Copied link/text!';
              setTimeout(() => { shareBtn.textContent = '↗ Share'; }, 2000);
            }
          };
        }
      } else {
        const citationsHtml = msg.citations && msg.citations.length ? `
          <div class="citation-box">
            <div class="citation-header">📚 Referenced Documents (${msg.citations.length})</div>
            ${msg.citations.map(c => `<div class="citation-item"><strong>${c.filename}</strong> (p. ${c.page || 1}) - Score: ${c.score}</div>`).join('')}
          </div>
        ` : `<div class="citation-box" style="display:none;"></div>`;

        row.innerHTML = `
          <div class="chat-msg-bubble">
            <div class="chat-msg-bubble-content">${formatMarkdown(msg.content)}</div>
            ${citationsHtml}
            <div class="msg-actions-row">
              <button type="button" class="msg-action-btn copy-msg-btn" title="Copy response">📄 Copy</button>
              <button type="button" class="msg-action-btn share-msg-btn" title="Share response">↗ Share</button>
              <button type="button" class="msg-action-btn speak-msg-btn" title="Read aloud">🔊 Speak</button>
              <button type="button" class="msg-action-btn thumbs-up-btn" title="Good response">👍</button>
              <button type="button" class="msg-action-btn thumbs-down-btn" title="Needs improvement">👎</button>
            </div>
          </div>
        `;

        // Wire AI Message Action Buttons
        const copyBtn = row.querySelector('.copy-msg-btn');
        copyBtn.onclick = function () {
          navigator.clipboard.writeText(msg.content);
          copyBtn.textContent = '✓ Copied!';
          setTimeout(() => { copyBtn.textContent = '📄 Copy'; }, 2000);
        };

        const shareBtn = row.querySelector('.share-msg-btn');
        if (shareBtn) {
          shareBtn.onclick = function () {
            if (navigator.share) {
              navigator.share({ title: 'PrepRise AI Answer', text: msg.content }).catch(() => {});
            } else {
              navigator.clipboard.writeText(msg.content);
              shareBtn.textContent = '✓ Copied!';
              setTimeout(() => { shareBtn.textContent = '↗ Share'; }, 2000);
            }
          };
        }

        const speakBtn = row.querySelector('.speak-msg-btn');
        speakBtn.onclick = function () {
          speakMessage(msg.content, msg.id, speakBtn);
        };

        const upBtn = row.querySelector('.thumbs-up-btn');
        upBtn.onclick = function () {
          recordFeedback(msg.id, 'positive', upBtn);
        };

        const downBtn = row.querySelector('.thumbs-down-btn');
        downBtn.onclick = function () {
          recordFeedback(msg.id, 'negative', downBtn);
        };
      }

      container.appendChild(row);
    });

    // Wire any code block copy buttons inside the newly rendered messages
    container.querySelectorAll('.copy-code-btn').forEach(btn => {
      btn.onclick = function () {
        const b64 = btn.getAttribute('data-code');
        if (b64) {
          const rawCode = decodeURIComponent(escape(atob(b64)));
          navigator.clipboard.writeText(rawCode);
          btn.textContent = '✓ Copied!';
          setTimeout(() => { btn.textContent = '📋 Copy Code'; }, 2000);
        }
      };
    });

    container.scrollTop = container.scrollHeight;
  }

  async function recordFeedback(msgId, rating, btn) {
    if (!ChatState.currentConversationId) return;
    try {
      const userId = getUserId();
      await fetch('/api/chat/feedback', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          conversation_id: ChatState.currentConversationId,
          message_id: msgId,
          rating: rating,
          user_id: userId
        })
      });
      btn.classList.add('active');
    } catch (e) {
      console.warn('Failed to record feedback:', e);
    }
  }

  function renderSuggestions(suggestions) {
    const bar = document.getElementById('chat-suggestions-bar');
    if (!bar) return;
    bar.innerHTML = '';
    suggestions.forEach(s => {
      const chip = document.createElement('button');
      chip.type = 'button';
      chip.className = 'suggestion-chip';
      chip.textContent = s;
      chip.onclick = () => sendMessage(s);
      bar.appendChild(chip);
    });
  }

  // Model Comparison Modal
  function openCompareModal() {
    const modal = document.getElementById('preprise-model-compare-modal');
    if (modal) modal.classList.add('open');
  }

  function closeCompareModal() {
    const modal = document.getElementById('preprise-model-compare-modal');
    if (modal) modal.classList.remove('open');
  }

  async function runModelComparison() {
    const promptInput = document.getElementById('compare-prompt-input');
    const prompt = (promptInput ? promptInput.value : '').trim();
    if (!prompt) return;

    const selA = document.getElementById('compare-model-a');
    const selB = document.getElementById('compare-model-b');
    const modelA = selA ? selA.value : 'gemini-2.5-flash';
    const modelB = selB ? selB.value : 'gemini-2.5-pro';

    const colAContent = document.getElementById('compare-content-a');
    const colBContent = document.getElementById('compare-content-b');
    const colAStat = document.getElementById('compare-stat-a');
    const colBStat = document.getElementById('compare-stat-b');

    if (colAContent) colAContent.innerHTML = '<em>Generating response...</em>';
    if (colBContent) colBContent.innerHTML = '<em>Generating response...</em>';

    try {
      const res = await fetch('/api/chat/compare', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          prompt: prompt,
          model_a: modelA,
          model_b: modelB,
          user_id: getUserId(),
          app_context: getAppContext()
        })
      });
      const data = await res.json();
      if (data && data.model_a && data.model_b) {
        if (colAContent) colAContent.innerHTML = formatMarkdown(data.model_a.response || data.model_a.error);
        if (colBContent) colBContent.innerHTML = formatMarkdown(data.model_b.response || data.model_b.error);
        if (colAStat) colAStat.textContent = `Latency: ${data.model_a.latency_ms}ms`;
        if (colBStat) colBStat.textContent = `Latency: ${data.model_b.latency_ms}ms`;
      }
    } catch (e) {
      if (colAContent) colAContent.innerHTML = 'Error running comparison.';
    }
  }

  // Initialize UI DOM and Bind Events
  function initChatbotUI() {
    // 1. Launcher Button
    const launcher = document.getElementById('preprise-chatbot-launcher');
    const windowEl = document.getElementById('preprise-chatbot-window');

    if (launcher && windowEl) {
      launcher.onclick = function () {
        ChatState.isOpen = !ChatState.isOpen;
        if (ChatState.isOpen) {
          windowEl.classList.add('open');
          launcher.classList.add('active');
          const input = document.getElementById('chat-input-textarea');
          if (input) input.focus();
        } else {
          windowEl.classList.remove('open');
          launcher.classList.remove('active');
        }
      };
    }

    // 2. Header Buttons
    const closeBtn = document.getElementById('chat-close-btn');
    if (closeBtn) {
      closeBtn.onclick = () => {
        ChatState.isOpen = false;
        windowEl.classList.remove('open');
        launcher.classList.remove('active');
      };
    }

    const expandBtn = document.getElementById('chat-expand-btn');
    if (expandBtn) {
      expandBtn.onclick = () => {
        ChatState.isExpanded = !ChatState.isExpanded;
        windowEl.classList.toggle('expanded', ChatState.isExpanded);
        expandBtn.setAttribute('title', ChatState.isExpanded ? 'Restore Size' : 'Expand Window');
      };
    }

    const minimizeBtn = document.getElementById('chat-minimize-btn');
    if (minimizeBtn) {
      minimizeBtn.onclick = () => {
        ChatState.isMinimized = !ChatState.isMinimized;
        windowEl.classList.toggle('minimized', ChatState.isMinimized);
      };
    }

    // 3. History & Drawer Toggle
    const historyBtn = document.getElementById('chat-history-toggle-btn');
    const drawer = document.getElementById('chat-drawer');
    const drawerCloseBtn = document.getElementById('chat-drawer-close-btn');

    if (historyBtn && drawer) {
      historyBtn.onclick = () => {
        ChatState.isDrawerOpen = !ChatState.isDrawerOpen;
        drawer.classList.toggle('open', ChatState.isDrawerOpen);
        historyBtn.classList.toggle('active', ChatState.isDrawerOpen);
        if (ChatState.isDrawerOpen) {
          loadConversations();
        }
      };
    }

    if (drawerCloseBtn && drawer) {
      drawerCloseBtn.onclick = () => {
        ChatState.isDrawerOpen = false;
        drawer.classList.remove('open');
        if (historyBtn) historyBtn.classList.remove('active');
      };
    }

    // Language Selector
    const langSelect = document.getElementById('chat-language-select');
    if (langSelect) {
      langSelect.value = ChatState.language || 'en';
      langSelect.onchange = (e) => {
        ChatState.language = e.target.value;
        localStorage.setItem('preprise_chat_lang', ChatState.language);
      };
    }

    const newChatBtn = document.getElementById('chat-new-conversation-btn');
    if (newChatBtn) {
      newChatBtn.onclick = startNewConversation;
    }

    // 4. In-Chat Document Attachment (Paperclip)
    const fileInput = document.getElementById('chat-file-hidden-input');
    const attachBtn = document.getElementById('chat-attach-btn');
    const removeAttachBtn = document.getElementById('remove-attach-btn');
    const previewBar = document.getElementById('chat-attachment-preview-bar');

    if (attachBtn && fileInput) {
      attachBtn.onclick = () => fileInput.click();
    }

    if (removeAttachBtn) {
      removeAttachBtn.onclick = () => {
        ChatState.attachedDoc = null;
        if (previewBar) previewBar.style.display = 'none';
        if (fileInput) fileInput.value = '';
      };
    }

    if (fileInput) {
      fileInput.onchange = function (e) {
        if (e.target.files && e.target.files[0]) {
          uploadFile(e.target.files[0]);
        }
      };
    }

    // 5. Input Textarea & Send
    const input = document.getElementById('chat-input-textarea');
    const sendBtn = document.getElementById('chat-send-btn');
    const stopBtn = document.getElementById('chat-stop-btn');
    const micBtn = document.getElementById('chat-mic-btn');

    if (input) {
      input.oninput = () => autoResizeTextarea(input);
      input.onkeydown = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
          e.preventDefault();
          sendMessage();
        }
      };
    }

    if (sendBtn) {
      sendBtn.onclick = () => sendMessage();
    }

    if (stopBtn) {
      stopBtn.onclick = stopStreaming;
    }

    if (micBtn) {
      micBtn.onclick = toggleVoiceRecording;
    }

    // 6. Compare Modal Triggers
    const compareTrigger = document.getElementById('chat-compare-modal-btn');
    const closeCompare = document.getElementById('close-compare-modal-btn');
    const runCompareBtn = document.getElementById('run-compare-btn');

    if (compareTrigger) compareTrigger.onclick = openCompareModal;
    if (closeCompare) closeCompare.onclick = closeCompareModal;
    if (runCompareBtn) runCompareBtn.onclick = runModelComparison;

    // Load available models and capabilities
    fetchModels();
    initVoiceCapabilities();
    renderMessages();
  }

  // Self Initialization on DOM Ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initChatbotUI);
  } else {
    initChatbotUI();
  }

  window.PrepRiseChatbot = {
    open: () => {
      ChatState.isOpen = true;
      const w = document.getElementById('preprise-chatbot-window');
      const l = document.getElementById('preprise-chatbot-launcher');
      if (w) w.classList.add('open');
      if (l) l.classList.add('active');
    },
    close: () => {
      ChatState.isOpen = false;
      const w = document.getElementById('preprise-chatbot-window');
      const l = document.getElementById('preprise-chatbot-launcher');
      if (w) w.classList.remove('open');
      if (l) l.classList.remove('active');
    },
    send: (prompt) => sendMessage(prompt)
  };

})();
