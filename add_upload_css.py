css_to_add = """
/* Upload View Styles */
.upload-heading {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 1.25rem;
  font-weight: 700;
  color: white;
  margin: 0 0 24px 0;
  font-family: 'Plus Jakarta Sans', sans-serif;
}

.resume-dropzone {
  border: 1px dashed rgba(255, 255, 255, 0.2);

  ~AAAA
  border-radius: 12px;
  padding: 40px 24px;
  text-align: center;
  background: rgba(31, 41, 55, 0.3);
  cursor: pointer;
  transition: all 0.3s ease;
  margin: 24px 0;
}

.resume-dropzone:hover {
  border-color: #3b82f6;
  background: rgba(31, 41, 55, 0.5);
}

.dropzone-icon {
  background: #3b82f6;
  width: 64px;
  height: 64px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 16px auto;
  box-shadow: 0 4px 14px rgba(59, 130, 246, 0.4);
}

.dropzone-title {
  color: white;
  font-size: 1.1rem;
  font-weight: 600;
  margin: 0 0 8px 0;
}

.dropzone-subtitle {
  color: #9ca3af;
  font-size: 0.9rem;
  margin: 0;
}

.divider-or {
  display: flex;
  align-items: center;
  text-align: center;
  color: #9ca3af;
  margin: 24px 0;
  font-size: 0.85rem;
}

.divider-or::before,
.divider-or::after {
  content: '';
  flex: 1;
  border-bottom: 1px solid rgba(75, 85, 99, 0.5);
}

.divider-or span {
  padding: 0 16px;
}

.btn-analyze-resume {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  gap: 8px;
  background: linear-gradient(to right, #06b6d4, #3b82f6);
  color: white;
  border: none;
  padding: 14px 24px;
  border-radius: 8px;
  font-size: 1.05rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  margin-top: 16px;
}

.btn-analyze-resume:hover:not(:disabled) {
  opacity: 0.9;
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
}

.btn-analyze-resume:disabled {
  background: rgba(55, 65, 81, 0.5);
  color: #6b7280;
  cursor: not-allowed;
  transform: none;
  box-shadow: none;
}
"""

with open(r"c:\Users\dhivy\OneDrive\Desktop\PrepRise\style.css", "a", encoding="utf-8") as f:
    f.write(css_to_add)

print("Upload view CSS added.")